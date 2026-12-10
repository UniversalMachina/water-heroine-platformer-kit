#!/usr/bin/env python3
"""Sequential Codex asset batches with bounded, durable usage-limit recovery.
Python3 standard library only. Local logs/state are never published by this tool.
"""
from __future__ import annotations
import argparse
import ctypes
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
RETRY_SECONDS = 30 * 60
CAP_CODES = {"usage_limit_reached", "usage_limit_exceeded", "rate_limit_exceeded", "rate_limit_error", "too_many_requests"}
CAP_WORDS = re.compile(r"(?:you(?:['’]ve| have) hit your usage limit|usage limit (?:has been )?(?:reached|exceeded)|rate limit (?:has been )?(?:reached|exceeded)|rate[- ]limited|too many requests)", re.I)
NEGATED_CAP = re.compile(r"\b(?:(?:not|never|no longer)\s+(?:rate[- ]limited|(?:rate|usage) limit)|no\s+(?:rate|usage) limit|(?:rate|usage) limit\s+(?:has\s+)?not\s+(?:been\s+)?(?:reached|exceeded))\b", re.I)
FATAL_WORDS = re.compile(r"(?:unauthorized|authentication|invalid api key|not logged in|token expired|login required|network|connection|timed? out|timeout|dns|tls|certificate|socket|\bHTTP(?:/\d(?:\.\d)?)?\s+(?:401|403)\b)", re.I)
SKIP_DIRS = {".local", ".git", ".godot", ".venv", "__pycache__"}
PROMPT = """Read AGENTS.md, STATUS.md, and docs/PRODUCTION_GATES.md in this workspace.
Continue the authorized asset-production queue for ONE small meaningful batch.
Use the actual available image-generation/editing tools when the current gate requires artwork; programmer placeholders do not satisfy artwork gates. If a required tool is missing, stop with blocked and explain the missing capability. Do not switch accounts, bypass a sandbox, use an API key, or spend separately billed API credits.
Inspect existing files before generating to avoid duplicates. Save each completed file and checkpoint STATUS.md immediately. Follow reference, licensing, alpha, visual-review and parallax gates; do not publish or push anything. No audio playback or visible application launch.
Return only the required result object: completed_batch after a real saved batch; all_done only when the finite planned queue is fulfilled; blocked for missing tools, auth, network, unknown errors or required user decisions. Use usage_limited ONLY when an actual service/tool explicitly reports a usage or rate limit; summarize that diagnostic, and set retry_at only to its explicit ISO8601 reset time with timezone, otherwise null. Do not infer usage exhaustion from slow or unsuccessful work. A usage-limited batch is not completed. Never mark unvalidated assets complete.
"""

class Stop(RuntimeError):
    pass


def atomic_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


class ExclusiveLock:
    """Shares .local/batch.lock with run-next.ps1; crash-safe OS handle lock."""
    def __init__(self, path):
        self.path = path
        self.handle = None

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if os.name == "nt":
            from ctypes import wintypes
            kernel = ctypes.WinDLL("kernel32", use_last_error=True)
            kernel.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
            kernel.CreateFileW.restype = wintypes.HANDLE
            kernel.CloseHandle.argtypes = [wintypes.HANDLE]
            self.kernel = kernel
            self.handle = kernel.CreateFileW(str(self.path), 0xC0000000, 0, None, 4, 0x80, None)
            if self.handle == ctypes.c_void_p(-1).value:
                self.handle = None
                raise Stop("Another batch launcher holds .local/batch.lock (or the lock is inaccessible).")
        else:
            import fcntl
            self.handle = self.path.open("a+")
            try:
                fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError as error:
                self.handle.close()
                self.handle = None
                raise Stop("Another batch launcher holds .local/batch.lock.") from error
        return self

    def __exit__(self, *unused):
        if self.handle is not None:
            if os.name == "nt":
                self.kernel.CloseHandle(self.handle)
            else:
                self.handle.close()
            self.handle = None


def fingerprint(root):
    digest = hashlib.sha256()
    for directory, directories, files in os.walk(root, followlinks=False):
        directories[:] = sorted(d for d in directories if d not in SKIP_DIRS and not (Path(directory) / d).is_symlink())
        for name in sorted(files):
            path = Path(directory) / name
            if path.is_symlink() or name.endswith((".import", ".log", ".tmp")) or name == ".env" or name.startswith(".env."):
                continue
            digest.update(path.relative_to(root).as_posix().encode())
            digest.update(b"\0")
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(block)
    return digest.hexdigest()


def reset_timestamp(value):
    """Only explicit zoned ISO8601 or structured epoch seconds/milliseconds."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if not (0 < value < 10**15):
            return None
        return float(value / 1000 if value > 10**12 else value)
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            return None
        return parsed.timestamp()
    except (ValueError, OverflowError):
        return None


def cap_diagnostic(diagnostic):
    data = diagnostic if isinstance(diagnostic, dict) else {"message": str(diagnostic)}
    raw_code = data.get("code")
    code = "" if raw_code is None else str(raw_code).strip().lower()
    message = str(data.get("message", ""))
    # A concrete unknown code takes precedence over incidental cap wording.
    if code and code not in CAP_CODES:
        return False, None
    if any(data.get(key) in (401, 403, "401", "403") for key in ("status", "status_code", "http_status", "http_status_code")):
        return False, None
    if FATAL_WORDS.search(code + " " + message) or NEGATED_CAP.search(message):
        return False, None
    if code not in CAP_CODES and not CAP_WORDS.search(message):
        return False, None
    for key in ("retry_at", "reset_at", "resets_at", "reset_timestamp"):
        stamp = reset_timestamp(data.get(key))
        if stamp is not None:
            return True, stamp
    match = re.search(r"\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d(?:\.\d+)?)?(?:Z|[+-]\d\d:\d\d)", message)
    return True, reset_timestamp(match.group()) if match else None


def resolve_codex(requested):
    found = shutil.which(requested)
    if not found:
        raise Stop("Codex CLI is missing. Install it or provide --codex with its executable path.")
    path = Path(found).resolve()
    if path.suffix.lower() in {".cmd", ".bat"}:
        # Official npm shim: run its JS target directly, avoiding cmd.exe parsing
        # of workspace paths, prompts, percent signs or shell metacharacters.
        script = path.parent / "node_modules" / "@openai" / "codex" / "bin" / "codex.js"
        shim = path.read_text(encoding="utf-8", errors="replace").replace("\\", "/")
        local_node = path.parent / "node.exe"
        node = str(local_node) if local_node.exists() else shutil.which("node")
        if not script.is_file() or "@openai/codex/bin/codex.js" not in shim or not node:
            raise Stop("Unsupported .cmd launcher. Use the official npm Codex shim with Node installed, or --codex pointing to a native executable.")
        return [node, str(script)]
    return [str(path)]


def process_options():
    return {"creationflags": subprocess.CREATE_NO_WINDOW} if os.name == "nt" else {"start_new_session": True}


def subscription_preflight(executable, runner=subprocess.run, environment=None):
    environment = os.environ if environment is None else environment
    if any(environment.get(key, "").strip() for key in ("CODEX_API_KEY", "OPENAI_API_KEY")):
        raise Stop("API-key environment variables are set. Remove them before subscription-only automation; their values were not inspected or printed.")
    try:
        result = runner(executable + ["login", "status"], capture_output=True, text=True, timeout=30, **process_options())
    except (OSError, subprocess.TimeoutExpired) as error:
        raise Stop("Could not verify Codex login status; stopping before any batch.") from error
    output = result.stdout + "\n" + result.stderr
    if result.returncode != 0 or not re.search(r"^\s*Logged in using ChatGPT\s*$", output, re.I | re.M):
        raise Stop("Subscription login not confirmed. Run codex login status and sign in with ChatGPT; API-key or unknown login formats are not accepted.")


def command(executable, schema, result, thread_id=None):
    args = executable + ["exec", "--sandbox", "workspace-write"]
    if thread_id:
        args += ["resume", thread_id]
    return args + ["--json", "--output-schema", str(schema), "-o", str(result), "-"]


def stop_child(process):
    if process.poll() is not None:
        return
    if os.name == "nt":
        try:
            subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW, timeout=15, check=True)
        except (OSError, subprocess.SubprocessError):
            print("Process-tree cleanup failed; terminating the direct child as fallback.", file=sys.stderr)
            process.kill()
    else:
        os.killpg(process.pid, signal.SIGTERM)
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=5)


class Worker:
    def run(self, args, prompt, root, log_path, on_event):
        process = None
        with log_path.open("w", encoding="utf-8") as output, log_path.with_suffix(".stderr.log").open("w", encoding="utf-8") as errors:
            try:
                process = subprocess.Popen(args, cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors, text=True, encoding="utf-8", errors="replace", **process_options())
                try:
                    process.stdin.write(prompt)
                    process.stdin.close()
                except BrokenPipeError:
                    # An early cap can close stdin before a thread is created.
                    pass
                for line in process.stdout:
                    output.write(line)
                    output.flush()
                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if isinstance(event, dict):
                        on_event(event)
                return process.wait()
            finally:
                if process is not None:
                    stop_child(process)
                    if process.stdout:
                        process.stdout.close()


class Clock:
    now = staticmethod(time.time)
    sleep = staticmethod(time.sleep)


class Engine:
    def __init__(self, root, executable, max_batches=50, max_wait=24*3600, worker=None, clock=None):
        self.root = Path(root)
        self.local = self.root / ".local"
        self.local.mkdir(exist_ok=True)
        self.path = self.local / "auto-assets-state.json"
        self.executable = executable
        self.max_batches, self.max_wait = max_batches, max_wait
        self.worker, self.clock = worker or Worker(), clock or Clock()
        if self.path.exists():
            self.state = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(self.state, dict) or self.state.get("version") != 1:
                raise Stop("Unsupported recovery-state version; inspect the local checkpoint.")
            try:
                assert self.state["phase"] in {"idle", "running", "waiting", "done", "blocked", "stopped"}
                for key in ("successful_batches", "attempts"):
                    assert type(self.state[key]) is int and self.state[key] >= 0
                spent = self.state["wait_spent_seconds"]
                assert type(spent) in (int, float) and math.isfinite(spent) and spent >= 0
                thread = self.state["thread_id"]
                assert thread is None or (isinstance(thread, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,199}", thread))
                if self.state["phase"] == "waiting":
                    for key in ("retry_at", "wait_started_at"):
                        assert type(self.state[key]) in (int, float) and math.isfinite(self.state[key])
            except (AssertionError, KeyError, TypeError) as error:
                raise Stop("Malformed local recovery state; inspect .local/auto-assets-state.json before retrying.") from error
        else:
            self.state = {"version": 1, "phase": "idle", "thread_id": None, "successful_batches": 0, "wait_spent_seconds": 0.0, "attempts": 0}

    def save(self):
        atomic_json(self.path, self.state)

    def halt(self, summary, phase="blocked"):
        self.state.update(phase=phase, last_summary=summary)
        self.save()
        print(summary)
        return 2

    def observe(self, event, diagnostics):
        if event.get("type") == "thread.started":
            thread = event.get("thread_id")
            if not isinstance(thread, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,199}", thread):
                raise Stop("Invalid thread.started identifier; refusing to guess a session.")
            if self.state.get("thread_id") and thread != self.state["thread_id"]:
                raise Stop("Resumed CLI reported a different thread; stopping to avoid duplicate work.")
            self.state["thread_id"] = thread
            self.save()
        elif event.get("type") in {"error", "turn.failed"}:
            diagnostic = event.get("error", event)
            diagnostics.append(diagnostic)
        # Agent/tool item text is deliberately never inspected for rate limits.

    def settle_wait(self):
        start = self.state.get("wait_started_at", self.clock.now())
        elapsed = max(0.0, min(self.clock.now(), self.state["retry_at"]) - start)
        self.state["wait_spent_seconds"] += elapsed
        self.state["wait_started_at"] = min(self.clock.now(), self.state["retry_at"])
        self.save()

    def wait(self):
        print("Usage limit confirmed; waiting until " + datetime.fromtimestamp(self.state["retry_at"], timezone.utc).isoformat() + " (Ctrl+C stops).")
        try:
            while True:
                self.settle_wait()
                if self.state["wait_spent_seconds"] >= self.max_wait:
                    return self.halt("Cumulative usage-limit waiting budget reached; no further automatic retries.", "stopped")
                remaining = self.state["retry_at"] - self.clock.now()
                if remaining <= 0:
                    self.state["phase"] = "running"
                    self.save()
                    return None
                self.clock.sleep(min(30.0, remaining, self.max_wait-self.state["wait_spent_seconds"]))
        finally:
            self.settle_wait()

    def run(self, retry_stopped=False):
        for required in ("AGENTS.md", "STATUS.md", "docs/PRODUCTION_GATES.md", "tools/batch-result.schema.json"):
            if not (self.root / required).is_file():
                return self.halt("Required workspace file is missing: " + required)
        if self.state["phase"] == "done":
            print("Queue already marked all_done; no batch launched.")
            return 0
        if self.state["phase"] in {"blocked", "stopped"}:
            if not retry_stopped:
                print("Stopped checkpoint: " + self.state.get("last_summary", "") + " Fix the cause, then use --retry-stopped for an explicit retry.")
                return 2
            self.state["phase"] = "running"
            self.save()
        try:
            while True:
                if self.state["successful_batches"] >= self.max_batches:
                    return self.halt("Successful-batch limit reached; automatic execution is complete for this budget.", "stopped")
                if self.state["wait_spent_seconds"] >= self.max_wait:
                    return self.halt("Cumulative waiting limit reached; automatic retries are disabled.", "stopped")
                if self.state["phase"] == "waiting":
                    outcome = self.wait()
                    if outcome is not None:
                        return outcome
                if self.state["phase"] == "idle" or not self.state.get("workspace_before"):
                    self.state["workspace_before"] = fingerprint(self.root)
                self.state.update(phase="running", attempts=self.state["attempts"]+1)
                attempt = self.state["attempts"]
                result_path = self.local / f"batch-{attempt:05d}.result.json"
                result_path.unlink(missing_ok=True)
                log_path = self.local / f"batch-{attempt:05d}.events.jsonl"
                self.state["result_path"] = result_path.name
                self.save()
                args = command(self.executable, self.root/"tools/batch-result.schema.json", result_path, self.state.get("thread_id"))
                diagnostics = []
                exit_code = self.worker.run(args, PROMPT, self.root, log_path, lambda event: self.observe(event, diagnostics))
                result = None
                if result_path.exists():
                    try:
                        result = json.loads(result_path.read_text(encoding="utf-8-sig"))
                    except (OSError, json.JSONDecodeError):
                        pass
                valid = isinstance(result, dict) and set(result)=={"status", "summary", "retry_at"} and isinstance(result["status"], str) and result["status"] in {"completed_batch", "all_done", "blocked", "usage_limited"} and isinstance(result["summary"], str) and (result["retry_at"] is None or isinstance(result["retry_at"], str))
                if valid and result["status"] == "usage_limited" and FATAL_WORDS.search(result["summary"]):
                    return self.halt("Structured usage-limit report also contains an authentication or network failure; no automatic retry.")
                if valid and result["status"] == "blocked":
                    return self.halt("Batch blocked: " + result["summary"])
                resets = []
                if diagnostics:
                    classified = [cap_diagnostic(item) for item in diagnostics]
                    if not all(item[0] for item in classified):
                        return self.halt("CLI reported an authentication, network or unknown error. Inspect local logs; no automatic retry.")
                    resets = [stamp for _, stamp in classified if stamp is not None]
                    limited = True
                else:
                    limited = bool(exit_code == 0 and valid and result["status"] == "usage_limited")
                if limited:
                    if valid and result["status"] == "usage_limited":
                        stamp = reset_timestamp(result["retry_at"])
                        if stamp is not None:
                            resets.append(stamp)
                    now = self.clock.now()
                    future = [stamp for stamp in resets if stamp > now]
                    self.state.update(phase="waiting", wait_started_at=now, retry_at=max(future) if future else now+RETRY_SECONDS, last_summary="Explicit usage limit; continuing the same saved batch after waiting.")
                    self.save()
                    continue
                if exit_code != 0 or not valid:
                    return self.halt("CLI failed or did not return the required result schema. Inspect local logs; no automatic retry.")
                if result["status"] == "all_done":
                    self.state.update(phase="done", last_summary=result["summary"])
                    self.save()
                    print("All done: " + result["summary"])
                    return 0
                if fingerprint(self.root) == self.state["workspace_before"]:
                    return self.halt("No saved workspace progress after completed_batch; stopping instead of repeating an empty batch.")
                self.state.update(phase="idle", successful_batches=self.state["successful_batches"]+1, thread_id=None, workspace_before=None, last_summary=result["summary"])
                self.save()
                print("Completed batch " + str(self.state["successful_batches"]) + ": " + result["summary"])
        except KeyboardInterrupt:
            self.save()
            print("Stopped by Ctrl+C. Local checkpoint retained for relaunch.")
            return 130
        except (OSError, ValueError, Stop) as error:
            return self.halt("Stopped safely: " + str(error))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--max-batches", type=int, default=50)
    parser.add_argument("--max-wait-hours", type=float, default=24)
    parser.add_argument("--retry-stopped", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if args.max_batches < 1 or not math.isfinite(args.max_wait_hours) or args.max_wait_hours <= 0:
        parser.error("Batch and waiting limits must be positive.")
    if args.dry_run:
        print(json.dumps({"workspace": str(ROOT), "command_example": command([args.codex], ROOT/"tools/batch-result.schema.json", ROOT/".local/batch-N.result.json"), "prompt_via_stdin": PROMPT, "max_successful_batches": args.max_batches, "max_cumulative_cap_wait_hours": args.max_wait_hours, "fallback_retry_minutes": 30, "executes_codex": False}, indent=2))
        return 0
    try:
        with ExclusiveLock(ROOT/".local/batch.lock"):
            executable = resolve_codex(args.codex)
            subscription_preflight(executable)
            return Engine(ROOT, executable, args.max_batches, args.max_wait_hours*3600).run(args.retry_stopped)
    except (Stop, OSError, ValueError) as error:
        print("Stopped: " + str(error), file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("Stopped by Ctrl+C; no new batch launched.")
        return 130

if __name__ == "__main__":
    raise SystemExit(main())

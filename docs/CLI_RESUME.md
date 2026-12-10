# Resume on another computer

Verified against official documentation on 2026-12-10. Install the current Codex CLI following [the official CLI guide](https://developers.openai.com/codex/cli/), then use `codex login` with the receiving person's own account. Clone the repository, or extract the ZIP and run `git init` in its root. Image-generation availability must be checked in that receiving installation; copying this kit does not install a generator or transfer the original chat.

## What limits mean

The Plus plan includes Codex CLI access. Current limits depend on model and workload; local and cloud use share an allowance and weekly limits can also apply. Use the usage dashboard or CLI `/status` for the actual reset time. Image generation can consume the allowance faster than text/code work. API-key work uses separately billed API usage. [Official pricing and usage documentation](https://developers.openai.com/codex/pricing/).

The CLI supports resuming saved sessions, but the documented resume command is not a promise to automatically wait through a cap and restart. The provided helper implements one delayed launch at a timestamp YOU choose after checking the reset time. It cannot bypass limits, discover every reset automatically, or guarantee a generator will be available. No scheduler has been installed on either computer.

## Start a small batch

From the kit root in PowerShell:

```powershell
codex login
.\tools\run-next.ps1 -DryRun
.\tools\run-next.ps1
```

The helper uses `codex exec --sandbox workspace-write` and runs one checkpointed batch. It does not disable the sandbox or alter billing. If your shell blocks unsigned local scripts, inspect the file and use your organization's normal script execution policy; the helper does not change it.

## Start automatically after a known reset

Keep a PowerShell terminal open and the computer awake. Supply a future ISO timestamp with the correct timezone offset; this is an example and must be replaced with YOUR dashboard's reset time:

```powershell
.\tools\run-next.ps1 -NotBefore '2026-12-11T10:30:00-05:00'
```

This waits locally and launches once. Ctrl+C cancels. If the account is still limited or another error occurs, it exits rather than retrying indefinitely. It is not a service: closing the terminal, logging out, or shutting down interrupts it. A sleeping machine will not launch until it wakes. The local exclusive lock prevents two helper instances from running on this kit at once.

## Continue the exact local session

For a session saved on this computer/account, use its explicit UUID:

```powershell
codex exec resume <SESSION_ID> "Read STATUS.md and continue the next small batch."
```

Or supply `-SessionId '<SESSION_ID>'` to the helper, optionally with `-NotBefore`. Explicit IDs avoid accidentally resuming another project's latest chat. [Official noninteractive/resume documentation](https://developers.openai.com/codex/noninteractive/).

For a different computer/account, begin a new session from STATUS.md and the repository files. Do not copy authentication files or assume local session IDs transfer. Frequent file checkpoints are the portable recovery mechanism. Keep logs and local runtime state under ignored `.local/`, and do not upload credentials to this public repository. The helper has been syntax/dry-run tested; it has not been run against a real usage-cap reset or billed generation on the receiving account.

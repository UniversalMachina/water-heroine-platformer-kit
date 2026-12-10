# Automatic asset batches and usage-limit recovery

The v1.0.2 kit includes a local automatic runner. This is custom project tooling built on [Codex's documented JSON events, structured outputs and resume command](https://developers.openai.com/codex/noninteractive/), not a claim that a chat prompt alone can restart itself.

## Start once on the receiving computer

Install Python 3.10+ and the [Codex CLI](https://developers.openai.com/codex/cli/). Sign in using the receiving person's own account. Clone the kit, or extract its ZIP and run `git init` in the extracted folder. From that folder:

```powershell
codex login
python tools/auto_assets.py --dry-run
python tools/auto_assets.py
```

Keep the terminal open and the computer awake. The helper runs sequential small batches from saved project instructions and checkpoints, rather than asking you to restart after every asset. It enforces the mandatory motion-reference and parallax gates through the batch prompt. It cannot supply missing image-generation tools or independently guarantee art quality; a required missing capability is a blocker.

## What happens at a usage limit

When a recognized CLI usage/rate-limit failure occurs, the helper saves the local session ID and waits. It uses a supported, unambiguous reported reset time when available; otherwise it periodically retries with a bounded delay. It then resumes that exact local session, or starts from the project checkpoint if the limit occurred before a session was created. A structured batch report can also signal an explicit image-tool usage limit, even when the surrounding CLI turn succeeded.

The runner continues to the next batch after a successful checkpoint. It stops when the planned queue is complete, a real blocker is reported, a non-limit error needs attention, no progress is made, or its configured batch/wait safety limit is reached. It never changes accounts, switches to paid API billing, disables the sandbox, or bypasses a service limit. Error formats can change: unknown errors stop with diagnostics rather than being retried blindly.

Defaults are **50 successful batches** and **24 cumulative hours waiting on limits**, tracked across restarts. Unknown reset times use a 30-minute retry interval. Use `--max-batches` and `--max-wait-hours` to choose different bounds. After a blocker or exhausted bound, fix the cause (or increase the bound), then explicitly add `--retry-stopped`; relaunching alone will not silently clear it. A completed queue stays stopped. Use `python tools/auto_assets.py --help` for options. Local execution state and logs live under ignored `.local/`; do not publish them. Only one runner may work on this folder at a time.

## Interruptions and limitations

Ctrl+C stops the runner. If it is closed or the computer restarts, run the same command again to continue from its saved local state and project checkpoints. A sleeping/offline machine cannot generate assets; this is not a background service or a wake-up scheduler. Nothing has been installed or started on the other computer remotely.

The CLI needs a valid login, installed image tools and sufficient permissions on that machine. Before running, the helper checks `codex login status` for ChatGPT login and rejects the standard API-key environment variables. This does not audit every custom model-provider configuration: use the official ChatGPT-backed provider for the intended subscription workflow. The helper does not change provider/billing settings. An authentication, missing-tool, network or unknown execution error requires attention; the runner does not retry every kind of failure. Usage limits may include a weekly cap, not just a five-hour window. Check the [official usage information](https://developers.openai.com/codex/pricing/) and the receiving account's dashboard. API-key usage is separately billed; the runner does not configure it.

For a different account/computer, copy project files and checkpoints, not `.local/` session state or authentication files. Local session IDs are only meaningful in the installation where they were created. The public package includes no credentials.

## Optional one-shot helper

`tools/run-next.ps1` remains available for one batch, either immediately or at an explicitly chosen timestamp. It is not the automatic recovery loop. For ongoing unattended batches use `tools/auto_assets.py` above.

The automatic runner is tested with simulated limit/reset, resume and failure scenarios without spending generation credits. A live five-hour reset and the receiving account's generator access have not been tested. See the release validation for the exact tests performed.

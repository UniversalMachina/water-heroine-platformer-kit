# Local automatic continuation — 2026-12-10

## Why the previous window did not resume

The local checkout was still at v1.0.1 before this check. Its run-next.ps1 is a one-shot launcher; its documentation explicitly says no scheduler was installed. GitHub subsequently added auto_assets.py in v1.0.2 and tightened error handling in v1.0.3. Those commits had not yet been merged locally. Inspection found no active project runner, no matching app automation, no user crontab and no project LaunchAgent. A prior chat promise had not yet become an installed schedule. Expiry of a usage window therefore had no local trigger to start work.

## Mechanism active now

Created with the app automation tool and verified ACTIVE: **resume-water-heroine-asset-production**, a same-chat heartbeat every30 minutes. Its durable prompt points to this kit's absolute directory, requires current checkpoint/manifest/review reads, preserves sources and explicitly honors reference/alpha/parallax gates. On an actual usage limit it checkpoints and exits the invocation; later scheduled runs may retry when permitted. It does not claim a known reset time or guarantee exactly five hours. It pauses on completion or a real blocker needing user action.

This is a local desktop continuation: leave the computer awake/online and app running. It is not a cloud job or power-on/wake service. The 2026-12-10 23:55 UTC scheduled invocation successfully generated and saved H01 drawing006, with source hash, actual references and static visual audit evidence. This proves scheduled execution and generator access. A real live limit→reset recovery remains untested. The creation call and persisted automation show ACTIVE; that is configuration evidence, not execution evidence.

## GitHub runner verification

Merged origin/main v1.0.3, commit5b5dca0, preserving prior status in audit/checkpoints. tools/auto_assets.py is available as an alternative CLI runner. Ran its simulated recovery suite:35 tests,34 passed, one Windows-only cancellation test skipped on macOS. Corrected only the test fixture's missing POSIX executable bit for the fake Windows .cmd shim; no production recovery behavior changed. Dry-run completed without invoking a model. No CLI production worker was started, so it cannot compete with the heartbeat. Do not launch both against this folder.

The runner defaults to50 successful batches,24 cumulative waiting hours, and30-minute fallback retries when no unambiguous reset timestamp is reported. It intentionally stops for missing tools, non-limit errors and exhausted bounds. A fresh CLI invocation is not proof it has the same image-generation tools as this app chat. Use signed-in subscription tools only; never configure separately billed image APIs as a silent fallback.

Official scheduling behavior: https://learn.chatgpt.com/docs/automations
Upstream recovery documentation: https://github.com/UniversalMachina/water-heroine-platformer-kit/blob/main/docs/CLI_RESUME.md

## Rechecked 2026-12-11 05:28 UTC

Fetched GitHub again: origin/main and local HEAD remain5b5dca0, with no newer upstream commits. The existing30-minute heartbeat remains ACTIVE. Thread history and checkpoint files confirm successful scheduled generation at04:25 and04:55 UTC; the latest source and audit were saved at04:58 UTC (December10,11:58p.m. Toronto). Those routine completions intentionally used DONT_NOTIFY. Generated assets remain local/unpushed, so absence of GitHub changes does not indicate absent production. No CLI production worker is running. This verifies scheduled execution, not a real usage-limit reset; the cause of the earlier two-hour gap is not established. Investigation evidence: audit/checkpoints/2026-12-11-auto-resume-investigation.json.

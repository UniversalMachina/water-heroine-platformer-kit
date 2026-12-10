# Bundle validation

Prepared 2026-12-10.

- The portable compositor reproduces the existing approved still pixel-for-pixel and asserts that pixels outside the heroine overlay remain unchanged.
- Source hero and environment PNGs are preserved; composition metadata records their SHA-256 hashes.
- Godot 4.5.1 imported the bundled assets headlessly with Dummy audio. All 11 preview checks passed, followed by a successful 120-frame startup smoke test.
- The PowerShell launcher parsed successfully and passed dry-run checks both with immediate checkpoint startup and with a timestamp plus explicit session UUID. No real billed Codex batch or usage-limit reset was tested.
- A separate reviewer checked the public handoff. See the release description for final package checks.

These are portability, composition and startup checks. They do not validate finished gameplay, a run cycle, future asset quality, or the receiving account's generator availability. No visible game window or audio was launched for these checks.

## Handoff correction v1.0.1

Documentation now requires inspected motion references, source-to-output pose/timing maps, controlled reference-guided generation, separate parallax layers, camera/stride integration tests and explicit completion evidence. The launcher prompt includes these gates. This release changes instructions, not art or gameplay; no new motion/scene gate is claimed passed. Existing package validation above refers to the unchanged preview; release notes record checks on the updated archive.

## Automatic runner v1.0.2 / v1.0.3

`python -m unittest discover -s tools -p test_auto_assets.py -v`: 35 tests passed on Windows with Python 3.11.9. Tests use fake workers/clocks and isolated temporary workspaces; no real Codex generation was executed. Coverage includes explicit/fallback reset waits, exact-session resume, early limits before a session exists, structured image-tool limits, durable restart, stopped/completed states, finite budgets, stale results, no-progress detection, malformed outputs/state, false limit text in tool output, auth/network precedence, explicit unknown/non-limit error codes and negated limit messages, exclusive locking, login preflight, safe npm-shim resolution and child-cleanup fallback. CLI help/dry-run and diff checks also pass.

These tests do not prove compatibility with every future CLI error format, a live account reset, or the receiving account's image tools/provider configuration. The runner stops on unrecognized errors. Art and game files are unchanged in this release.

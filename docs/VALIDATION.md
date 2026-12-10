# Bundle validation

Prepared 2026-12-10.

- The portable compositor reproduces the existing approved still pixel-for-pixel and asserts that pixels outside the heroine overlay remain unchanged.
- Source hero and environment PNGs are preserved; composition metadata records their SHA-256 hashes.
- Godot 4.5.1 imported the bundled assets headlessly with Dummy audio. All 11 preview checks passed, followed by a successful 120-frame startup smoke test.
- The PowerShell launcher parsed successfully and passed dry-run checks both with immediate checkpoint startup and with a timestamp plus explicit session UUID. No real billed Codex batch or usage-limit reset was tested.
- A separate reviewer checked the public handoff. See the release description for final package checks.

These are portability, composition and startup checks. They do not validate finished gameplay, a run cycle, future asset quality, or the receiving account's generator availability. No visible game window or audio was launched for these checks.

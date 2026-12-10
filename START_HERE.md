# Start here on the other computer

Download and extract the release ZIP, or clone the repository. Give the extracted folder to an agent that can read local files. For a browser-only GPT, upload the needed reference PNGs and these small Markdown briefs; a public URL alone does not guarantee that it can read a whole repository or write files back.

**Already working from an older kit?** Read the [production gates](docs/PRODUCTION_GATES.md) and audit your existing work against them first. Preserve your generated assets and local STATUS/manifest; merge updated tools/instructions without overwriting progress. Do not restart all generation blindly. If no motion reference was actually used, mark that animation `needs-fix` and repair the missing reference/pose validation before expanding.

## Art agent prompt

> Read AGENTS.md, STATUS.md and docs/PRODUCTION_GATES.md, then the linked creative and export contracts. Plan a small complete game and its asset manifest, then produce it in audited batches. Preserve the approved heroine and painterly Gabonese-inspired world. REQUIRED before animation: inspect a licensed side-view motion sequence, map poses/timing at 12 drawings/sec and use those frames as image-to-image pose guides; prove the run loop before expanding. Keep drawn whole bodies, stable colors/registration, real alpha and separate water FX; no rig or AI interpolation. Generate backgrounds as separate compatible parallax layers and modular terrain; test real layering, scroll seams and camera reversals. Include heroine states, enemies, water sword/dash/leap, regions, props and story interactions. Follow every evidence gate, fix failures, save source/prompts/metadata and checkpoint after each asset; continue without routine approval requests. If a required tool/reference/review is unavailable, record the blocker rather than claiming completion. No audio playback, unexpected paid API usage or publishing.

## Programming agent prompt

> Build a small Godot 4.5.1 action-platformer from this kit. Read AGENTS.md, STATUS.md, docs/PRODUCTION_GATES.md and the linked creative/export contracts. The project is currently a visual preview with one heroine pose. Implement the first playable slice before expanding the planned small game: run, jump, water sword, water dash/leap, one enemy, a checkpoint and a sacred-water destination. Keep the heroine small, no decorative HUD/audio/visible editor launch during automated work. Use placeholders honestly until assets pass their gates. Keep responsive 60Hz physics and 12/sec drawings, match travel to stride, and test acceleration, stops, reversals and state transitions. Integrate actual separate parallax layers, modular terrain and separate water FX; test seams, camera movement, collision and attack events. Checkpoint after each milestone and continue the planned scope without routine approvals. Record licensed dependencies and distinguish native captures from external mockups.

The receiving account signs in independently. Do not transfer authentication files. Cloning this public repository does not grant push rights; work locally or create a fork if desired.

## Automatic continuation

For the CLI workflow, after installation/login run `python tools/auto_assets.py` from the kit root. The v1.0.2 runner processes sequential batches and waits/retries on recognized usage limits; keep the computer awake and terminal open. See [setup and limitations](docs/CLI_RESUME.md). A prompt pasted into browser ChatGPT does not install or start this runner. Existing work should be preserved and audited, not overwritten with the ZIP's initial STATUS.md.

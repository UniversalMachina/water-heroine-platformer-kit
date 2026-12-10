# Water Heroine — platformer art kit

A portable handoff for a small, painterly 2D action-platformer inspired by Gabonese landscapes and storytelling. Start with the picture below, then give **[START_HERE.md](START_HERE.md)** to your art or programming assistant.

![Current genuinely layered composition](previews/heroine-composed.png)

## What is ready

- One independently generated, transparent heroine pose with the latest simplified costume.
- Separate sunset, forest and ground PNGs; a reproducible layered composition.
- User-provided character/world references, story brief, animation contract and prioritized asset queue.
- A minimal Godot visual preview. This is a presentation starter, not the complete game.
- An automatic checkpoint-based CLI runner that waits/retries on recognized usage limits, plus an optional one-shot delayed launcher.

**No finished run, jump, attack or enemy animation is included.** Older rejected designs and experimental interpolation are intentionally excluded. The current single pose must not be advertised as a completed animation.

## Open or download

Use the release ZIP for a portable copy, or clone this repository. No account from the original workstation is needed to view the files. Open `project.godot` with Godot 4.5.1 or compatible Godot 4.x. The preview has no audio. See [game/README.md](game/README.md) for its controls and limitations.

To rebuild the still, install Python and run `python -m pip install -r requirements.txt`, then `python tools/compose.py`. The image is assembled from separate assets, not regenerated as a single scene.

## Handoff files

| File | Purpose |
|---|---|
| [START_HERE.md](START_HERE.md) | Copy-and-paste prompts for another GPT |
| [docs/PRODUCTION_GATES.md](docs/PRODUCTION_GATES.md) | Mandatory motion-reference, parallax and integration evidence before expansion |
| [docs/CREATIVE_BRIEF.md](docs/CREATIVE_BRIEF.md) | Character, art direction, world, story and gameplay |
| [docs/ASSET_QUEUE.md](docs/ASSET_QUEUE.md) | Ordered generation batches and acceptance criteria |
| [docs/ANIMATION_CONTRACT.md](docs/ANIMATION_CONTRACT.md) | 12 drawings/sec, registration, exports and review |
| [STATUS.md](STATUS.md) | Persistent progress and next action |
| [docs/CLI_RESUME.md](docs/CLI_RESUME.md) | Start the automatic batch runner and understand limit recovery |
| [docs/PROVENANCE.md](docs/PROVENANCE.md) | Origins, rights and scope |

The public kit is a curated snapshot with fresh history. It contains no original account credentials, chat history, personal gift text, downloaded engine, or model cache.

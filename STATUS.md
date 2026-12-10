# Checkpoint

Snapshot: 2026-12-10. Stage: approved static design and separate layers; animation production has not begun for this final design.

Completed: `assets/heroine/heroine.png`, three `assets/environment/*.png` layers, `previews/heroine-composed.png`, background and transparent placement overlay. The final still uses actual alpha composition. Heroine occupies approximately 180 of 720 vertical pixels. Godot project is a visual preview only.

Next action: read docs/PRODUCTION_GATES.md, inspect the approved hero/scene and verify reference-guided image-editing capability. Complete P00 (finite game plan/manifest), then R01 (licensed full run reference, source-to-target pose/timing map and inspected reference loop). Only then generate H01 using those reference frames plus the approved heroine. Prove the run in actual separate sunset layers before expanding. Eight drawings is an estimate, not a forced count.

Handoff correction v1.0.1: motion references are mandatory inputs, not optional inspiration. Image-to-image output still needs validation. Separate-layer parallax production, actual scrolling/camera checks and full-game asset planning are explicit gates. No new motion reference or animation has been produced by this documentation correction; work done on another account has not been inspected here.

Automation update v1.0.3: `python tools/auto_assets.py` runs sequential checkpointed batches with bounded waiting/retries on recognized usage limits. Read docs/CLI_RESUME.md before starting on the receiving computer. Thirty-five simulated recovery tests pass; no live usage reset or asset generation was run for this update. Existing art-production next action above is unchanged.

Known limitations: no finished animation; current background uses mirror repetition rather than artist-authored seamless terrain; no finished combat, enemies, level collision or complete story script. Texture consistency and natural motion remain to be proven across drawings.

For each batch append: date; asset ID; files saved; exact tools/prompts; tests and visual inspection performed; remaining defects; acceptance status; exact next action. If interrupted, inspect existing files before generating again.

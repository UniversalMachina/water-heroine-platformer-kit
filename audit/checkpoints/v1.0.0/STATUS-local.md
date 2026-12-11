# Checkpoint

Snapshot: 2026-12-10. Stage: approved static design and separate layers; animation production has not begun for this final design.

Completed: `assets/heroine/heroine.png`, three `assets/environment/*.png` layers, `previews/heroine-composed.png`, background and transparent placement overlay. The final still uses actual alpha composition. Heroine occupies approximately 180 of 720 vertical pixels. Godot project is a visual preview only.

Next action: inspect the approved hero and face reference, verify image-generation capability, then create H01, the 8-drawing right-facing run-cycle proof described in docs/ASSET_QUEUE.md. Review a full repeated loop before producing any other animation state.

Known limitations: no finished animation; current background uses mirror repetition rather than artist-authored seamless terrain; no finished combat, enemies, level collision or complete story script. Texture consistency and natural motion remain to be proven across drawings.

For each batch append: date; asset ID; files saved; exact tools/prompts; tests and visual inspection performed; remaining defects; acceptance status; exact next action. If interrupted, inspect existing files before generating again.

2026-12-10 — Production resumed locally. Read all required briefs, inspected heroine/composed scene/face references, verified built-in image_gen. Added docs/PRODUCTION_PLAN.md for three regions, ability events, enemy/boss scope and quality gates. H01/source/run-atlas-v1.png and H01/PROMPT.md saved. First atlas rejected for repeating the same half-stride and unchanged arm swing. Next action: correct the second half of H01, then export and inspect actual-size loop/alpha. No other heroine animations accepted.

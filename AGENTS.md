# Working rules

Read STATUS.md first and use relative paths. Work one small asset or implementation batch at a time; save progress immediately after each completed file. Never rely on the previous account's chat history.

Mandatory production gates are in docs/PRODUCTION_GATES.md. Read them before generating anything. A motion reference must be inspected and used as the pose/timing guide, not merely mentioned. Passing a gate means saving evidence and correcting defects; it does not require routine user approval. Continue sequentially through the planned queue when authorized, within available usage. Under tools/auto_assets.py, complete one checkpointed batch and return the requested structured result; the runner starts the next batch or waits on a reported usage limit. The optional PowerShell one-shot launcher still runs only one batch.

- Preserve the latest painted heroine and the dark-plum/crimson/orange scene palette. Use docs/CREATIVE_BRIEF.md as the current design authority; older reference details can be superseded there.
- Whole-body hand-drawn/painted animation at 12 drawings/sec; responsive rendering and physics at 60fps/Hz. No skeletal rig or AI frame interpolation.
- Before character animation, obtain a suitable licensed side-view motion sequence, map its poses/timing to the target cadence, and prove its loop before image-to-image character replacement. Inspect the generated result against that guide; replacement does not guarantee preserved timing or anatomy.
- Preserve consistent scale, registration and color. Do not independently auto-crop/resize each drawing. No white matte, bright edge flecks or background color contamination.
- No audio playback or visible game/editor launch during automated work. Use headless Godot with Dummy audio; label externally composited footage as an animation mockup.
- Keep raw generation outputs and exact prompts. Put new work under assets/generated/<asset-id>/; keep the approved originals intact. Separate water effects from the body.
- Environments must be independently usable far/middle/near/foreground/terrain assets with documented placement and scrolling, not a flattened generated scene. Validate alpha, continuous coverage, seams, camera reversals and gameplay readability in an assembled parallax test.
- Test only relevant behavior. Visual quality requires actual-size inspection, not just passing a script.
- Use licensed references; record origin and license before redistribution. Cultural inspiration is not a claim of authenticity.
- Do not spend separately billed API credits without the user's authorization. Do not publish, push, or share local execution logs automatically.
- Update STATUS.md with completed files, validation, defects and one exact next action. Mark queue rows complete only when their acceptance criteria are met.

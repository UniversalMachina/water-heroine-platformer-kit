# G00 geometry logic revision — needs-fix

The physics model’s leap state was not settable by a grounded input and the test incorrectly looked at a post-fall respawn after running too many frames. Corrected leap impulse to900px/s and made the reach check observe the body while crossing the raised edge. Five deterministic fixed60Hz model tests now pass:64px step,192px dash gap,192px raised-channel leap, checkpoint fall/respawn and camera bounds. The raised channel starts at2560 and is192px above floor; the leap crosses its left boundary while above y428 in the model.

Layout-v2 now consistently places floor0..1408,192px gap1408..1600, floor1600..2560, and channel2560..3840 at y428. This supersedes stale initial256px-gap/2816-channel values in layout-v1 and the descriptive draft. Checkpoint remains1024; destination3584. Placeholder dash0.50s,600px/s; leap900px/s. Values are candidates for the slice model, not validated game feel.

These Python model checks do not run Godot. Binary absent on current PATH/checked locations; scene script, collision feel, input, camera interpolation and real-time physics remain unverified. The GDScript placeholder now uses explicit foot-y/collision rectangles, a0.50s dash,900px/s leap, bounded camera, checkpoint and segment-aware floor rendering. It was reviewed statically but cannot be parsed/executed without Godot. No visual/native acceptance.

Next: run Godot headless parse/runtime as soon as the executable is available; fix any parser/runtime faults and exercise jump, dash, leap, fall/respawn, step and bounds. Current tests cover the reference Python model only. Then produce W01-right-end using ground.png and T00v5 actual image references.


## Scene resource correction — 2026-12-16 21:40 UTC

Static inspection found the newly added .tscn accidentally duplicated its external script/node block. Rewrote it to one valid-looking scene resource declaration. Five Python model tests still pass. Godot remains absent, so even this simple scene has not been parsed by the engine.

Next: obtain/run Godot for parser/runtime checks, and align the simplified Python reference model with the GDScript implementation before claiming movement consistency.


## Engine availability recheck — 2026-12-16 22:49 UTC

Rechecked PATH and standard application/package locations; no Godot executable is installed. Did not change code or infer a test result. The Python model’s five checks remain its only dynamic validation. Native scene parse/runtime still blocked on engine availability.

Next: when Godot is available, run headless with Dummy audio, resolve parse/runtime issues, and compare a scripted traversal against the Python reference. Until then, keep G00 marked needs-fix and do not treat planned terrain as engine-validated.


## Engine availability recheck — 2026-12-16 23:32 UTC

Godot remains absent from PATH. No changes or engine claims this check-in. The existing Python model tests do not validate the GDScript scene.


## Engine availability recheck — 2026-12-17 02:10 UTC

No Godot executable found on PATH or standard app/package paths. No code change or engine validation claimed. Existing Python reach checks remain separate from GDScript execution.


## Engine availability recheck — 2026-12-17 02:41 UTC

Godot remains unavailable. The placeholder scene stays unparsed and unexecuted; no new test or code change this cycle.


## Engine availability recheck — 2026-12-17 03:14 UTC

No Godot executable found on the current PATH or standard install paths. No code changes or engine tests this cycle.


## Engine availability recheck — 2026-12-17 03:53 UTC

Godot remains unavailable on PATH. No source change or engine test was performed.


## Engine availability recheck — 2026-12-17 04:38 UTC

Godot is still unavailable on PATH or the checked standard install locations. No code change or engine validation this cycle.


## Engine availability recheck — 2026-12-17 05:20 UTC

Godot remains unavailable on PATH. No code change or engine test this check-in.


## Engine availability recheck — 2026-12-17 05:56 UTC

Godot remains unavailable on PATH. No code or test change this check-in.


## Engine availability recheck — 2026-12-17 06:40 UTC

Godot still absent on PATH. No code changes or engine tests this cycle.


## Engine availability recheck — 2026-12-17 07:20 UTC

Godot still unavailable on PATH. No engine execution or code change this cycle.


## Engine availability recheck — 2026-12-17 07:56 UTC

Godot remains unavailable. No GDScript parse/runtime evidence or code edits this cycle.


## Engine availability recheck — 2026-12-17 08:40 UTC

Godot remains unavailable on PATH. No code change or engine test this check-in.


## Engine availability recheck — 2026-12-17 09:13 UTC

Godot is still unavailable. No new code or test evidence this check-in.

# Drawing and integration contract

12 drawings/sec describes exposure timing, not a requirement for exactly 12 drawings in every action. The initial 8-drawing run loops in 8/12 seconds. Each drawing lasts 1/12 second (five display frames at 60fps). Hold poses only deliberately; never insert an empty reset frame. Do not blend/crossfade drawings or synthesize AI interpolation.

## Files and registration

Export one sRGB RGBA PNG per drawing on a fixed 512x512 canvas, named `frame_000.png`, etc. Proposed common ground/root pivot is (256,440), with a neutral body height around 360px; display at scale 0.5 for about 180px height. Verify that this leaves enough hair/limb margin before locking H01. If it does not, choose a larger common canvas and record it once before producing the other states.

Register to the character root/hip trajectory and documented ground line, retaining natural bob and airborne clearance. Do not stretch every silhouette into a common bounding box, pin every foot to the same location or recenter every PNG independently. Near/far limb identity, hair volume, face, costume colors and rim-light direction must remain consistent. Maintain a clean alpha edge with correctly colored semitransparent pixels; inspect on white, black and saturated scene backgrounds.

Keep generated originals in `source/`, aligned exports in `frames/`, exact prompt and references in `PROMPT.md`, and a metadata JSON alongside. Proposed metadata: asset_id, status, canvas_size, pivot, display_scale, drawing_fps, loop, frames [{file,duration_ms,pose}], root_motion_mode, ground_line_y, events, provenance. Use duration_ms 83.333333 per default drawing and an accumulated timer, not rounded 83ms tick intervals. Keep position motion in gameplay code; document the intended stride travel for foot-slip tuning.

Sword/water trails, dash bursts, droplets and impact effects are separate transparent assets attached at named events/anchors. Body frames must remain reusable without effects.

## Meaningful review

Review at actual gameplay size, slow motion, and frame-by-frame. Check contact/down/passing/flight progression for both legs; smooth arcs; squash and stretch through drawn poses; foot contact/sliding; anatomy; stable root; no sudden hair or cloth volume jump; and the last-to-first seam. Watch acceleration, stop, reversal and animation-state changes. Keep motion references and their license/attribution when used.

Export a silent 60fps repeated-loop preview, plus a labeled contact sheet and alpha comparison. Label external composition as a mockup; do not call it captured gameplay. Record what was actually inspected and unresolved defects. A PNG count or successful engine import alone cannot approve motion quality.

## Scene layers

Current source dimensions: hero 1402x1122; far 1672x941; middle 1774x887; ground 2172x724. The source heroine includes generous alpha space; its solid-alpha bounds are (285,13,1121,1105). The still uses guarded crop (283,11,1123,1107), uniform scale 180/1092, display size 138x181 at (361,440). Do not resize the entire uncropped source to 180px height.

See assets/environment/layout.json and previews/composition.json for exact layout. Ground collision belongs at the visible surface, not the top of the PNG's transparent padding. Suggested parallax rates relative to camera: far 0.06, forest 0.25, ground 1.0. Current mirror tiling is a prototype compromise; future art should have reviewed seamless edges.

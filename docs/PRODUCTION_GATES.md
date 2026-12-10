# Mandatory production gates

These requirements preserve lessons from the earlier failed animation and scene trials. They apply even if a short chat prompt omits them. They are evidence requirements, not repeated user-approval requests. Do not mark a gate passed until its files and inspection results exist. The current kit provides one pose and static layers; none of the motion gates have passed yet.

## 0. Plan the small game and check capabilities

Read CREATIVE_BRIEF.md and inspect the actual approved heroine, face reference and layered scene. Confirm access to image editing with references, file export and visual inspection; do not assume a repository URL enables these tools. If unavailable, save the limitation and exact next action.

Write `docs/GAME_PLAN.md` and `docs/ASSET_MANIFEST.json` before bulk generation. Cover a compact beginning/middle/end, the sacred-water restoration, region order and palette, enemy roles, water-sword/dash/leap progression, checkpoints, transitions and story interactions. A boss is optional only if it serves this small plan. Extend ASSET_QUEUE.md to cover the plan; it is a starter queue, not an exhaustive production inventory. For every asset record ID, purpose, region, dependency, source/reference, layer or animation state, size, pivot/anchors, drawing timings, events, loop/repeat rules, intended game scale, output paths and acceptance status. Set a finite scope; do not invent a huge game.

## 1. Prove the motion before character replacement

Before producing the final run, find and inspect an actual side-view complete run-cycle sequence with documented permission for the intended use (public-domain/CC0 or compatible licensed material preferred). Do not use another game's sprite art without permission. Save source URL, author, license/terms and attribution in `references/motion/<asset-id>/PROVENANCE.md`; distribute source frames only when permitted. If no suitable sequence is accessible, report the blocker rather than substituting unrelated generated poses.

Map the selected reference onto a complete 12-drawings/sec cycle. Save `pose-map.json` with original source fps/exposures, source frame/time, target index/exposure, near/far leg identity, contact/down/passing/flight phase, hip/root position, supporting foot and intended travel. Preserve the source's relative phase rhythm and explicitly document any retiming to 12/sec; do not claim unchanged source timing after changing cadence. Keep both legs' strides and the wrap seam. Eight drawings is an initial proposal, not a forced fit; use a justified count. Do not confuse the playback rate with the total number of drawings.

Make a silent repeated reference/pose-guide loop and inspect weight shifts, arcs, contact and first-to-last continuity before spending generations on costume detail. Record the loop's intended stride distance and movement speed. An in-place reference does not prove world travel speed: estimate it from stance-foot travel and tune against ground motion. Obtain appropriate action references for jumps, attacks and enemy motions too; dash/water actions can combine a reviewed movement guide with intentionally authored anticipation, flight and recovery poses.

## 2. Transfer the approved heroine onto the guide

Use the mapped reference frames as actual image-to-image pose guides together with the approved heroine design; do not merely mention a reference in text. Generate consistent whole-body painted drawings. Keep the guide's pose progression, scale, root trajectory and camera angle while preserving the latest face, bare cheeks, simple dress, ivory hem and hair volume. The final rendering must be drawn/painted, with no visible skeletal/cutout rig and no generated frame interpolation.

Character replacement is not a timing/anatomy guarantee. Compare every output against its assigned guide, including torso/head landmarks and near/far limb identity. Correct outliers and preserve deliberate squash/stretch, natural vertical bob, limb arcs and trailing hair/sash overlap. Compare face/hair masses, lighting and palette across the whole loop, not only its best still. Keep broad paint regions anchored to the forms; no random marbling, moving texture noise or shifting highlights. Do not repair jitter with crossfades or independently resizing each frame.

Require true RGBA output. If the tool requires a solid background, use clean white as the extraction source and remove/decontaminate it before export; white is never a runtime backdrop. Preserve intentional ivory costume/eye details. Review edges over dark plum, white and saturated turquoise, both enlarged and at actual scaled size. Inspect isolated bright/ivory contour flecks even when no white rectangle remains; do not delete all ivory pixels indiscriminately. Reject matte specks, opaque rectangles and a blank white frame at the loop reset.

## 3. Prove motion at actual game scale

Follow ANIMATION_CONTRACT.md. Save a contact sheet, guide-versus-result comparison, silent 60fps repeated loop at about 180px character height on a 720px canvas, and a close-up. Inspect at normal speed and frame by frame. Record color/anatomy consistency, registration, feet/ground contact, hair/sash continuity, foot sliding, cadence and the last-to-first seam. Review acceleration, stop, restart, left/right reversal and idle/run/jump/attack transitions. If mirroring the asymmetrical outfit, document that compromise or author the other direction.

During integration keep gameplay/root motion separate from drawing changes. Match actual ground-relative travel to authored stride and stance, with explicit cadence/phase policy for acceleration; do not simply run the cycle whenever a movement key is held. Avoid running in place against a wall or cycling from passive platform motion. Use accumulated exposure timing, stable phase transitions and state-driven jump/fall holds. Test 30/60/120 render conditions where supported against fixed 60Hz physics and check interpolated camera/player positions. Reset interpolation correctly on teleports/respawns; if moving platforms are used, align their rendered and physical contact motion. No frame-rate-dependent movement, blank frame resets, or physics-frame camera judder. Record actual conditions tested; unavailable native capture is an open integration check, not a pass. A composited loop is an animation mockup, not engine footage.

## 4. Build genuinely separate parallax scenes

For each region first make a small palette/composition study, then separate reusable source assets: opaque far sky/landscape, transparent middle forest/landmarks, near scenery, sparse foreground occluders, and modular walkable terrain/ledges/walls. Layer responsibilities can be combined only if the manifest explains why; never bake the heroine, UI or all depth planes into one generated landscape.

All layers must share horizon, side-view perspective, lighting direction, palette and intended 1280x720 framing. Paint scenery behind potential foreground gaps so camera travel cannot expose holes. Preserve genuine alpha, useful margins and a common coordinate/placement contract. Keep repeated vegetation separate from unique landmarks such as the sun or sacred rock; do not mirror/repeat suns or major landmarks across the level. Current mirrored prototype strips are not a finished environment standard.

Record per-layer source size, display scale, position, z order, camera parallax factor, scroll axis, repeat mode and valid camera bounds. Starting relative factors: far 0.06, middle 0.25, near 0.5, terrain 1.0, sparse foreground around 1.1; tune visually rather than treating these numbers as universal. Waterfalls/rivers can have separate looping FX. Use transparent middle/near/foreground assets and keep the body/platform readable; foreground must not hide enemies, landing edges or attack tells.

Terrain needs explicit visible contact lines, tile join rules and collision guides independent of transparent padding. Include platform ends, vertical sides, elevated ledges and transition pieces required by the level plan; a continuous floor strip alone cannot supply a jumping level.

## 5. Test the assembled scene before expanding

Actually composite the separate heroine, far/middle/near/foreground and ground assets; preserve the independent sources. Test sustained travel, stop/start, both directions, camera reversals, vertical camera travel if used and full intended camera bounds. Inspect seam crossings, edge gaps, repeated landmarks, layer order, contact alignment and camera-relative jitter. Show the heroine at gameplay scale in every regional palette and during bright turquoise combat FX. Reject washed-out scenes or styling that makes her look pasted on.

First milestone: one reviewed reference-driven run in the approved sunset parallax scene. Next: a short playable slice with run/jump, water sword/dash/leap, one enemy, checkpoint and destination. Verify attack anticipation/active/recovery events, hitbox timing, FX anchors, telegraphs, damage, respawn and traversal gaps. Finish this before generating entire regions or enemy rosters. Art-only agents deliver the assets and record pending engine checks for the programming agent.

## 6. Checkpoint and continue

After each asset save raw outputs, exact prompts and references actually supplied, aligned exports, metadata and a brief review in `assets/generated/<asset-id>/REVIEW.md`. Update STATUS.md, ASSET_QUEUE.md and the manifest; use statuses planned/in-progress/needs-fix/accepted rather than calling every generated file finished. Save concrete defects and one exact next action before a usage interruption. Continue through the finite plan after each passing gate without routine user confirmation; pause only for a real missing capability/input, usage limit or out-of-scope cost. Do not claim a test was performed when no one inspected it.

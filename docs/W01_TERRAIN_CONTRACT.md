# Sunset terrain coordinates and reuse contract

Provisional production contract, December13. This repairs the real layered scene and defines the finite slice; it does not certify H01 motion or create new regions. G00 must test traversal geometry before final terrain generation, following GAME_PLAN's strict order. Existing game/preview.gd is only a still/parallax study; no playable collision layout was found there.

Reuse the approved ground strip provisionally. Its2172×724 RGBA source maps uniformly to1152×384 (scale384/724). The art contact is sourcey528 → displayy280.0442, so place its top at worldy339.9558 for floor620. Integer-rounded mockups use340. Grass is decorative, not collision. Preserve the full source and map collision to the intended surface, never the transparent canvas top. No independently stretched1024px replacement is required.

The isolated right-to-left butt join, same orientation without mirroring, shows no broad color/height discontinuity on white/plum/turquoise at native and game scale. Display opaque surface at both edge columns is280. A tiny irregular painted lip and repeating rock/grass motifs remain. Alpha range0..254, low-alpha residue and slightly translucent interior remain recorded; this is a provisional reuse decision, not clean-alpha or continuous scrolling acceptance. Source/reference and statistics are in W01-floor/audit-existing-v1.

| Module | Canvas in game pixels | Contact/anchor | Join responsibility |
|---|---|---|---|
| Floor reuse |1152×384|0,280.0442|same-orientation horizontal repeat, period1152|
| Left end |512×512|32,128|left cliff atx32, right edge meets floor|
| Right end |512×512|480,128|left edge meets floor, right cliff atx480|
| Wall |512×512|0,0|solid side/filler under caps, explicit collider|
| Ledge |512×256|0,128|finite raised platform with painted underside|
| Transition |512×512|0,128|flat entry into restored channel, no new slope mechanic|

Cap anchor is the **visible cliff edge**, not canvas origin. Align top contacts, then match the floor's ochre lip, plum/crimson/indigo strata and lighting. Transparent outer margins cannot shorten a gap collider. Keep unsupported sides transparent, and paint meaningful undersides for visible elevated pieces. Do not mirror the cap to obtain the other side without a separate lighting/join review. A wall's collider comes from layout geometry, not the first nonzero-alpha pixel. Avoid seams by drawing shared boundaries consistently; do not overlap differently colored alpha edges blindly.

Draft layout uses world3840×720, floor620 and camera0..2560,y0: floor0..1408; gap1408..1600 (192wide); floor1600..2560; upper channel2560..3840 at428 (192rise). A low step576..832 at556 teaches a64px jump; checkpoint1024; destination3584 on the upper channel. These dimensions are design candidates, not tested jump/dash/leap reach. G00 should tune them with placeholder collision and fixed60Hz movement before locking final cap/ledge placement. No moving platforms or extra rooms.

Keep scenery factors/z order from T00v5. Terrain is factor1,z30, bodyz40. Repeated floor must stop at the gap; draw a right end before and left end after it. Merge adjacent top colliders to avoid tiny seams. Contact lines remain horizontal; decorative grass/stone chips do not change collision. Never use a cropped PNG's transparent padding as the platform height. Test ground/wall contacts, gap falling, spawn/respawn, landing and camera bounds headlessly with Dummy audio when possible.

First missing art is the **right end**, after G00 geometry. Use approved assets/environment/ground.png and a T00v5 scene view as actual generation references. Preserve the golden-ochre lip and plum/crimson face, supply a transparent outer right cliff, and verify its left butt join at floor620 with H01r7. Floor itself can be reused; no new full terrain strip generation is justified by this audit. All body/FX/native acceptance gates remain open.


## G00 reach-model update — 2026-12-16

The first geometry probe failed the256px dash gap: a600px/s dash lasting0.38s travels about228px before player-width margin, and its center ended at1530 before the far side. Reduced the draft gap to192px (1408..1600) and increased provisional dash duration to0.50s; checkpoint remains1024, upper channel begins2560 and rises192px. Four deterministic model tests pass (64px step jump,192px dash gap, fall/respawn and camera bounds). These are code-model checks only; Godot and native physics are still untested. Do not lock terrain dimensions until engine execution and a direct water-leap reach check.

The explicit G00 layout is assets/generated/G00/layout-v2.json; it supersedes the initial draft geometry.

# Small complete platformer — production plan

Direction dated 2026-12-10. User authorizes continued local production through the queue, overriding START_HERE's routine stop-after-batch instruction. Existing approvals and originals remain authoritative. Use built-in image generation only; no separate paid API, publication, audio or visible engine launch.

## Playable slice first

One sunset room teaches running, a low jump, water sword against a thornling, a checkpoint, a dash gap, a water-leap ledge and a sacred spring. Heroine is about 180px high in a 1280×720 viewport. Body drawings play at 12/sec; simulation remains 60Hz. All water effects are independent sprites. No interpolation or puppet animation.

Production gates: H01 run proof → idle/jump/sword and sword FX → dash/leap and their FX → hurt/return → thornling → terrain/interaction props. Inspect whole-body identity, motion order and wrap seam, palette, registration and alpha at gameplay scale after each batch. Generated drawings are AI-authored painted frames, not a claim of human hand drawing. Do not mark visual approval from automated metrics alone.

## Three short regions

1. **Ember Canopy** (slice): plum/indigo rainforest against crimson sky and concentrated orange sun. Ochre paths and turquoise living water. One thornling and the Rootbound Keeper miniboss guard a blocked spring. Freeing trapped water restores vegetation; defeated creatures dissolve into leaves, without gore.
2. **Rainfall Steps**: emerald foliage, blue river, pale cyan waterfall accents; dark blue rock supports legible warm heroine silhouettes. Water-leap ascents, dash gaps, one original reed-skimmer enemy and a Cascade Sentinel encounter. Repair channels to carry water to a dry grove.
3. **Heart of the Rock**: violet monumental stone, restrained teal channels and ivory light; open negative space around combat. Reuse established enemy behaviors in new arrangements. A final Wellspring Warden seals the source. The heroine freely gives her stored water to restore it, then is carried safely out by the returning river. Love, trust, renewal and chosen sacrifice are expressed through action; no invented sacred Gabonese symbols or traditional names.

## Abilities and readable events

- Sword: 2 anticipation, 2 strike, 3 recovery drawings; active strike on drawing 2. Separate hand-attached arc and enemy-attached impact.
- Dash: 2 start, 2 travel-loop, 2 end drawings. Fixed gameplay duration; ground recharge. Wake trails behind hips; start burst attaches to launch point.
- Leap: 2 launch, 2 rise, 2 recovery drawings, then ordinary airborne state. Vertical water column stays at launch point; controls remain horizontal.
- Hurt/death/return: brief recoil; non-graphic collapse; spring-lit return. Respawn uses the checkpoint, with a visible recovery pose and short protection.

## Expansion asset budget

Finish existing H01–H07, F01–F03, E01, W01–W04 rows before broadening. Add E02 reed-skimmer (idle/move/attack/hit/dissolve), B01 Rootbound Keeper (idle/tell/slam/recover/hit/release), B02 Cascade Sentinel (idle/tell/surge/recover/hit/release), B03 Wellspring Warden (idle/tell/sweep/recover/hit/release). Each encounter needs a distinct silhouette and readable anticipation. W03/W04 each require separate far, middle, near and terrain images; no flattened scene passed off as layers. Small props include checkpoint dry/lit, source closed/restored, stone marker, fern, broadleaf plant and rock. Reuse simple particles only when appropriate; do not claim missing animations complete.

## Delivery and audit

Each asset folder contains untouched generated source, exact PROMPT.md, exported fixed-canvas frames, metadata, contact sheet, alpha inspection, silent 60fps mockup and REVIEW.md. Track accepted, provisional and rejected separately. Keep failed sources and correction prompts. No independent silhouette resizing. Uniform atlas scaling and documented per-cell registration are allowed; pose anatomy cannot be repaired by warping. Save progress after every generated asset.

Original references retain the provenance limits in docs/PROVENANCE.md. All new names and creatures are original fantasy. No historical authenticity is asserted.

## v1.0.1 scope and dependency correction

This section supersedes the earlier three-boss suggestion: exactly two encounters, Rootbound Keeper at the sunset exit and Wellspring Warden at the final source. Rainfall Steps focuses on traversal and reed-skimmers, without a separate boss. Three short rooms, about 8–12 minutes total; no inventory, skill tree, branching story or moving platforms. ASSET_MANIFEST.json is the finite state/layer inventory; counts stay provisional until reference review.

Ember Canopy opens at a dry spring, teaches run/jump and sword, activates checkpoint at x≈1000, teaches dash across a short gap, then leap onto the restored channel ledge. Its source marker completes the first slice; the Keeper encounter is added only after that slice works. Water carries the heroine into Rainfall Steps; checkpoint at entrance and the high channel gate gives a clear exit into Heart of the Rock. Final checkpoint precedes the Warden. Offering the stored water unlocks the source; the river returns the heroine alive to the first grove. Restored spring/plant variants convey the ending without exposition or religious labels.

Strict order: P00 plan/manifest → R01 actual licensed run mapped and reviewed → H01 guide-driven transfer plus T00 real sunset layer test → G00 placeholder slice (collision, camera, run/jump, dash/leap, sword events and FX anchors, enemy, checkpoint, destination) → required final body/FX/enemy/terrain/props → review complete slice → region expansion and bosses. Placeholder code may be built during early art review; it does not certify final art. Native checks remain explicitly pending if the engine or native capture is unavailable.

First-room camera is horizontal only; target world width 3840, camera x∈[0,2560], y=0. Far landscape is one oversized bounded plate, never mirrored or tiled; near/foreground do not hide landing edges. Full bounds and reversal are tested before acceptance. Subtle themes remain love, freely chosen giving, restoration and return.

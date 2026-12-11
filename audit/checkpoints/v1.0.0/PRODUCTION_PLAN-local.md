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

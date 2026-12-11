# T00 actual layered test — needs-fix

## Historical assembly audit — 2026-12-11 11:55 UTC

This review file was missing; created now rather than claiming earlier inspection evidence. Preserved all existing sources, metadata, screenshots and20-second movie. The historical composition uses actual approved far/middle/terrain layers plus rejected/unaccepted H01v3, not a flattened newly generated scene. Placement/factors/source hashes are in original metadata.json. No near/foreground or modular jumping terrain exists yet.

Visually inspected all eight full1280x720 saved snapshots:camera0,575,1151,1152,1153,1920,2559,2560. Inspected11 exact decoded movie samples across initial stop, forward middle, maximum bound, reversal hold, leftward return and final stop; files/times/hash/encoding in audit-2026-12-11/movie-samples.json and path-sample-board.png. These discrete samples do not establish continuous temporal smoothness. No new generation or native engine test this batch.

Observed: one sun remains in the far plate; no mirrored/repeated sun. Viewport coverage remains complete at both extremes and intermediate samples. Plum/crimson/orange palette stays saturated, heroine silhouette remains distinguishable against dark lower foliage, and contact line stays near620. The1151→1152→1153 and2559→2560 snapshots show no gross blank gap or abrupt scenery jump. Terrain motifs repeat visibly; this does not establish artist-authored seamless/modular terrain. Middle vegetation repeats and becomes dense near the right bound; joins need isolated layer inspection, not a declaration of seamlessness from composites. Near and foreground layers, ledges/ends/walls and bright-water-FX readability remain missing. H01v3 feet float and change pose on stops; that historical body is rejected and must be replaced with currentr3 diagnostic, still needs-fix.

Code audit found a timing limitation: historical body index is distance/28.125 modulo10, so body drawing frequency varies with the eased camera sweep. It is not evidence of a12-drawings/sec run contract. Reversal mirrors the asymmetric costume and uses a held running pose on stops, not authored left-facing/idle transitions. Preserve this movie as historical camera coverage evidence, not playable motion proof.

## Concrete next assembly

Create a new T00/diagnostic-v2 using H01 diagnostic-v5-r3. Keep far single/nonrepeating and full camera0..2560. Test a bounded nonrepeating middle option at1952x976, bottom620 (y=-356),factor0.25:width exceeds viewport+640px travel by32px. This changes display scale/composition and must be visually compared before selection; preserve original1536x768 repeat setup. Terrain remains provisional until W01 floor/end/wall/ledge assets. Add explicit12/sec body exposure timing for a constant-speed264px/s pass, separate from the eased camera bounds sweep so camera coverage is not misrepresented as stride validation. Label every output animation mockup/needs-fix. Add missing W01-near and W01-foreground as independently usable transparent assets after this bounded assembly comparison. No later regions or enemy rosters yet.

Acceptance remains open: isolated joins, continuous scrolling/reversal jitter, complete depth layers, modular traversal terrain, accepted H01, bright water FX, transitions and native physics/render tests.

## Bounded comparison — 2026-12-11 14:55 UTC

Separate diagnostic-v2 now uses H01r3 and provisionally selected nonrepeating middle1952x976. Comparison and full-size0/1152/2560 views inspected; preserves single sun/readability, no sampled gaps. Constant12/sec264px/s and held-pose bounds/reversal movies encoded/verified, not playback reviewed. See diagnostic-v2/REVIEW.md. Historical files preserved.

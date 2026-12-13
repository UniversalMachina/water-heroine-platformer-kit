# H01 diagnostic-v5-r5 — needs-fix

Assembled on December 12, 2026 from selected002c4/003c1/004c3/005c2/006c2 and originals000/001/007. Raw sources and all previous revisions are preserved. Same whole-canvas1/3 scale and provisional pelvis translations; no fitting, alpha cleanup, rig or interpolation. This is an external animation mockup, not gameplay.

All eight guide comparisons and white/plum/turquoise alpha sheets were inspected. Broad palette, costume and limb identities remain coherent. Drawing005 has improved upper-body length versus r4, though it remains more front-facing than001. Drawing002 rear foot is closer to the guide than r4. Wrist arcs, variable hair/sash contours and residual edge pixels still require work. No broad white matte was seen on the inspected sheets; numerical low-alpha counts alone do not establish visual acceptance.

Exact decoded game frames19/20,24/25,29/30 and39/40 were inspected at common unscaled game-size crops. The004→005→006 and007→000 boundaries contain the intended whole-body drawings with no blank reset. Opaque bottom offsets for support drawings000/001/002/004/005/006 are0/0/0/+4/−3/−1 export pixels. Flight drawings003/007 finish35 pixels above the floor intentionally. Source hashes,512RGBA exports and both silent60fps,320-frame encodes were checked.

Video Understanding became available in this invocation. Its returned1280x720 frames were inspected for every exposure over two cycles,0.000–1.250seconds at12 samples/sec, using all four returned pages. This is denser sequence evidence than prior sparse browser samples; it is still sampled frames, not normal-speed continuous playback perception. The close-up movie was encoded/verified but not newly playback-reviewed. See video-sample-review.json. Full temporal and native acceptance remain open.

The compact foot grid and stance-comparison.png were inspected. New static compositions use the same T00v4 placement and264px/sec contract; they are not a new decoded scene movie. Manual visible heel/toe proxies have approximately±3 export-pixel uncertainty and may move with shape/roll. They are not identical material points or force measurements. At exposure starts, world deltas are:

-000→001: heel/toe+3.5/+3.5 game pixels.
-001→002: heel−12.5 (rises13), toe−18.5 (same height).
-004→005: heel−2.5/toe−7.5 (both rise3.5).
-005→006: heel−11 (rises11), toe−15 (drops1.5).

A single264px/sec travel speed is still unvalidated. The new002 reach reduces retreat;005 proportion repair does not resolve far-side stance. Within each five-render-frame hold, constant root travel still contributes17.6game pixels from first to last frame. Do not claim that60fps encoding or another tiny foot correction solves this cadence/contact problem. Before spending more generations on small contour changes, compare the guide and both stance halves at explicit trial speeds without per-drawing root fitting.

No generation, paid API use, publication or Git push in this invocation. This batch is local after verified GitHub commitadc65d8.

Next: Compare the current r5 stance trajectories with the actual R03 guide before further source edits. Build one compact moving-ground diagnostic at constant 264/360/396 game px/sec, each at 12 drawings/sec with unchanged registration, alongside guide stance measurements. These are explicit trial speeds, not accepted settings. Inspect both support halves and the 007→000 seam; choose one coherent cadence/travel policy or record why pose correction is required. Do not fit roots per drawing, pin feet, interpolate, or regenerate the full 20-second scene. Keep contact offsets, wrist arcs, raw alpha and native checks open.

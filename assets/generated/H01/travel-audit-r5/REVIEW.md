# H01 r5 travel audit — needs-fix

Completed December 12, 2026. No new artwork generated. All source drawings, guides, r5 exports and earlier diagnostics preserved. Trial movie shows R03 on the left and H01r5 on the right at264/360/396gamepx/sec in three rows. Every row uses the same eight whole-body drawings at12/sec, rendered60fps with five holds; source registration and scale are unchanged. The guide receives the same global(-12,+3) export translation as the heroine target hips. These are animation mockups, not gameplay or accepted speed settings.

Inspected the full six-pose support-foot guide/result board, nine video-tool samples covering all exposures and the007→000 wrap, plus local decoded frames5/10/25/30/39/40. The320-frame silent1280x720 encode and timeline were verified. Source hashes and exact composition parameters are saved. Video samples do not establish continuous normal-speed playback acceptance. One returned video sample was compared to the exact local decode; RGB differences were at most2, with unchanged dimensions, so geometric conclusions use local exports/decodes.

## Trial speed finding

Increasing speed cannot resolve the uneven stance progression by itself. Approximate heroine toe movement between exposure starts, in game pixels:

| Trial speed |000→001|001→002|004→005|005→006|Travel within a five-frame hold|
|---|---:|---:|---:|---:|---:|
|264|+3.5|−18.5|−7.5|−15|17.6|
|360|+11.5|−10.5|+0.5|−7|24|
|396|+14.5|−7.5|+3.5|−4|26.4|

The faster trials improve some late-stance values while worsening early near-stance advance and increasing within-hold motion. Do not adopt360/396 as a fix. Keep264 only as the existing diagnostic baseline until pose progression is more coherent. Fixed12/sec exposures are retained; no per-drawing root fitting, foot pinning or interpolation was introduced. Some stepping is inherent in held drawings; zero movement of every contour is not an acceptance requirement.

R03's historical support proxies produce264px/s deltas+3/−2/−6/−5. Those proxies are not the triangle toe or the heroine toe, so absolute positions cannot be compared as equivalent anatomy. The guide itself does not prove perfectly constant contact speed. The original264 estimate used near-side motion; both halves now have explicit measurements. Numeric results are diagnostic estimates, not a physical foot-slip ground truth.

## Pose finding and repair choice

The guide/result board shows that repeated attempts to extend002 alone overlook forward placement in000/001. At matched hip targets, support-foot lower-right silhouette extents are:

|Drawing|Guide|Heroine|Difference|
|---|---:|---:|---:|
|000|301|325|+24|
|001|269|288|+19|
|002|217|208|−9|
|004|323|338|+15|
|005|273|279|+6|
|006|207|205|−2|

These compare shapes, not identical material points: the painted sandal is longer than the triangular guide foot. The initial broad measurement region accidentally included the raised guide foot for002/006; it was rejected and the support-only region was checked against the board. Both the rejected and corrected measurements are retained in lower-foot-extents.json.

Choose a modest passing-foot correction in001 next, preserving sandal size and height. A12export-pixel leftward move would change the264px/s toe deltas000→001 from+3.5 to−2.5 and001→002 from−18.5 to−12.5; this is a prediction, not a generated result or acceptance. Keep both adjacent poses in the audit. A36source-pixel request is smaller than the full silhouette difference and avoids treating the triangular guide as an exact shoe template.

Contact004+4/005−3/006−1, wrist arcs, hair/sash consistency, raw alpha residue, real-time playback, transitions and native integration remain open. No full20-second parallax regeneration or later-state expansion was performed. This batch is local after GitHub backupadc65d8; no scheduled push.

Next: Create H01 drawing001 correction1 from original frame_001.png and actual R03 white-guide001. Inspect the new guide-foot-comparison first. At fixed source pelvis(660,880), whole-body scale and sole height, redraw the near support ankle/sandal about36 source pixels LEFT (12 export pixels), with a natural knee connection; preserve foot size, upper body, arms, far leg, costume and alpha. Target lower foot right edge near276 rather than288 at unchanged1/3 scale/translation(42,40), floor440. This tests the excessive forward passing-foot placement without moving the whole drawing or repeatedly extending002. Audit guide/alpha/game-scale and predicted000→001→002 stance before selecting; retain the original if anatomy or contact regresses. Keep264px/s provisional and all later states gated.

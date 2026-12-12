# T00 v4 — five-plane scene with H01r4, needs-fix

Preserves v3 and all independent source assets. Far/middle/near/terrain/body/foreground z0/10/20/30/40/50; factors0.06/0.25/0.5/1/camera-follow/1.1. Fixed vertical camera, bounds0..2560. Far/middle/near/foreground do not repeat. Terrain is still a provisional repeating strip, not modular traversal terrain. H01r4 uses current selected corrections at unchanged registration.

Verified all five source layer hashes and eight body-frame hashes. Both silent1280x72060fps movies verified:8sec/480frame constant264px/s run at12drawings/sec,20sec/1200frame eased bounds sweep using heldpose0 and mirrored return. Exact timeline verifies five body exposures per drawing. Bounds sweep is camera-only evidence, not locomotion or transition proof. Integer-rounded layer positions retain possible stepping.

Visually inspected all8full-size static snapshots at0/640/1151/1152/1153/1280/1920/2560. No gross viewport holes or repeated sun; layer order and heroine/floor readability preserved. Foreground remains below649, behind no critical floor area. Terrain join snapshots show no broad gap, but are not seamless-modular-terrain acceptance. Actual hidden-IAB muted run1x/0.25x and bounds-start/return playback sampled; see playback-sample-review.json. Sparse screenshots do not prove full continuous jitter/reversal/entry-exit quality. Native engine, brightwaterFX and transitions remain open.

## Ground-relative stance evidence

stance-audit contains exact decoded constant-pass frames0/5/10/20/25/30, annotated world-grid views, foot-landmark-grid and measurements. Both boards visually inspected. tools/audit_t00_v4_stance.py records reproduction/verification. Manual heel/toe proxies estimated from magnified registered drawings,±3exportpx (±1.5gamepx) each. Proxies are visible sandal locations, not guaranteed identical material/contact points; heel lift and contour change matter. Lowest3opaque rows are silhouette projections, not collision geometry.

| Transition | Heel world-x change | Toe world-x change | Heel vertical change |
|---|---:|---:|---:|
|000→001|+3.5|+3.5|0|
|001→002|−16.5|−22.5|−13.5|
|004→005|−2.5|−8.0|−3.5|
|005→006|−11.0|−14.5|−11.0|

Units are game pixels; negative y is upward. Heel lifts on push-off as expected, so heel motion alone cannot establish sliding. However toe proxies also retreat materially at001→002 and005→006. This supports prioritizing excess rear reach, especially002, rather than declaring264px/s validated or fitting one arbitrary speed. Foot shape changes/rolling mean these are diagnostic discrepancies, not exact physical-slip measurements.

Current lowest-row world intervals overlap across stance-start samples: near000[436,464],001[439.5,467.5],002[432.5,445]; far004[526,557.5],005[524,550.5],006[521.5,536]. Thus bounding-box overlap alone would hide the landmark discontinuities. No fitting/root adjustment performed. During each five-render-frame drawing hold the constant-moving root advances17.6gamepx between first and last displayed frame; this exposure-level stepping is also present and cannot be fixed simply by labeling the movie60fps. No interpolation was added.

H01contact offsets004+4/005−3/006−1exportpx remain.005torso/hair/wrist and raw-alpha defects remain. No asset or gate accepted; this is external composition, not gameplay. No new image generation or scheduledpush. Local afterd222141.

Next: Repair H01drawing002 rear-support reach in versionedcorrection4. Inspect002c3, actualR03guide002 and T00v4 stance board. Supply002c3 and guide002 as actual inputs; shift near supporting ankle/sandal about50sourcepx right via a natural knee bend, keep sole vertical position/root/head/scale and near-arm-forward/far-knee-up identity unchanged. Audit at existing1/3scale/translation(25,48): target toe around214–217exportpx versus current200, floor440. Compare001→002 world toe/heel proxies, preserve originals, select only with guide/contact improvement. No full-loop rebuild until this audit;006reach,005torso,alpha and integration remain open.

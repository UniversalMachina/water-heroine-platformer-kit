# T00 v3 — needs-fix

First scrolling assembly with ALL five independent scenery planes plus H01r3:far0,middle10,near20,terrain30,body40,foreground50. Factors0.06/0.25/0.5/1/body camera-follow/1.1, fixed camera y,bounds0..2560. Existing sources remain separate and hashed. Far/middle/near/foreground never repeat; provisional ground repeats. No native gameplay.

Full1280x720 snapshots0/640/1920/2560 visually inspected. Single sun, complete sampled coverage, heroine legible, near foliage behind gameplay and foreground below649. Source-covered right edges at max camera:far1446.4,middle1312,near1280,foreground1280. Transparent scenic gaps intentionally reveal the opaque far source. Snapshot1151/1152/1153/1280 files exist, not individually reviewed this revision.

Encoded8sec constant264px/s run with12drawings/sec (five input holds per drawing at60fps) and20sec eased bounds/reversal camera path with held pose. Verified video-only1280x72060fps,480/1200frames, all layer hashes and constant body timeline. Speed264 remains unvalidated. Integer-rounded layer placement can step; no subpixel-smoothness claim.

Actual hidden-IAB muted playback sampled:run1x at screenshotx1513.6 and0.25x atx1214.4; camera1x forwardx1635.6 and returnx1815.9. Both depth layers are visible and remain behind/below critical gameplay. Current palette/contrast remains coherent. Samples are not continuous observation of every frame. See playback-sample-review.json for read times/limitations. Browser closed. No full temporal, foot-slide, transition or engine acceptance.

Outstanding: near/foreground entry-exit and exact reversal samples, continuous jitter, accepted H01/contact/alpha/hair consistency, modular terrain/ends/ledges, actual bright water FX and native integration. Do not keep rerunning sparse playback while known source defects remain. Next repair H01 drawing002 support-foot penetration using current correction2 and actual R03guide; preserve existing revisions. Refresh complete scene once corrected run is assembled.

# H01 selected-sequence landmark audit — 2026-12-12

Status: needs-fix. No generation, source editing, alpha cleanup, registration change or temporal acceptance in this batch. Eight selected drawings were exported at the existing1/3scale and pelvis translations into this separate audit folder. Existingr1/r2/r3/T00 movies remain frozen. Selection is original000/001/004/007,002c3,003c1,005c1 and006c2.

## Inspection evidence

Visually inspected all eight512px guide/result pair boards, full white/plum/turquoise sheets, and annotated manual landmark sheet. Opposite-phase pair files are convenience exports; they were not separately opened (their constituent frames were inspected). Measurements and source hashes are in measurements.json. Reproduction: tools/audit_run_v5_landmarks.py, followed by tools/annotate_run_v5_landmarks.py. First exporter refuses an existing destination.

Green pelvis locations are still inferred beneath the skirt, not visible joints. Prior±15sourcepx/±5exportpx uncertainty is a sensitivity assumption, not calibrated statistical confidence. Manual eye centers are approximate±6exportpx; knee estimates±15px because some joints are hidden by skirt and bent-leg foreshortening. Manual points were visually checked and revised; they are not motion-capture or automatic detection. Do not use their uncertainty to declare defects solved.

## Registration versus source geometry

| Drawing | Support | Opaque sole/bottom | Floor offset | Sensitivity with±5px registration |
|---|---|---:|---:|---|
|000|near|440|0|−5…+5|
|001|near|440|0|−5…+5|
|002c3|near|440|0|−5…+5|
|003c1|flight|405|n/a|n/a|
|004 original|far|443|+3|−2…+8|
|005c1|far|437|−3|−8…+2|
|006c2|far|439|−1|−6…+4|
|007|flight|405|n/a|n/a|

Small004/005sole errors cannot be confidently assigned exclusively to lower-leg geometry when root estimation uncertainty is larger. There is no new anatomical evidence justifying a translation, so registration remains unchanged. No feet were pinned to floor. The3px penetration/hover remains visible and unresolved. All previously rejected004 variants remain unselected.

A clearer defect survives ANY whole-frame translation: original004 spans378opaque pixels top-to-sole versus358for000, the opposite contact phase. Estimated eye-to-sole distances261vs244px differ17px, while eye-to-top spans116vs113 are similar. Visual comparison supports a taller upper body/head placement relative to support, rather than merely a puff that should be shrunk. Bothcontact roots are327. Hair top66vs83 is a17px difference but should not be corrected independently by shaving the puff. Posture and foreshortening also affect spans; these are design diagnostics, not proof of exact anatomical dimensions.

005c1 has346px silhouette span versus361for001, the opposite down/passing phase. Eye-to-sole234vs246 differs12px; eye-to-top111vs114 is similar. It reads more compact with a more front-facing torso. Thus torso/head placement consistency is more important than repeated9sourcepx sandal edits. Whole-body resizing would hide the issue and is prohibited.

## Pose and edge observations

All eight selected drawings retain intended contact/passing/push-off/flight order and opposite-limb identities in static inspection. This is not exact guide correspondence:002/006 front hands sit substantially above guide wrists,003 back arm is lower,001/005 torso lean/orientation differs. Supporting knees and raised knees are readable, but skirt occlusion makes precision fitting unreliable. Hair/torso changes at004→005 and007→000 still need temporal review; stride264px/s remains provisional. Full-loop color stays navy/vermilion/gold/ivory with warm skin/plum shadows. No broad matte or conspicuous white fringe on these sheets; known source contour residue remains, no cleanup acceptance.

No new playback, transition, camera, FX or native engine check occurred. T00v3 remains the latest actual five-plane assembly. This is a static diagnostic, not a new accepted run or gameplay capture.

## Next source repair

Generate one versioned004-correction3 from ORIGINAL004 plus actualR03guide004 only, targeting upper-body proportion rather than a tiny foot edit. Keep pelvis/legs/sandals and whole-canvas scale fixed; redraw a more compact torso so head/puff and shoulders sit about12–15exportpx (36–45sourcepx) lower, preserving head/puff size, face, near-arm-forward/far-arm-back phase and palette. Do not copy000 limb pose or resize the full frame. Inspect against000/004 at unchanged registration; keep the existing3px sole penetration explicit. If proportion improves without phase/contact regression, select provisionally and build a newr4 for motion review;005 shorter torso and wrist trajectories remain open.

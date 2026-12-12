# Current production checkpoint

Updated 2026-12-12 19:26 UTC. This production snapshot includes all generated project artwork and audit evidence through H01 drawing002 correction4, drawing005 correction2, diagnostic-v5-r4 and T00 diagnostic-v4. Prior verified backups:950f0bc and d222141. Historical statements below about local/unpushed work describe their checkpoint time. All originals, attempts and historical STATUS snapshots are preserved under audit/checkpoints. See docs/ONLINE_BACKUP.md for backup scope and exclusions.

## Automatic continuation

App heartbeat resume-water-heroine-asset-production is ACTIVE every30 minutes in this chat. Scheduled reference generation and file checkpointing have executed successfully. Computer must stay awake/online and app running. A real usage-limit→reset recovery has not been observed/tested; do not infer one from a time gap. No competing CLI worker is running. Alternative CLI runner is simulation-tested, not started. See docs/AUTO_RESUME_LOCAL.md.

## Accepted foundations

Approved heroine and environment originals unchanged. P00 finite GAME_PLAN/86-record manifest accepted. Motion gateR01 uses accepted R03 rgsdevCC0 eight-pose guide, provenance/pose map and reviewed reference loop. HistoricalR01/R02 remain unselected. Cadence12 drawings/sec, no rig/interpolation; complete game scope remains gated behind the reviewed slice.

## H01 remains needs-fix

Raw v5 drawings000–007 exist, plus versioned002-correction1,003-correction1,005-correction1 and006-correction1, plus002/006-correction2. Sources are1254px square. Exact prompts and actual input paths/hashes are retained in H01 metadata. Original003 arm direction was wrong; corrected003 now reverses the arm phase in static review.002/006 corrections shorten rear support reach and lift the heel while preserving opposite limb identities. Selected corrections are recorded in diagnostic_source_overrides for the next diagnostic; existingr2 is frozen.002-correction2 improves rear reach partially (right edge206 versus prior toe estimate191) but retains6px floor penetration and low-alpha residue.

All corrections have visually reviewed guide/color/white-plum-turquoise/game-scale boards in audit-v5.002-correction2 still penetrates the floor by about6 exported pixels;006-correction2 now ends at439 versus floor440 and rear toe205 versus guide207 at unchanged registration; low-alpha residue persists.005 corrected near-arm-back/far-arm-forward identity matches guide statically; unchanged registration leaves~3px hover. Tiny source contour flecks and low-alpha residue still need review. No source/frame is accepted just because generated.

`diagnostic-v5-r1/` contains eight provisional512px exports, registration metadata, contact/alpha/guide sheets, silent60fps game/close movies (12 drawings/sec). Uses corrected003 but original002/006. Same1/3 scale across all sources; approximate pelvis landmarks translated to R03 bob. Live normal/quarter/close playback was visually sampled, exact7→0/2/5 inspected; evidence saved in playback-sample-review.json. Full continuous temporal acceptance, ground-relative travel, transitions and native integration remain open. Do not overwrite r1.

`diagnostic-v5-r2/` now assembles selected002/003/005/006 corrections at the same scale and provisional pelvis estimates. All8 guide pairs and3 alpha sheets visually inspected. Floor offsets000/001=0,002/006=+6,004=+3,005=-3 canvaspx; uneven sole-proxy travel leaves264px/s unvalidated. Game/close movies and moving-ground264px/s mockup saved; actual r2 normal/quarter/close/moving-ground playback has been sampled, with explicitly partial coverage in playback-sample-review.json; full temporal/foot-slip acceptance remains open. See r2/REVIEW.md and contact-diagnostic.json. Review page audit/review/h01-v5-r2.html. No r1 overwrites.

`diagnostic-v5-r3/` is the prior assembled run, using002/006-correction2 and003/005-correction1. All8 guide pairs and3 alpha sheets inspected;512RGBA/source hashes and silent60fps encoding verified. Pelvis estimates unchanged, no foot pinning. Contact offsets002+6,004+3,005-3,006-1canvaspx remain; hair/torso variance and raw edge residue open. R3 movies are encoded but not playback-reviewed. See r3/REVIEW.md and audit/review/h01-v5-r3.html.

## T00 remains needs-fix

Actual separate far/middle/terrain plus v3 heroine scrolling mockup exists: assets/generated/T00/layered-scroll-60fps.mp4 and bound/seam snapshots. Far is a single oversized bounded plate, never a repeated sun. Missing near/foreground, reviewed seamless modular terrain, finalrun/waterFX and native checks. All8 saved bounds/seam snapshots and11 exact decoded forward/stop/reversal/return samples visually reviewed; no gross gaps or repeated sun. Continuous playback/join acceptance remains open. Missing T00/REVIEW.md was created with honest evidence. Historicalv3 body uses distance-driven timing, not12/sec proof. No Godot found on PATH at initial capability check. This is external composition, not gameplay.

T00 diagnostic-v2 now contains currentH01r3, bounded-middle comparison and two silent60fps movies:8sec264px/s at12drawings/sec,20sec camera bounds/reversal with held pose. Comparison and full-size0/1152/2560 snapshots inspected; bounded middle provisionally selected. Encoding/timeline verified; actual muted normal/quarter run and camera-return playback sampled, exact reversal frames inspected. Continuous temporal/stride acceptance remains open. See diagnostic-v2/REVIEW.md and audit/review/t00-v2.html. Historical outputs preserved.

## W01-near provisional

Generated2048x768RGBA near-v1; raw/exact prompt/actual reference hashes preserved. Export2560x720 repacks3clusters at common0.6 scale,baseline620,z20,factor0.5,no repeat. White/plum/turquoise and close edge boards inspected; no broad halo/matte in actual alpha. Static scenes0/1280/2560 inspected, heroine readable. Needs-fix until full scroll/reversal/FX integration; flat bases must stay behind ground. See W01-near/REVIEW.md. Near is no longer missing as a source, but T00v2 movies do not yet include it.

## W01-foreground provisional

Raw2048x768RGBA and independent4096x720 export saved. Three clusters at common0.25scale, first visiblealpha649 below floor620,z50,factor1.1,no repeat. Alpha/close boards and full five-plane static scenes0/1280/2560 inspected; no broad matte/halo, readable heroine/floor. Needs-fix pending continuous integration. See W01-foreground/REVIEW.md. All five depth source planes now exist; T00v2 movies omit near/foreground.

## T00v3 complete depth assembly

All five independent scenery sources plus H01r3 now assembled in diagnostic-v3.8sec constant12/sec run and20sec camera bounds/reversal movies encoded, source hashes/timing verified; static0/640/1920/2560 and actual muted normal/quarter run plus forward/return playback sampled. No gross sampled gaps/repeated sun or foreground floor occlusion. Near/foreground remain provisional; continuous jitter/entry-exit, modular terrain, accepted H01, actual FX and native checks remain open. See diagnostic-v3/REVIEW.md and audit/review/t00-v3.html.

## Latest H01 contact repair

002-correction3 raw/prompt/actual ref hashes and same-registration guide/alpha/game boards saved. Static bottom440 fixes previous6canvaspx penetration; rear toe retreats206to200, leaving horizontal stance travel open. Small hair/hand/skirt shifts and lowalpha remain. Selected for next diagnostic; no r3/T00v3 overwrites or temporal acceptance. This batch is included in the supplemental GitHub backup after950f0bc.

## Latest004 attempt unselected

004-correction1 raw/prompt/ref hashes/guide-alpha/game boards preserved. Rejected: near arm reversed to000phase and sole at432 creates8pxhover (original443). Hair lowered but pose/contact worsened; original004 remains selected. More lowalpha residue. No prior outputs changed.

## Latest004 narrow correction unselected

004-correction2 preserves correct arm phase but overshoots sole lift:435vsfloor440,5pxhover at unchanged registration; original004 retains3pxpenetration. Raw/prompt/ref hashes/registered alpha/game boards saved and inspected. Source contour residue remains. Original004 still selected. Pause tiny contact retries for sequence landmark/registration evidence; pelvis uncertainty is about5exportpx.

## Latest selected-sequence landmark audit

All8guide pairs/3alpha sheets/manual landmark board inspected in audit-landmarks-v1. Source hashes and unchanged registration saved.004/005small sole errors are within assumed5px pelvis-registration sensitivity; no new anatomical evidence justifies moving exports. Translation-invariant spans show004taller than000 (~20px),005shorter than001 (~15px); eye-to-hair-top spans similar. Prior puff-only hypothesis incomplete: repair upper-body proportions before another tiny sole retry. Arms retain identity but wrist trajectories still differ from guide. No generation/temporal pass. Local afterd222141.

## Latest004 proportion correction selected provisionally

004-correction3 saved and inspected; correct arm/leg identity, shorter upper torso lowers hairtop66→84 and silhouette height378→361, closer to000top83/height358. Same scale/translation. Sole444 adds1px penetration versus prior443; total4px remains open. Minor face/hand/sash drift and raw alpha residue persist. Selected for r4 diagnostic, not accepted art. Raw/prompt/ref hashes/guide-alpha/proportion/game boards preserved.

## Latest assembled run: r4

Selected002c3/003c1/004c3/005c1/006c2 plus originals000/001/007 now in diagnostic-v5-r4. All guide/alpha sheets and exact decoded phase boundaries reviewed; hashes/512RGBA/silent60fps320frame encoding verified. Actual muted normal/quarter/close playback sampled, not continuous acceptance.004height improved;005torso/wrist/hair continuity,4pxpenetration/3pxhover/1pxhover and rawalpha remain. In-place movies do not validate264px/s stance. Local afterd222141.

## Latest layered scene: T00v4

Fiveplanes refreshed with H01r4, all8staticbounds/seams and stanceboards inspected; hashes/silent60fps/12sec timeline verified. Actual mutednormal/quarter/return playback sampled. No gross sampled gaps or repeatedsun. Heel/toe audit finds001→002toe−22.5gamepx and005→006−14.5px at264px/s; heelrise/contourchanges distinguish roll but speed remains unvalidated. Holds move17.6gamepx between first/last60fpsframes. No fitting/interpolation/acceptance. Local afterd222141.

## Latest002 reach correction selected provisionally

002-correction4 saved/audited at fixedregistration. Rear toe edge200→208 towardguide217;bottom440 retained. Headtop70/phase/palette remain coherent; estimatedtoe retreat at264px/s improves22.5→18.5gamepx but notaccepted. Exactrefs/prompt/raw/guide-alpha/game/foot/torso-close boards preserved. Suspectedwhite elbowgap was transparent on actualalphacomposites; raw contourresidue persists. R4/T00v4 unchanged; local afterd222141.

## Latest005 proportions selected provisionally

005-correction2 saved/audited:top92→82 (00180),silhouette346→356 (001361),sole437unchanged. Correctneararmback/farforward and palette retained; morefront-facingtorso,3pxhover/rawresidue remain. Same registration. Exactprompt/actualrefs/raw/guide-alpha/proportion/game boards preserved. Selectedforr5,notaccepted. Localafterd222141.

## Exact next action

Assemble separate H01diagnostic-v5-r5 using002c4/003c1/004c3/005c2/006c2 and original000/001/007 at existing1/3scale/pelvis translations. Inspect all guide/alpha sheets and exact004→005→006 plus007→000 boundaries; encode silent12drawings/sec game/close loops and review available playback. Include a compact revised heel/toe stance comparison using current002/005 without regenerating the full20secscene. Keep contact004+4/005−3/006−1,remainingrearreach/wristarcs/rawalpha and continuous/native checks open; choose the next repair from assembled evidence, no laterstates/regions.

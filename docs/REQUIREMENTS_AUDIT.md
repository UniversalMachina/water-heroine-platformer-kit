# Production requirements audit — 2026-12-10

Baseline: upstream 379f8df (v1.0.1). Audit completed before further generation. This file records the initial audit; later evidence must be linked with its actual inspection status. `needs-fix` is not acceptance.

## Preservation and provenance

Approved heroine, far/middle/ground and still previews remain unchanged. H01 v1 and v2 raw atlases are preserved in assets/generated/H01/source, including v2 recovered from the built-in generator's saved output after interruption. Exact prompts survive. Pre-update STATUS and plan survive in audit/checkpoints/v1.0.0. Instructions merged by fast-forward after backing up local status; no push or publication.

## Gate 0 — scope and capabilities

| Requirement | Evidence at audit | Status / required repair |
|---|---|---|
| Read current gates/brief/contracts and inspect heroine, face, scene | Required files read; all three reference images inspected in prior turn | Satisfied; updated gates read now |
| Reference-guided image editing, export, visual inspection | Built-in image_gen used with approved heroine then v1 atlas; Pillow available in .venv | Available; motion inspection and native capture still unproven |
| GAME_PLAN.md and finite beginning/middle/end | PRODUCTION_PLAN.md has regions, restoration, abilities, enemies/bosses | Missing required GAME_PLAN and explicit checkpoints/transitions |
| ASSET_MANIFEST.json with every specified field and status | None | Missing; create before further generation |
| Queue covers finite scope/dependencies | Starter queue plus prose expansion | Needs explicit asset/state/layer rows and placeholder slice gate |

## Gate 1 — reference first

| Requirement | Evidence at audit | Status / required repair |
|---|---|---|
| Actual complete side-view sequence, inspected | None; poses specified in text only | FAILED for both existing atlases; obtain licensed source |
| Source URL/author/license/attribution saved | No motion provenance | Missing; save before deriving frames |
| Source fps/exposures, source frame/time to target exposure | None | Missing; document unknown capture timing honestly |
| Near/far identity, phase, hip/root, support foot, travel | None | Missing pose-map.json |
| Reference loop reviewed before replacement | None | Missing silent loop and visual review |
| Stride distance/speed estimated from support-foot displacement | None | Missing; tune on moving ground |
| Action references for later states/enemies | None | Planned dependency, not passed |

## Gate 2 — heroine transfer

| Requirement | Evidence at audit | Status / required repair |
|---|---|---|
| Actual motion frames supplied alongside heroine | Neither v1 nor v2 did this | FAILED; rerun using inspected guide |
| Whole-body painted drawings, no rig/interpolation | Eight bodies per source atlas; no rig/interpolation used | Satisfied as method only |
| Preserve approved face, bare cheeks, dress, hem, puff | Broad match in both atlases | Provisional visual match; not full-loop acceptance |
| Compare each pose/limb/head/root to guide | No guide | Missing; all old poses needs-fix |
| Stable scale/bob/overlap, no per-frame stretch | No exports | Unproven; v1 duplicates half-cycle, v2 changes torso/arm silhouette |
| Stable paint/lighting/palette | Atlas-only inspection | Provisional; needs temporal and actual-size review |
| RGBA and clean alpha | v1 RGBA with 0–255 alpha confirmed | Alpha alone insufficient; v2 and both edge reviews pending |
| White/plum/turquoise edge boards, close and actual size | None | Missing; preserve ivory, reject specks/rectangles/reset flashes |

## Gate 3 — actual-size motion and integration

| Requirement | Evidence at audit | Status / required repair |
|---|---|---|
| 512px fixed frames, root/pivot, metadata/events | None | Missing; one uniform scale, documented registration only |
| Contact sheet and guide/result comparison | Raw atlas only | Missing labeled exports/comparison |
| Silent 60fps loop, ~180px heroine on 720px stage, close-up | None | Missing; label external composition as mockup |
| Normal-speed, framewise, wrap/contact/slide/hair/cadence review | Atlas inspected only | Missing temporal review; do not infer from file count |
| Accelerate/stop/restart/reverse/transitions | No controller or state assets | Open integration gate; placeholder harness first |
| Left/right asymmetric outfit policy | None | Document runtime mirror compromise; no false left-facing approval |
| Separate root/drawing motion; stride policy; blocked movement | Visual preview only | Missing implementation/tests |
| 30/60/120 render vs 60Hz physics; interpolation/camera/respawn | No native engine installed on PATH | Open; do not claim unavailable native checks |
| Moving platforms | Not in finite plan | Not applicable unless scope changes |

## Gate 4 — independently usable scenery

| Requirement | Evidence at audit | Status / required repair |
|---|---|---|
| Regional palette/composition studies | Approved sunset still only | Sunset reference available; later regions planned |
| Separate far/middle/near/foreground/terrain | Existing far/middle/ground only | Near and foreground missing; no flattened replacement allowed |
| Common framing/light/alpha/placement | layout.json and composition.json | Partial; needs complete layer contract |
| Unique sun/landmark never tiled or mirrored | preview.gd mirrors all layers | FAILED; bounded oversized far plate used once |
| Coverage for full bounds, shared horizon | No camera bounds defined | Missing actual scroll/coverage test |
| Size/scale/position/z/factor/axis/repeat/bounds | Partial sizes/factors only | Missing complete assembly metadata |
| Foreground does not hide tells/landings | No foreground | Open |
| Modular ends/walls/ledges/transitions and contact/collision lines | One continuous floor strip | Missing; current padding is not collision geometry |
| Separate water loops | None | Planned FX dependencies |

## Gate 5 — assembled proof and slice

| Requirement | Evidence at audit | Status / required repair |
|---|---|---|
| Independent body and real layer assembly | Approved still uses actual alpha layers | Static evidence only; does not pass scroll gate |
| Sustained travel, starts/stops, both directions/reversal, full bounds | None | Missing deterministic camera path, movie and snapshots |
| Vertical camera travel | Not yet decided | Fix vertical camera for first room; test if later enabled |
| Seam/edge/landmark/order/contact/jitter inspection | Prototype mirror-repeat only | Needs-fix |
| Heroine readability across palettes and bright water FX | Sunset still only | Sunset run/FX test first; other palettes deferred |
| First reference run in layered sunset | None | Primary blocking milestone |
| Playable run/jump/sword/dash/leap/enemy/checkpoint/destination | None | Planned placeholder slice before region expansion |
| Attack/FX anchors/tells/damage/respawn/traversal tests | None | Open native integration gate |

## Gate 6 — checkpoint and continue

| Requirement | Evidence at audit | Status / required repair |
|---|---|---|
| Raw files/exact prompts/references retained | v1/v2 source and prompt files | Preserved now; v2 was not copied before interruption |
| Exports/metadata/REVIEW per asset | v1 short rejection only | Missing exports and metadata; both attempts needs-fix |
| STATUS/queue/manifest synchronized after each asset | STATUS updated after v1 only, queue unchanged, no manifest | Needs-fix; save structured progress after each subsequent artifact |
| Concrete next action/no routine approvals | Continuing authorized queue | Repair R01 and H01 plus actual parallax proof before expansion |
| No audio/visible game/separate API billing/publishing | None performed | Satisfied |
| Honest inspection/provenance claims | v1 rejected, no motion accepted | Retain; generated files are not finished assets |

Exact next action: complete finite manifest, download and inspect a licensed run sequence, map and review its complete loop, then use those exact guides for H01 replacement. Build actual bounded parallax test from independent layers and record remaining native checks separately.

## Evidence addendum — 2026-12-11 11:55 UTC

Initial rows above are historical. Current T00 evidence now includes all8 saved bounds/seam snapshots and11 decoded forward/stop/reversal/return samples, visually inspected; see assets/generated/T00/REVIEW.md and audit-2026-12-11/movie-samples.json. Single sun and complete sampled viewport coverage supported. Continuous temporal/seam acceptance, near/foreground, modular terrain, brightFX and native checks remain open. Historical v3 body uses distance-driven pose frequency and cannot prove12drawings/sec. H01 latest diagnostic-v5-r3 has all8 guide pairs/3 alpha sheets reviewed and verified source/encoding metadata; run acceptance remains needs-fix.

## Evidence addendum — 2026-12-11 16:55 UTC

W01-near and W01-foreground now have independent RGBA sources, exact prompts/references, uniform exports, alpha/close/game-scale static audits. T00v3 assembles all five scenery planes plus current H01r3, preserving historical revisions. Source hashes,12drawings/sec constant-pass timing and silent encoding verified; actual muted1x/0.25x and forward/return samples inspected. Initial missing-plane rows are superseded by this provisional evidence. Continuous jitter/entry-exit, accepted run, modular terrain,actual brightFX and native gameplay remain open.

## Evidence addendum — 2026-12-12 01:39UTC

H01/audit-landmarks-v1 contains current selected8drawings, all-guide static comparisons, source hashes, alpha sheets and explicit manual landmark uncertainty. All8pairs/3alpha sheets/manual board inspected. Upper-body proportion drift and guide wrist deviations remain; small contact offsets cannot be attributed solely to source geometry. No root adjustment, source generation or temporal/native acceptance in this batch.

## Evidence addendum — 2026-12-12 06:03UTC

T00diagnostic-v4 combines allfiveindependentplanes with H01r4. All8bounds/seams,worldstance and footgrid boards inspected;sourcehashes/silent60fps/12/sec timeline verified. Actual mutednormal/quarter/return sampled. Stance heel/toe proxies and within-exposure motion quantified; no continuous/stride/native pass. See T00diagnostic-v4/REVIEW.md.

## Evidence addendum — 2026-12-12 19:31 UTC

H01 diagnostic-v5-r5 combines latest selected corrections. All eight guide pairs, three alpha sheets, exact boundary/stance boards reviewed. Video Understanding is now available and returned all16 exposure-start frames across two cycles for inspection. This supersedes earlier tool-unavailable notes, but does not constitute continuous normal-speed playback or native acceptance. Contact and world-travel defects remain; see r5/REVIEW.md.

## Evidence addendum — 2026-12-12 21:29 UTC

H01 travel-audit-r5 tests actual R03 and unchanged heroine exports at three constant ground speeds with12/sec drawing exposures. Both support halves and the wrap inspected through video samples/local decodes; no single speed resolves uneven stance. Guide support proxies and shoe silhouette extents are explicitly different measurements. No full continuous/native acceptance. Exact next repair and limitations are in its REVIEW.md.

## Evidence addendum — 2026-12-12 23:03 UTC

H01r6 includes selected001c2 at unchanged scale/registration. All guide/alpha/phase-boundary/stance boards and nine video exposures including wrap inspected; no blank reset. Contact and arm path questions remain; absolute stick-guide wrist positions will not be forced onto different stylized torso proportions without a shoulder-relative audit. No continuous/native pass.

## Evidence addendum — 2026-12-13 14:14 UTC

All8 actual R03/r6 shoulder-relative arm paths inspected with annotated full-size pairs. Unreliable occluded points are null; manual coordinates/angles are approximate.006 far hand rises prematurely relative to guide, while003/007 flight paths are broadly coherent. One targeted correction specified; no new movie/continuous/native acceptance.

## Evidence addendum — 2026-12-13 16:53 UTC

Saved002c5 reviewed against actual R03 guide, previous source and adjacent drawings at unchanged registration; full export and native arm crop inspected on white/plum/turquoise. Lower near-forearm phase provisionally selected. One-pixel sole shift and raw low-alpha increase remain recorded. No new generation, combined sequence, continuous playback or native pass. See H01/REVIEW.md and audit-v5/002-correction5-arm-landmarks.json.

## Evidence addendum — 2026-12-13 17:23 UTC

H01r7 now combines both forearm corrections. All eight guide pairs, three alpha sheets, exact arm-phase/wrap decodes, foot/stance boards and nine video exposure-start samples inspected. Source hashes and silent60fps12drawings/sec encodes verified. No continuous playback/native pass; T00 still awaits refresh with these sources. See H01diagnostic-v5-r7/REVIEW.md.

## Evidence addendum — 2026-12-13 T00v5

Actual five-plane assembly refreshed with H01r7. All8 static bound/seam views, decoded body/camera samples and sparse full-frame forward/return video frames inspected. Source hashes, foreground alpha belowfloor649>620, bounded layer coverage, silent encodes and12/sec constant body exposures verified. No continuous/native/FX/modular-terrain pass; camera-only held/mirrored body explicitly labeled. See T00diagnostic-v5/REVIEW.md.

## Evidence addendum — 2026-12-13 19:53 UTC

Existing ground inspected in isolation on three backgrounds, same-orientation repeated joins and H01r7 game-scale contact. Source can be reused provisionally; no broad sampled seam/matte. Explicit contact/padding and cap/wall/ledge/transition contracts saved with untested draft layout. No modular art/native/continuous acceptance; G00 geometry still missing. See W01-floor/REVIEW.md and docs/W01_TERRAIN_CONTRACT.md.

## Evidence addendum — 2026-12-16 17:39 UTC

G00 separate placeholder scene/layout created for floor/step/checkpoint/gap/channel/destination, using explicit geometry independent of sprite padding. Static overview inspected; no physics simulation. Godot binary not found, so headless/dummy-audio check could not run. Traversal remains untested; see G00/REVIEW.md.

## Evidence addendum — 2026-12-16 18:48 UTC

G00 deterministic fixed60Hz geometry model tests cover step jump, revised dash gap, checkpoint respawn and camera bounds (4 pass). Earlier test correctly failed256px gap; provisional layout shortened it to192px. This is not Godot or physics-engine validation. Godot remains unavailable. Water-leap reach open. See G00/REVIEW.md.

## Evidence addendum — 2026-12-16 19:53 UTC

G00 fixed60Hz geometry model now has five passing tests, including jump over step, dash over192px gap, leap over raised edge, respawn and bounded camera. Layout-v2 and terrain contract reconciled: upper channel x2560/y428. Godot absent, so no engine validation or playable acceptance.

from pathlib import Path
from PIL import Image,ImageDraw
import json
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'assets/generated/H01/audit-landmarks-v1'
# Manual visual estimates on fixed512px frames; not pose-detection output.
eyes=[(318,196),(345,194),(333,184),(306,164),(323,182),(343,203),(319,192),(326,164)]
knees=[[(290,370),(202,362)],[(277,376),(245,357)],[(322,338),(216,382)],[(322,350),(174,349)],[(299,373),(205,361)],[(278,371),(245,352)],[(333,325),(216,385)],[(312,350),(169,350)]]
notes=[
'Near supporting shin nearly vertical; far heel folds behind. Near arm back/far forward. Guide-to-costume proportions differ; no exact joint fit claimed.',
'Near support knee bends; far foot stays behind. Arms passing, near hand down. Head/torso lean more forward than guide.',
'Near rear support and far raised knee retained. Front near forearm stays much higher/more horizontal than guide; pose identity correct but wrist trajectory mismatch remains.',
'Both feet airborne; far leg forward and near arm forward. Back far elbow/hand sits lower than guide. Puff and face travel require loop review.',
'Far support/near folded rear leg and near arm forward retained. Upper body/head sits higher relative to sole than000, despite similar eye-to-hair-top span; not just an oversized puff.',
'Far support knee bent, near rear leg folded. Near arm back/far forward retained. More front-facing torso; upper-body span visibly shorter/lower than001.',
'Far rear support and near raised knee retained. Near arm back/far forward, but front far hand is much higher than guide. Stance travel remains unvalidated.',
'Both feet airborne; near leg forward, near arm back. Shoulder and hair arc differs from003. Original pose phase remains legible.'
]
m=json.loads((p/'measurements.json').read_text())
board=Image.new('RGBA',(2048,1088),'#25192e');d=ImageDraw.Draw(board)
for i,rec in enumerate(m['frames']):
 rec['manual_eye_center']=eyes[i];rec['manual_knee_centers_front_rear']=knees[i];rec['manual_eye_uncertainty_canvas_px']=6;rec['manual_knee_uncertainty_canvas_px']=15;rec['knee_note']='Approximate joint centers; skirt occludes thigh/pelvis and some knees. Do not use these estimates as registration corrections.';rec['visual_notes']=notes[i]
 rec['eye_to_opaque_top_px']=eyes[i][1]-rec['opaque_bbox'][1];rec['eye_to_lowest_sole_px']=rec['opaque_bottom']-eyes[i][1]
 x=i%4*512;y=i//4*544;board.alpha_composite(Image.open(p/f'frames/frame_{i:03}.png'),(x,y))
 for label,(px,py),color in [('eye',eyes[i],'#00ffff'),('front knee',knees[i][0],'#ffee00'),('rear knee',knees[i][1],'#ffee00'),('pelvis',rec['target_pelvis'],'#00dd88')]:
  d.ellipse((x+px-5,y+py-5,x+px+5,y+py+5),outline=color,width=2)
 d.line((x,y+440,x+511,y+440),fill='#ff4488');d.text((x+10,y+515),f'{i:03} cyan eye / yellow knees / green occluded pelvis',fill='white')
(p/'measurements.json').write_text(json.dumps(m,indent=2)+'\n');board.convert('RGB').save(p/'manual-landmarks.png')
print('Added manual visual estimates, uncertainty, pose observations and translation-invariant spans.')

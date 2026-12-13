"""Manual diagnostic annotations only. No source edits or runtime rigging."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,math
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/H01/arm-audit-r6'
# Each entry: shoulder, elbow, wrist. Null means occluded/unreliable, not zero.
G=[
 {'near':[[277,236],[207,278],[194,318]],'far':[[306,264],[316,301],[349,305]]},
 {'near':[[279,250],[263,286],[280,337]],'far':[None,None,None]},
 {'near':[[296,242],[296,305],[318,322]],'far':[[244,247],[222,255],[216,304]]},
 {'near':[[307,235],[350,275],[369,250]],'far':[[260,210],[208,201],[189,235]]},
 {'near':[[296,250],[316,300],[363,298]],'far':[[242,248],[221,259],[215,302]]},
 {'near':[None,None,[267,354]],'far':[[288,251],[271,306],[304,343]]},
 {'near':[[275,239],[220,283],[213,332]],'far':[[303,260],[300,306],[307,313]]},
 {'near':[[260,220],[191,213],[168,243]],'far':[[311,244],[344,262],[370,238]]}
]
H=[
 {'near':[[264,237],[204,250],[181,271]],'far':[[294,246],[313,280],[333,261]]},
 {'near':[[298,240],[280,271],[299,311]],'far':[[264,248],[250,266],None]},
 {'near':[[294,237],[285,271],[328,280]],'far':[[264,232],[223,246],[204,278]]},
 {'near':[[269,212],[296,245],[339,225]],'far':[[248,209],[204,214],[179,240]]},
 {'near':[[286,247],[310,273],[341,263]],'far':[[259,240],[219,247],[207,265]]},
 {'near':[[292,231],[243,249],[231,289]],'far':[[302,250],[315,286],[334,307]]},
 {'near':[[276,238],[215,261],[193,290]],'far':[[297,248],[314,272],[335,250]]},
 {'near':[[270,211],[199,208],[174,236]],'far':[[298,231],[326,252],[354,226]]}
]
notes=[
 'Guide near shoulder inferred through torso; heroine far shoulder partly occluded. Arm identities clear.',
 'Far guide arm not separable; heroine far wrist hidden. No invented complete trajectory.',
 'Near forearm bends forward more tightly and wrist remains higher relative to shoulder than guide.',
 'Both identities clear; shoulder attachments approximate. Near forward wrist height relative to shoulder close to guide.',
 'Forward near arm and back far arm identities clear; both painted wrists higher relative to shoulders.',
 'Guide near shoulder/elbow obscured; visible near wrist only. Heroine torso more front-facing. Do not force an angle from missing points.',
 'Guide far shoulder partly occluded. Far elbow/wrist direction is clear: guide wrist below elbow, heroine above elbow. Strongest visible direction mismatch.',
 'Near back/far forward identities clear. Attachment estimates approximate; compare with003 and wrap000.'
]
records=[]
for i in range(8):
 pair=Image.open(OUT/f'pairs/frame_{i:03}.png').convert('RGB');d=ImageDraw.Draw(pair);rec={'drawing':i,'notes':notes[i],'guide':G[i],'heroine':H[i],'metrics':{}}
 for source,arms,xoff in [('guide',G[i],0),('heroine',H[i],512)]:
  rec['metrics'][source]={}
  for side,pts in arms.items():
   color='#009da5' if side=='near' else '#e57223'
   for j,p in enumerate(pts):
    if p is None:continue
    x,y=p;d.ellipse((x+xoff-4,y-4,x+xoff+4,y+4),outline=color,width=2);d.text((x+xoff+5,y-10),side[0]+['S','E','W'][j],fill=color)
   for a,b in zip(pts,pts[1:]):
    if a and b:d.line((a[0]+xoff,a[1],b[0]+xoff,b[1]),fill=color,width=2)
   s,e,w=pts;m={}
   if s and w:m['wrist_minus_shoulder']=[w[0]-s[0],w[1]-s[1]]
   if e and w:m['wrist_minus_elbow']=[w[0]-e[0],w[1]-e[1]]
   if s and e and w:
    a=[s[k]-e[k] for k in [0,1]];b=[w[k]-e[k] for k in [0,1]];cos=sum(a[k]*b[k] for k in [0,1])/(math.hypot(*a)*math.hypot(*b));m['elbow_angle_degrees']=round(math.degrees(math.acos(max(-1,min(1,cos)))),1)
   rec['metrics'][source][side]=m
 pair.save(OUT/f'pairs/annotated_{i:03}.png');records.append(rec)
# Equal-axis plots: wrist relative to its own shoulder, near and far separately.
board=Image.new('RGB',(1200,600),'#25192e');d=ImageDraw.Draw(board)
for panel,side in enumerate(['near','far']):
 ox=panel*600+300;oy=160
 for x in range(-150,151,50):d.line((ox+x*1.5,oy-75,ox+x*1.5,oy+300),fill='#4d3e50');d.text((ox+x*1.5,oy+305),str(x),fill='white')
 for y in range(-50,201,50):d.line((ox-225,oy+y*1.5,ox+225,oy+y*1.5),fill='#4d3e50');d.text((ox-260,oy+y*1.5),str(y),fill='white')
 d.text((panel*600+20,20),f'{side}: shoulder-relative wrist; x right / y down',fill='white');d.text((panel*600+20,42),'cyan guide | orange heroine | labels drawing index',fill='white')
 for source,color in [('guide','#3ee3db'),('heroine','#ffab54')]:
  points=[]
  for rec in records:
   p=rec['metrics'][source][side].get('wrist_minus_shoulder');points.append(None if p is None else (ox+p[0]*1.5,oy+p[1]*1.5))
  for a,b in zip(points,points[1:]+points[:1]):
   if a and b:d.line((*a,*b),fill=color,width=2)
  for i,p in enumerate(points):
   if p:d.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill=color);d.text((p[0]+4,p[1]+(0 if source=='guide' else -12)),str(i),fill=color)
board.save(OUT/'shoulder-relative-paths.png')
meta={'method':'Manual visual estimates on full-size matched-hip guide/r6 pairs. S shoulder attachment, E elbow center, W wrist joint before hand; not hand centroid. Coordinates512exportpx. No capture/automatic fit/rig.','uncertainty_export_px':{'visible_wrist':6,'visible_elbow':8,'shoulder_attachment':12,'occluded_points':'null unless attachment is reasonably inferable; inferred shoulders still approximate'},'caution':'Uncertainty bounds are visual sensitivity assumptions, not statistical confidence. Elbow angles and path differences should not be treated as exact or all equally reliable. Missing points are not interpolated.','records':records}
(OUT/'manual-landmarks.json').write_text(json.dumps(meta,indent=2)+'\n')
for i in [2,3,6,7]:print(i,records[i]['metrics'])

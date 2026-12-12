"""Preserved diagnostic: selected H01 source geometry and registration sensitivity.
No source edits, foot pinning, fitting, generated art or temporal acceptance.
"""
from pathlib import Path
import json, hashlib
import numpy as np
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/generated/H01/audit-landmarks-v1'
if OUT.exists(): raise SystemExit('Preserve existing audit; choose a new version.')
OUT.mkdir();(OUT/'frames').mkdir();(OUT/'pairs').mkdir()
meta=json.loads((ROOT/'assets/generated/H01/metadata.json').read_text())
guide=json.loads((ROOT/'references/motion/R03/pose-map.json').read_text())
hips=[(690,850),(660,880),(700,825),(680,825),(650,850),(650,850),(700,825),(710,850)]
records=[];frames=[]
for i,hip in enumerate(hips):
 source=meta['diagnostic_source_overrides'].get(str(i),f'assets/generated/H01/source/v5/frame_{i:03}.png')
 im=Image.open(ROOT/source).convert('RGBA');assert im.size==(1254,1254)
 g=guide['frames'][i];target=(g['hip_root'][0]-12,g['hip_root'][1]+3)
 offset=(round(target[0]-hip[0]/3),round(target[1]-hip[1]/3))
 f=Image.new('RGBA',(512,512));f.alpha_composite(im.resize((418,418),Image.Resampling.LANCZOS),offset);f.save(OUT/f'frames/frame_{i:03}.png');frames.append(f)
 a=np.asarray(f)[:,:,3];yy,xx=np.where(a>=128)
 rec={'index':i,'source':source,'sha256':hashlib.sha256((ROOT/source).read_bytes()).hexdigest(),'phase':g['phase'],'support':g['supporting_foot'],'source_pelvis_estimate':hip,'target_pelvis':target,'translation':offset,'opaque_bbox':[int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())],'opaque_bottom':int(yy.max()),'floor_offset':int(yy.max())-440 if g['supporting_foot'] else None,'registration_y_uncertainty_canvas_px':5,'floor_offset_sensitivity': [int(yy.max())-445,int(yy.max())-435] if g['supporting_foot'] else None}
 records.append(rec)
 pair=Image.new('RGBA',(1024,560),'#25192e');d=ImageDraw.Draw(pair)
 gf=Image.new('RGBA',(512,512),'white');gf.alpha_composite(Image.open(ROOT/f'references/motion/R03/white-guides/frame_{i:03}.png').convert('RGBA'),(-12,3))
 pair.alpha_composite(gf,(0,40));pair.alpha_composite(f,(512,40))
 for dx in [0,512]:
  d.line((dx,480,dx+511,480),fill='#ff4488');tx,ty=target;d.ellipse((dx+tx-5,40+ty-5,dx+tx+5,40+ty+5),outline='#00d78b',width=2);d.line((dx+tx,40,dx+tx,552),fill='#44aa8860')
 d.text((12,12),f'{i:03} {g["phase"]} | R03 left, selected heroine right; green = estimated pelvis',fill='white')
 pair.convert('RGB').save(OUT/f'pairs/frame_{i:03}.png')
for bg,name in [('#ffffff','white'),('#25192e','plum'),('#00c9c3','turquoise')]:
 sheet=Image.new('RGBA',(2048,1088),bg);d=ImageDraw.Draw(sheet)
 for i,f in enumerate(frames):
  x=i%4*512;y=i//4*544;sheet.alpha_composite(f,(x,y));tx,ty=records[i]['target_pelvis'];d.ellipse((x+tx-5,y+ty-5,x+tx+5,y+ty+5),outline='#00b67b',width=2);d.line((x,y+440,x+511,y+440),fill='#ff4488');d.text((x+12,y+515),f'{i:03} bottom={records[i]["opaque_bottom"]}; head-top={records[i]["opaque_bbox"][1]}',fill='#ff4488')
 sheet.convert('RGB').save(OUT/f'sequence-{name}.png')
# Equal-phase pairs are comparable without changing original registration.
for i,j in [(0,4),(1,5),(2,6),(3,7)]:
 board=Image.new('RGBA',(1024,560),'#25192e');d=ImageDraw.Draw(board)
 for n,k in enumerate([i,j]):
  board.alpha_composite(frames[k],(n*512,40));d.line((n*512,480,n*512+511,480),fill='#ff4488');d.text((n*512+10,12),f'{k:03} opposite-limb phase comparison',fill='white')
 board.convert('RGB').save(OUT/f'opposite-{i:03}-{j:03}.png')
(OUT/'measurements.json').write_text(json.dumps({'status':'needs-fix','scale':1/3,'canvas':[512,512],'display_scale':0.5,'floor_y':440,'method':'alpha>=128 global bbox; body-size measures are silhouette diagnostics, not anatomical measurement. Source pelvis remains visually estimated/occluded; +/-15source px is a sensitivity assumption, not statistical confidence. No registration changed.','frames':records},indent=2)+'\n')
print(json.dumps(records,indent=2))

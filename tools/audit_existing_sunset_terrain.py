"""Deterministic inspection composites only; preserves source artwork."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/W01-floor/audit-existing-v1'
OUT.mkdir(parents=True,exist_ok=False)
p=ROOT/'assets/environment/ground.png';raw=Image.open(p).convert('RGBA');a=np.array(raw)[:,:,3];tex=raw.resize((1152,384),Image.Resampling.LANCZOS);fa=np.array(tex)[:,:,3]
q=np.where(a>=128,np.indices(a.shape)[0],99999).min(axis=0);t=np.where(fa>=128,np.indices(fa.shape)[0],99999).min(axis=0)
colors=['white','#25192e','#00c9c3']
# Native pixels around the right->left butt join, without mirroring or overlap.
b=Image.new('RGB',(768,234))
for i,c in enumerate(colors):
 im=Image.new('RGBA',(raw.width*2,raw.height),c);im.alpha_composite(raw,(0,0));im.alpha_composite(raw,(raw.width,0));b.paste(im.crop((raw.width-128,490,raw.width+128,724)).convert('RGB'),(i*256,0))
b.save(OUT/'native-join-three-backgrounds.png')
# Game-size two-copy strip, annotations independent of alpha.
b=Image.new('RGB',(2304,384),'#00c9c3');b.paste(tex,(0,0),tex);b.paste(tex,(1152,0),tex);d=ImageDraw.Draw(b);d.line((1152,0,1152,384),fill='#ff44aa');d.text((1160,240),'butt join; contact280.04',fill='white');b.save(OUT/'two-copy-game-strip.png')
b=Image.new('RGB',(768,432))
for i,c in enumerate(colors):
 im=Image.new('RGBA',(2304,384),c);im.alpha_composite(tex,(0,0));im.alpha_composite(tex,(1152,0));b.paste(im.crop((1024,240,1280,384)).resize((256,432),Image.Resampling.NEAREST).convert('RGB'),(i*256,0))
b.save(OUT/'game-join-vertical-3x.png')
# Whole source contacts, cropped only for diagnostic presentation, never an asset export.
b=Image.new('RGB',(2172,702))
for i,c in enumerate(colors):
 im=Image.new('RGBA',raw.size,c);im.alpha_composite(raw);b.paste(im.crop((0,490,2172,724)).convert('RGB'),(0,i*234))
b.save(OUT/'native-contact-three-backgrounds.png')
b=Image.new('RGB',(1024,720),'#25192e')
for j,idx in enumerate([0,2,4,6]):
 im=Image.new('RGBA',(1280,720),'#25192e');im.alpha_composite(tex,(-512,340));im.alpha_composite(tex,(640,340));im.alpha_composite(Image.open(ROOT/f'assets/generated/H01/diagnostic-v5-r7/frames/frame_{idx:03}.png').resize((256,256),Image.Resampling.LANCZOS),(512,400));d=ImageDraw.Draw(im);d.line((640,625,640,720),fill='#ff44aa');d.text((390,370),f'H01r7 {idx:03}; seam x640 / floor620',fill='white');b.paste(im.crop((384,360,896,720)).convert('RGB'),(j%2*512,j//2*360))
b.save(OUT/'hero-contact-game-scale.png')
stats={'source':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'size':list(raw.size),'mode':raw.mode,'alpha_min_max':[int(a.min()),int(a.max())],'alpha_zero':int((a==0).sum()),'alpha_1_8':int(((a>0)&(a<=8)).sum()),'source_opaque_top_quantiles':np.quantile(q,[0,.1,.5,.9,1]).tolist(),'source_contact_y':528,'source_left_right_opaque_top':[int(q[0]),int(q[-1])],'game_size':[1152,384],'uniform_scale':384/724,'game_contact_y':528*384/724,'game_top_quantiles':np.quantile(t,[0,.1,.5,.9,1]).tolist(),'game_left_right_opaque_top':[int(t[0]),int(t[-1])],'join_rgb_abs_difference_mean_below_contact':float(np.abs(np.array(tex,dtype=float)[281:,-1,:3]-np.array(tex,dtype=float)[281:,0,:3]).mean()),'limitations':'Alpha silhouette includes grass; not collision. RGB edge metric not a seamlessness pass. No source cleanup/art edit; boards only.'}
(OUT/'statistics.json').write_text(json.dumps(stats,indent=2)+'\n');print(json.dumps(stats,indent=2))

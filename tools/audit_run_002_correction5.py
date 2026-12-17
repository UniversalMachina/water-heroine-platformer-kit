"""Preserve raw pixels; export at unchanged scale/registration and build audit boards."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/H01/audit-v5';stem='002-correction5'
ims=[Image.open(ROOT/f'assets/generated/H01/source/v5/frame_002-correction{i}.png').convert('RGBA') for i in [4,5]]
frames=[];stats=[]
for label,im in zip(['c4','c5'],ims):
 assert im.size==(1254,1254);f=Image.new('RGBA',(512,512));f.alpha_composite(im.resize((418,418),Image.Resampling.LANCZOS),(25,48));frames.append(f)
 a=np.array(im)[:,:,3];fa=np.array(f)[:,:,3];ys,xs=np.where(fa>=128);yy,xx=np.indices(fa.shape);fy,fx=np.where((yy>=425)&(yy<=445)&(xx<240)&(fa>=128))
 stats.append({'variant':label,'opaque_top':int(ys.min()),'opaque_bottom':int(ys.max()),'floor_offset':int(ys.max())-440,'support_lower_right':int(fx.max()),'raw_alpha_zero':int((a==0).sum()),'raw_alpha_1_8':int(((a>0)&(a<=8)).sum()),'nonzero_border':int((a[0]>0).sum()+(a[-1]>0).sum()+(a[:,0]>0).sum()+(a[:,-1]>0).sum())})
frames[1].save(OUT/(stem+'-same-registration.png'));(OUT/(stem+'-alpha-stats.json')).write_text(json.dumps({'registration':{'scale':1/3,'translation':[25,48],'pelvis_estimate':[700,825]},'statistics':stats},indent=2)+'\n')
g=Image.new('RGBA',(512,512),'white');g.alpha_composite(Image.open(ROOT/'references/motion/R03/white-guides/frame_002.png').convert('RGBA'),(-12,3))
b=Image.new('RGBA',(1536,1088));d=ImageDraw.Draw(b)
for row,color in enumerate(['#25192e','#00c9c3']):
 for col,(label,f) in enumerate(zip(['R03 guide shifted(-12,+3)','002c4 previous','002c5 candidate'],[g,*frames])):
  x=col*512;y=row*544;b.paste(color,(x,y,x+512,y+544));b.alpha_composite(f,(x,y));d.line((x,y+440,x+512,y+440),fill='#ce4269');d.text((x+10,y+520),label,fill='white')
b.convert('RGB').save(OUT/(stem+'-guide-alpha.png'))
others=[Image.open(ROOT/f'assets/generated/H01/diagnostic-v5-r6/frames/frame_{i:03}.png').convert('RGBA') for i in [1,3]]
b=Image.new('RGBA',(1280,900));d=ImageDraw.Draw(b)
for row,color in enumerate(['white','#25192e','#00c9c3']):
 y=row*300;b.paste(color,(0,y,1280,y+300))
 for col,(label,f) in enumerate(zip(['001c2','002c4 previous','002c5 candidate','003c1'],[others[0],*frames,others[1]])):
  x=col*320;b.alpha_composite(f.resize((256,256),Image.Resampling.LANCZOS),(x+32,y+15));d.line((x,y+235,x+320,y+235),fill='#ce4269');d.text((x+10,y+275),label,fill='#25192e' if row!=1 else 'white')
b.convert('RGB').save(OUT/(stem+'-game-scale.png'))
# Source crop shows the edited near arm and opaque/transparent contour at native resolution.
b=Image.new('RGBA',(960,630));
for col,color in enumerate(['white','#25192e','#00c9c3']):
 bg=Image.new('RGBA',ims[1].size,color);bg.alpha_composite(ims[1]);b.alpha_composite(bg.crop((700,400,1020,1030)),(col*320,0))
b.convert('RGB').save(OUT/(stem+'-arm-edge-close.png'))
# Diagnostic joint comparison; landmarks are visually estimated, not a rig.
b=Image.new('RGBA',(1536,512),'#25192e');d=ImageDraw.Draw(b)
for col,f in enumerate([g,*frames]):b.alpha_composite(f,(col*512,0))
pts=[[[296,242],[296,305],[318,322]],[[294,237],[285,271],[328,280]],[[294,237],[285,274],[320,305]]]
for col,points in enumerate(pts):
 for j,(x,y) in enumerate(points):d.ellipse((col*512+x-4,y-4,col*512+x+4,y+4),outline='#ef7e26',width=2);d.text((col*512+x+5,y-10),['S','E','W'][j],fill='#ef7e26')
 for a,c in zip(points,points[1:]):d.line((col*512+a[0],a[1],col*512+c[0],c[1]),fill='#ef7e26',width=2)
b.convert('RGB').save(OUT/(stem+'-arm-comparison.png'))
print(json.dumps(stats))

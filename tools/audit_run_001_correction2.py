"""Uniform exports and evidence only; source alpha and artwork are preserved."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/H01/audit-v5';stem='001-correction2'
oldp=ROOT/'assets/generated/H01/source/v5/frame_001-correction1.png';newp=ROOT/'assets/generated/H01/source/v5/frame_001-correction2.png'
old=Image.open(oldp).convert('RGBA');new=Image.open(newp);assert new.mode=='RGBA' and new.size==old.size==(1254,1254)
def reg(im):
 f=Image.new('RGBA',(512,512));f.alpha_composite(im.resize((418,418),Image.Resampling.LANCZOS),(42,40));return f
oldf,newf=reg(old),reg(new);newf.save(OUT/(stem+'-same-registration.png'))
stats=[]
for label,raw,f in [('prior',old,oldf),('new',new,newf)]:
 a=np.array(raw)[:,:,3];fa=np.array(f)[:,:,3];ys,xs=np.where(fa>=128);yy,xx=np.indices(fa.shape);zone=(yy>=425)&(yy<=450)&(xx>=150)&(xx<=330)&(fa>=128);lowys,lowxs=np.where(zone)
 stats.append({'variant':label,'raw_alpha_zero':int((a==0).sum()),'raw_alpha_1_8':int(((a>0)&(a<=8)).sum()),'nonzero_border':int((a[0]>0).sum()+(a[-1]>0).sum()+(a[:,0]>0).sum()+(a[:,-1]>0).sum()),'opaque_top':int(ys.min()),'opaque_bottom':int(ys.max()),'floor_offset':int(ys.max())-440,'lower_foot_interval':[int(lowxs.min()),int(lowxs.max())]})
(OUT/(stem+'-alpha-stats.json')).write_text(json.dumps({'registration':{'scale':1/3,'translation':[42,40],'pelvis_estimate':[660,880],'floor_y':440},'source_sha256':hashlib.sha256(newp.read_bytes()).hexdigest(),'statistics':stats},indent=2)+'\n')
guide=Image.new('RGBA',(512,512),'white');guide.alpha_composite(Image.open(ROOT/'references/motion/R03/white-guides/frame_001.png').convert('RGBA'),(-12,3))
board=Image.new('RGBA',(1536,1088),'#25192e');d=ImageDraw.Draw(board)
for row,color in enumerate(['#25192e','#00c9c3']):
 for col,(label,f) in enumerate([('Actual R03 guide, shifted(-12,+3)',guide),('Prior001c1',oldf),('New001 correction2',newf)]):
  x=col*512;y=row*544;board.paste(color,(x,y,x+512,y+544));board.alpha_composite(f,(x,y));d.line((x,y+440,x+512,y+440),fill='#bc4569');d.text((x+10,y+515),label,fill='white')
board.convert('RGB').save(OUT/(stem+'-guide-alpha.png'))
near=[Image.open(ROOT/'assets/generated/H01/diagnostic-v5-r5/frames/frame_000.png').convert('RGBA'),oldf,newf,Image.open(ROOT/'assets/generated/H01/diagnostic-v5-r5/frames/frame_002.png').convert('RGBA')]
board=Image.new('RGBA',(1280,900));d=ImageDraw.Draw(board)
for row,color in enumerate(['#ffffff','#25192e','#00c9c3']):
 y=row*300;board.paste(color,(0,y,1280,y+300))
 for col,(label,f) in enumerate(zip(['000','001 prior','001 correction2','002 correction4'],near)):
  x=col*320;board.alpha_composite(f.resize((256,256),Image.Resampling.LANCZOS),(x+32,y+20));d.line((x,y+240,x+320,y+240),fill='#bd426d');d.text((x+10,y+275),label,fill='#25192e' if row!=1 else 'white')
board.convert('RGB').save(OUT/(stem+'-game-scale.png'))
board=Image.new('RGBA',(1080,700));d=ImageDraw.Draw(board)
for row,color in enumerate(['#ffffff','#25192e']):
 for col,(label,f) in enumerate([('Guide',guide),('Prior',oldf),('Correction2',newf)]):
  crop=Image.new('RGBA',(512,512),color);crop.alpha_composite(f);di=ImageDraw.Draw(crop)
  for xx in range(190,311,20):di.line((xx,365,xx,455),fill='#527f80');di.text((xx,365),str(xx),fill='#20a0a0')
  di.line((190,440,310,440),fill='#e53f70');x=col*360;y=row*350;board.paste(color,(x,y,x+360,y+350));board.alpha_composite(crop.crop((190,355,310,455)).resize((360,300),Image.Resampling.NEAREST),(x,y+30));d.text((x+10,y+8),label,fill='#20a0a0')
board.convert('RGB').save(OUT/(stem+'-foot-comparison.png'))
# Raw head/shoulder edge at native scale on three backgrounds.
board=Image.new('RGBA',(900,600));d=ImageDraw.Draw(board)
for col,color in enumerate(['#ffffff','#25192e','#00c9c3']):
 bg=Image.new('RGBA',new.size,color);bg.alpha_composite(new);board.alpha_composite(bg.crop((710,250,1010,850)),(col*300,0))
board.convert('RGB').save(OUT/(stem+'-edge-close.png'))
print(json.dumps(stats))

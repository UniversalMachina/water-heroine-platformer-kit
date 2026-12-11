"""Actual independent-layer composition; diagnostic mockup, never native gameplay."""
from pathlib import Path
import json,math,subprocess,hashlib
from PIL import Image,ImageDraw,ImageOps
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'assets/generated/T00';out.mkdir(parents=True,exist_ok=True)
W,H=1280,720;baseline=620;bounds=2560
files={'far':'assets/environment/far.png','middle':'assets/environment/middle.png','terrain':'assets/environment/ground.png'}
# Far drawn ONCE with overscan: 1600 > viewport + max parallax travel (153.6).
# This preserves a single sun throughout camera travel. No unique-landmark tiling.
settings={'far':{'size':[1600,900],'position':[0,-100],'z':0,'factor':.06,'repeat':'none'},'middle':{'size':[1536,768],'position':[0,-148],'z':10,'factor':.25,'repeat':'translation; seams under review'},'terrain':{'size':[1152,384],'position':[0,620-528*384/724],'z':30,'factor':1.,'repeat':'translation; seams under review'}}
layers={k:Image.open(ROOT/v).convert('RGBA').resize(tuple(settings[k]['size']),Image.Resampling.LANCZOS) for k,v in files.items()}
frames=[Image.open(p).convert('RGBA').resize((256,256),Image.Resampling.LANCZOS) for p in sorted((ROOT/'assets/generated/H01/frames-v3').glob('*.png'))]
meta={'asset_id':'T00','status':'needs-fix','type':'external animation mockup; not captured gameplay','viewport':[W,H],'camera_bounds':[0,bounds,0,0],'vertical_camera':'fixed; not used','heroine_height_approx_px':180,'heroine':'H01 v3 needs-fix; motion not accepted','layers':[],'missing':['independent near scenery','independent sparse foreground','artist-authored seamless modular terrain/ends/walls','accepted reference-driven run','native integration and bright water-FX readability']}
for k,v in files.items():
 s=settings[k];meta['layers'].append(dict(id=k,source=v,source_sha256=hashlib.sha256((ROOT/v).read_bytes()).hexdigest(),source_size=list(Image.open(ROOT/v).size),display_size=s['size'],position=s['position'],z=s['z'],parallax_factor=s['factor'],scroll_axis='x',repeat_mode=s['repeat'],valid_camera_bounds=[0,bounds],contact_line=baseline if k=='terrain' else None))
meta['coverage_check']={'far_left_at_max':-bounds*.06,'far_right_at_max':1600-bounds*.06,'far_opaque':layers['far'].getchannel('A').getextrema()==(255,255),'result':'full horizontal and vertical viewport coverage from a single far plate'}
(out/'metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
def scene(camera,idx=0,left=False,label=''):
 b=Image.new('RGBA',(W,H),'#30212f')
 for key in ['far','middle','terrain']:
  tex=layers[key];s=settings[key];x=s['position'][0]-camera*s['factor'];y=s['position'][1]
  if key=='far':b.alpha_composite(tex,(round(x),round(y)))
  else:
   width=tex.width;start=math.floor(-x/width)-1
   for tile in range(start,start+math.ceil(W/width)+3):b.alpha_composite(tex,(round(x+tile*width),round(y)))
 f=ImageOps.mirror(frames[idx]) if left else frames[idx];b.alpha_composite(f,(430-128,baseline-220))
 d=ImageDraw.Draw(b);d.rectangle((0,0,1280,44),fill='#171421');d.text((16,10),'LAYERED ANIMATION MOCKUP | H01 v3 NEEDS-FIX | '+label,fill='#f0c697')
 return b.convert('RGB')
# Endpoint and terrain-join snapshots show actual boundaries. No mirrored suns.
points=[0,575,1151,1152,1153,1920,2559,2560]
for x in points:scene(x,2,label=f'camera x={x}').save(out/f'scroll-{x:04}.png')
contact=Image.new('RGB',(2560,1440))
for i,x in enumerate([0,1151,1153,2560]):contact.paste(scene(x,2,label=f'camera x={x}'),((i%2)*1280,(i//2)*720))
contact.save(out/'bounds-contact-sheet.png')
# 20-second camera path: hold, acceleration/travel, hold, reversal/travel, hold.
# This is a path diagnostic, not a physics test. Phase advances by actual distance.
def cam(t):
 if t<1:return 0
 if t<9:return bounds*(.5-.5*math.cos(math.pi*(t-1)/8))
 if t<10:return bounds
 if t<18:return bounds*(.5+.5*math.cos(math.pi*(t-10)/8))
 return 0
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-an','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',str(out/'layered-scroll-60fps.mp4')],stdin=subprocess.PIPE)
last=0;distance=0;direction=False
for n in range(1200):
 t=n/60;x=cam(t);delta=x-last;distance+=abs(delta)
 if abs(delta)>.01:direction=delta<0
 idx=int(distance/28.125)%10 if abs(delta)>.01 else 2
 b=scene(x,idx,direction,label=f'x={x:.1f} | '+('moving left' if direction else 'moving right')+(' | STOP / held diagnostic pose' if abs(delta)<.01 else ''))
 p.stdin.write(b.tobytes());last=x
p.stdin.close();assert p.wait()==0
print('T00 actual independent-layer camera proof exported; near/foreground/modular-seam/art gates remain open.')

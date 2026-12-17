"""H01 v5 diagnostic assembly. Whole-canvas uniform scale; documented pelvis translation.
No silhouette fitting, alpha cleanup, limb edits, interpolation or acceptance.
"""
from pathlib import Path
import json, hashlib, subprocess
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/generated/H01'
DEST=OUT/'diagnostic-v5-r7'
if DEST.exists():
 raise SystemExit('Preserving existing diagnostic-r7; choose a new revision.')
DEST.mkdir()
(DEST/'frames').mkdir(exist_ok=True)
GUIDE=json.loads((ROOT/'references/motion/R03/pose-map.json').read_text())
# Visual estimates of center of pelvis behind skirt, not sash knot or bounding-box center.
# R7 retains landmark audit findings; visual reassessment: pelvis is occluded by skirt; existing centers remain plausible,
# not precisely verified. Retain estimates to isolate source correction effects.
# Uncertainty ~15 source pixels. They are intentionally provisional, not fitted to sole height.
hips=[(690,850),(660,880),(700,825),(680,825),(650,850),(650,850),(700,825),(710,850)]
scale=1/3
frames=[]; records=[]
for idx,hip in enumerate(hips):
 variants={1:'correction2',2:'correction5',3:'correction1',4:'correction3',5:'correction2',6:'correction3'}
 source=OUT/'source/v5'/(f'frame_{idx:03}-{variants[idx]}.png' if idx in variants else f'frame_{idx:03}.png')
 im=Image.open(source).convert('RGBA');assert im.size==(1254,1254)
 g=GUIDE['frames'][idx];gx,gy=g['hip_root'];target=(gx-12,gy+3)
 offset=(round(target[0]-hip[0]*scale),round(target[1]-hip[1]*scale))
 f=Image.new('RGBA',(512,512));f.alpha_composite(im.resize((418,418),Image.Resampling.LANCZOS),offset)
 path=DEST/'frames'/f'frame_{idx:03}.png';f.save(path);frames.append(f)
 records.append({'index':idx,'file':str(path.relative_to(ROOT)),'source':str(source.relative_to(ROOT)),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_pelvis_estimate':list(hip),'target_pelvis':list(target),'translation':list(offset),'duration_ms':1000/12,'guide_phase':g['phase'],'support':g['supporting_foot']})
meta={'status':'needs-fix','purpose':'diagnostic only; no native gameplay capture','scale':scale,'source_canvas':[1254,1254],'scaled_canvas':[418,418],'canvas':[512,512],'display_scale':0.5,'floor_y':440,'pivot':[256,440],'registration':'estimated pelvis to R03 hip trajectory shifted(-12,+3); same source scale for every drawing; approximate landmarks +/-15 source px; no silhouette fitting/foot pinning','drawing_fps':12,'frames':records,'alpha_cleanup':'none; source alpha preserved','left_direction':'not exported; asymmetric outfit mirroring unapproved','playback_inspected':False}
(DEST/'metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
for name,color in [('plum','#25192e'),('white','#ffffff'),('turquoise','#00c9c3')]:
 board=Image.new('RGBA',(2048,1088),color);d=ImageDraw.Draw(board)
 for i,f in enumerate(frames):
  x=i%4*512;y=i//4*544;board.alpha_composite(f,(x,y));d.line((x,y+440,x+512,y+440),fill='#aa4050');d.line((x+256,y+295,x+256,y+455),fill='#986a7e');tx,ty=records[i]['target_pelvis'];d.ellipse((x+tx-3,y+ty-3,x+tx+3,y+ty+3),fill='#20a05a');d.text((x+12,y+515),f'{i:03} {records[i]["guide_phase"]}; provisional',fill='#221424' if name!='plum' else '#f5d8a4')
 board.convert('RGB').save(DEST/f'alpha-{name}.png')
board=Image.new('RGBA',(2048,1088),'#25192e');d=ImageDraw.Draw(board)
for i,f in enumerate(frames):
 x=i%4*512;y=i//4*544;g=Image.open(ROOT/f'references/motion/R03/white-guides/frame_{i:03}.png').convert('RGBA').resize((256,256));board.alpha_composite(g,(x,y+100));board.alpha_composite(f.resize((256,256),Image.Resampling.LANCZOS),(x+256,y+100));d.text((x+12,y+380),f'{i:03} R03 guide | H01 (same game scale)',fill='#f5d8a4')
board.convert('RGB').save(DEST/'guide-comparison.png')
# Silent60fps streams, five identical exposures per drawing, eight repeated cycles.
for name,size,display,pos in [('loop-game.mp4',(1280,720),256,(512,400)),('loop-close.mp4',(720,720),512,(104,100))]:
 p=subprocess.Popen(['/opt/homebrew/bin/ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','60','-i','-','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(DEST/name)],stdin=subprocess.PIPE)
 for _ in range(8):
  for i,f in enumerate(frames):
   bg=Image.new('RGBA',size,'#25192e');bg.alpha_composite(f.resize((display,display),Image.Resampling.LANCZOS),pos);d=ImageDraw.Draw(bg);floor=pos[1]+round(440*display/512);d.line((0,floor,size[0],floor),fill='#aa4050');d.text((20,20),f'ANIMATION MOCKUP | H01 v5-r7 NEEDS-FIX | 12 drawings/sec | {i:03}',fill='#f5d8a4');data=bg.convert('RGB').tobytes()
   for _ in range(5):p.stdin.write(data)
 p.stdin.close();assert p.wait()==0
print('Saved eight provisional registered frames, metadata, alpha/guide sheets, two silent60fps loops.')

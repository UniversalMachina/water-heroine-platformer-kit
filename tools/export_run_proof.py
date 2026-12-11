"""Uniform atlas extraction and honest evidence export. Never fit individual silhouettes."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw
import numpy as np
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'assets/generated/H01';src=out/'source/run-atlas-v3.png'
im=Image.open(src).convert('RGBA'); print('Source',im.size)
# Use a single scale for the entire atlas. All cells get identical dimensions and placement.
# Generated bodies fill cells (~392px); scale every cell uniformly to 372px and translate to a 512px canvas.
cell=372
atlas=im.resize((cell*5,cell*2),Image.Resampling.LANCZOS)
frames=[];records=[];outframes=out/'frames-v3';outframes.mkdir(exist_ok=True)
for i in range(10):
    f=Image.new('RGBA',(512,512));f.alpha_composite(atlas.crop(((i%5)*cell,(i//5)*cell,(i%5+1)*cell,(i//5+1)*cell)),(70,68))
    f.save(outframes/f'frame_{i:03}.png');frames.append(f)
    a=np.asarray(f);alpha=a[:,:,3];solid=alpha>200;ys,xs=np.where(solid)
    records.append({'file':f'frames-v3/frame_{i:03}.png','duration_ms':1000/12,'guide_index':i,'solid_bounds':[int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)],'alpha_extrema':[int(alpha.min()),int(alpha.max())],'opaque_fraction':float((alpha==255).mean()),'border_alpha_pixels':int(np.count_nonzero(alpha[0])+np.count_nonzero(alpha[-1])+np.count_nonzero(alpha[:,0])+np.count_nonzero(alpha[:,-1]))})
meta=json.loads((out/'metadata.json').read_text());meta.update(status='needs-fix',current_attempt='v3',frames=records,registration={'method':'uniform whole-atlas scale then equal-cell crop and identical translation; no per-frame crop/fit','source_size':list(im.size),'normalized_atlas_size':[1860,744],'cell_size':[372,372],'translation':[70,68]},references_actually_supplied=['references/motion/R01/pose-guide-atlas.png','assets/heroine/heroine.png'],root_motion_mode='gameplay; stride estimate pending final pose approval',ground_line_y=440,events=[],source_sha256=hashlib.sha256(src.read_bytes()).hexdigest())
(out/'metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
# Gameplay-size contact sheet and explicit three-background edge boards.
board=Image.new('RGB',(1280,576),'#30212f');d=ImageDraw.Draw(board)
for i,f in enumerate(frames):
 x=i%5*256;y=i//5*288;board.paste(f.resize((256,256),Image.Resampling.LANCZOS),(x,y),f.resize((256,256),Image.Resampling.LANCZOS));d.text((x+8,y+262),f'{i:02} | R01 {i+1} | 1/12s',fill='#f0c697')
board.save(out/'contact-sheet-v3.png')
for color,name in [('#30212f','plum'),('#ffffff','white'),('#00b9bc','turquoise')]:
 b=Image.new('RGBA',(2560,1024),color)
 for i,f in enumerate(frames):b.alpha_composite(f,((i%5)*512,(i//5)*512))
 b.convert('RGB').save(out/f'alpha-{name}-v3.png')
# Guide/result at actual game scale, every assigned reference.
b=Image.new('RGB',(2560,576),'#171a24');d=ImageDraw.Draw(b)
for i,f in enumerate(frames):
 x=(i%5)*512;y=i//5*288;guide=Image.open(ROOT/f'references/motion/R01/frames/frame_{i:03}.png').resize((256,256))
 b.paste(guide,(x,y));g=f.resize((256,256),Image.Resampling.LANCZOS);b.paste(g,(x+256,y),g);d.text((x+4,y+262),f'R01 source {i+1} | H01 target {i}',fill='white')
b.save(out/'guide-comparison-v3.png')
# 60fps evidence: silent, exact held drawings; not engine footage.
for name,size,display,pos in [('loop-actual-size-v3.mp4',(1280,720),256,(512,400)),('loop-close-v3.mp4',(720,720),512,(104,100))]:
 p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','60','-i','-','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(out/name)],stdin=subprocess.PIPE)
 for _ in range(6):
  for f in frames:
   bg=Image.new('RGBA',size,'#30212f');g=f.resize((display,display),Image.Resampling.LANCZOS);bg.alpha_composite(g,pos);draw=ImageDraw.Draw(bg);draw.text((20,20),'ANIMATION MOCKUP | H01 v3 NEEDS-FIX | 12 drawings/sec',fill='#f0c697');line=pos[1]+round(440*display/512);draw.line((0,line,size[0],line),fill='#9c2626');rgb=bg.convert('RGB').tobytes()
   for _ in range(5):p.stdin.write(rgb)
 p.stdin.close();assert p.wait()==0
print('Saved ten fixed-canvas drawings, metadata, contact/alpha/guide boards and silent loops; status needs-fix.')

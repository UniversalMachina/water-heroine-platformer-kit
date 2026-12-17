"""Read-only source validation and diagnostic boards; never modify source artwork."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib,subprocess
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/H01/diagnostic-v5-r7'
meta=json.loads((OUT/'metadata.json').read_text());stats=[]
for rec in meta['frames']:
 p=ROOT/rec['source'];assert hashlib.sha256(p.read_bytes()).hexdigest()==rec['sha256']
 im=Image.open(ROOT/rec['file']);assert im.mode=='RGBA' and im.size==(512,512)
 a=np.asarray(im)[:,:,3];yy,xx=np.where(a>=128)
 stats.append({'drawing':rec['index'],'opaque_top':int(yy.min()),'opaque_bottom':int(yy.max()),'floor_offset':int(yy.max())-440,'low_alpha_1_8':int(((a>0)&(a<=8)).sum())})
(OUT/'contact-diagnostic.json').write_text(json.dumps(stats,indent=2)+'\n')
for name in ['loop-game.mp4','loop-close.mp4']:
 probe=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','quiet','-show_streams','-show_format','-of','json',str(OUT/name)]));v=probe['streams'][0];assert len(probe['streams'])==1 and v['r_frame_rate']=='60/1' and int(v['nb_frames'])==320
 (OUT/(name+'.probe.json')).write_text(json.dumps(probe,indent=2)+'\n')
# Decode exposure boundaries at original 1280x720, then extract a common 320px square.
(OUT/'decoded').mkdir(exist_ok=True)
indices=[9,10,14,15,29,30,34,35,39,40];board=Image.new('RGB',(1280,1020),'#25192e');d=ImageDraw.Draw(board)
for j,n in enumerate(indices):
 raw=subprocess.check_output(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(OUT/'loop-game.mp4'),'-vf',f'select=eq(n\\,{n})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-']);im=Image.frombytes('RGB',(1280,720),raw);im.save(OUT/'decoded'/f'frame-{n:03}.png')
 x=j%4*320;y=j//4*340;board.paste(im.crop((480,360,800,680)),(x,y+20));d.text((x+8,y+3),f'video {n}: drawing {(n//5)%8}',fill='white')
board.save(OUT/'decoded-boundaries.png')
# Common crop at uniform 3x: grid coordinates remain in the 512px export space.
board=Image.new('RGB',(1320,840),'#25192e');d=ImageDraw.Draw(board)
for j,idx in enumerate([0,1,2,4,5,6]):
 im=Image.new('RGBA',(512,512),'#25192e');im.alpha_composite(Image.open(OUT/'frames'/f'frame_{idx:03}.png'));di=ImageDraw.Draw(im)
 for x in range(120,341,20):di.line((x,380,x,460),fill='#507067');di.text((x+1,382),str(x),fill='white')
 for y in [400,420,440]:di.line((120,y,340,y),fill='#ff4488' if y==440 else '#507067');di.text((121,y),str(y),fill='white')
 x=j%2*660;y=j//2*280;board.paste(im.crop((120,380,340,460)).resize((660,240),Image.Resampling.NEAREST),(x,y+30));d.text((x+10,y+6),f'drawing {idx}: export grid, 3x, floor440',fill='white')
board.save(OUT/'foot-landmark-grid.png')
print(json.dumps(stats))
# Manual visible sandal proxies inspected on foot-landmark-grid.png (not material tracking).
landmarks={0:{'heel':[270,436],'toe':[323,436]},1:{'heel':[220,435],'toe':[275,435]},2:{'heel':[165,411],'toe':[206,437]},4:{'heel':[274,440],'toe':[335,440]},5:{'heel':[225,433],'toe':[276,433]},6:{'heel':[160,412],'toe':[203,437]}}
records=[];board=Image.new('RGB',(1200,720),'#25192e');d=ImageDraw.Draw(board)
for j,(idx,pts) in enumerate(landmarks.items()):
 cam=idx*22;im=Image.new('RGBA',(1280,720),'#25192e');im.alpha_composite(Image.open(OUT/'frames'/f'frame_{idx:03}.png').resize((256,256),Image.Resampling.LANCZOS),(302,400));di=ImageDraw.Draw(im)
 for world in range(400,621,20):
  sx=round(world-cam);di.line((sx,530,sx,660),fill='#507067');di.text((sx+1,650),str(world),fill='white')
 di.line((0,620,1280,620),fill='#ff4488');wp={}
 for key,(x,y) in pts.items():
  sx,sy=302+x/2,400+y/2;wp[key]={'export':[x,y],'world':[cam+sx,sy]};di.ellipse((sx-2,sy-2,sx+2,sy+2),outline='#ffff00' if key=='toe' else '#00ffff',width=1)
 x=j%3*400;y=j//3*360;board.paste(im.crop((310,500,510,670)).resize((400,340),Image.Resampling.NEAREST),(x,y+20));d.text((x+8,y+4),f'drawing{idx}; world grid20px; 2x',fill='white')
 records.append({'drawing':idx,'camera_x':cam,'landmarks':wp,'manual_export_uncertainty_px':3})
for a,b in [(0,1),(1,2),(4,5),(5,6)]:
 prev=next(r for r in records if r['drawing']==a);cur=next(r for r in records if r['drawing']==b)
 cur['world_delta_from_previous']={key:[cur['landmarks'][key]['world'][axis]-prev['landmarks'][key]['world'][axis] for axis in [0,1]] for key in ['heel','toe']}
board.save(OUT/'stance-comparison.png')
(OUT/'stance-comparison.json').write_text(json.dumps({'method':'New static compositions using current r7 exports and the T00v4 placement/speed contract; not decoded T00v4 footage. World x = 22*drawing +302 +export_x/2. Visible proxies may change with foot shape/roll and are not identical material points. No fitted speed.','speed_px_s':264,'drawing_fps':12,'within_five_render_frame_hold_world_translation_px':17.6,'records':records},indent=2)+'\n')

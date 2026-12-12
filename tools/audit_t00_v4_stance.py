"""Non-destructive movie/source verification and approximate stance diagnostics."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib,subprocess
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/T00/diagnostic-v4';DEST=OUT/'stance-audit'
META=json.loads((OUT/'metadata.json').read_text())
for rec in META['layers']+META['body_sources']:
 p=ROOT/rec.get('source',rec.get('path'));assert hashlib.sha256(p.read_bytes()).hexdigest()==rec['sha256']
for name,count in [('constant-264-12fps.mp4',480),('camera-bounds-held-pose.mp4',1200)]:
 data=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','quiet','-show_streams','-show_format','-of','json',str(OUT/name)]));assert len(data['streams'])==1;v=data['streams'][0];assert v['codec_type']=='video' and v['r_frame_rate']=='60/1' and int(v['nb_frames'])==count and v['width']==1280 and v['height']==720;(OUT/(name+'.probe.json')).write_text(json.dumps(data,indent=2)+'\n')
time=json.loads((OUT/'constant-264-12fps.mp4.timeline.json').read_text());assert all(t['body_index']==(n//5)%8 and abs(t['camera_x']-264*n/60)<1e-6 for n,t in enumerate(time))
# Landmark estimates from foot-landmark-grid.png, in512px export coordinates.
landmarks={0:{'heel':[270,436],'toe':[323,436]},1:{'heel':[233,436],'toe':[286,436]},2:{'heel':[156,409],'toe':[197,436]},4:{'heel':[274,440],'toe':[335,440]},5:{'heel':[225,433],'toe':[275,433]},6:{'heel':[159,411],'toe':[202,436]}}
records=[];board=Image.new('RGB',(1280,1140),'#25192e');d=ImageDraw.Draw(board)
for j,(idx,pts) in enumerate(landmarks.items()):
 n=idx*5;cam=264*n/60
 raw=subprocess.check_output(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(OUT/'constant-264-12fps.mp4'),'-vf',f'select=eq(n\\,{n})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-']);im=Image.frombytes('RGB',(1280,720),raw);im.save(DEST/f'decoded-{n:03}.png');dr=ImageDraw.Draw(im)
 for world in range(400,621,20):
  sx=round(world-cam);dr.line((sx,530,sx,660),fill='#50eac9');dr.text((sx+2,650),str(world),fill='#ffffff')
 dr.line((0,620,1280,620),fill='#ff4488');wp={}
 for key,(x,y) in pts.items():
  screen=(302+x*.5,400+y*.5);wp[key]={'export':[x,y],'screen':screen,'world':[cam+screen[0],screen[1]]};sx,sy=screen;dr.ellipse((sx-3,sy-3,sx+3,sy+3),outline='#ffff00' if key=='toe' else '#00ffff',width=2)
 f=Image.open(ROOT/f'assets/generated/H01/diagnostic-v5-r4/frames/frame_{idx:03}.png');a=np.asarray(f)[:,:,3];yy,xx=np.where(a>=128);bottom=int(yy.max());ys,xs=np.where((a>=128)&(np.indices(a.shape)[0]>=bottom-2));footrange=[int(xs.min()),int(xs.max())];worldrange=[cam+302+x*.5 for x in footrange]
 records.append({'drawing':idx,'video_frame':n,'time_s':n/60,'camera_x':cam,'support':'near' if idx<3 else 'far','landmarks':wp,'manual_export_uncertainty_px':3,'lowest3row_silhouette_interval_export':footrange,'lowest3row_interval_world':worldrange,'opaque_bottom':bottom,'within_hold_world_translation_game_px':264*4/60})
 crop=im.crop((280,510,600,690)).resize((640,360),Image.Resampling.NEAREST);x=j%2*640;y=j//2*380;board.paste(crop,(x,y+20));d.text((x+8,y+3),f'frame{n}: drawing{idx}; world grid20px; cyan heel/yellow toe',fill='white')
 im.save(DEST/f'annotated-{n:03}.png')
board.save(DEST/'world-stance-board.png')
for pair in [(0,1),(1,2),(4,5),(5,6)]:
 a=next(r for r in records if r['drawing']==pair[0]);b=next(r for r in records if r['drawing']==pair[1]);b['delta_from_previous_stance']={key:[round(b['landmarks'][key]['world'][axis]-a['landmarks'][key]['world'][axis],2) for axis in [0,1]] for key in ['heel','toe']}
(DEST/'measurements.json').write_text(json.dumps({'method':'Manual visible sandal heel/toe proxies, not identical material points or force/contact measurements. Lowest3opaque rows provide silhouette interval, not collision geometry. Worldx=camerax+302+exportx/2. All samples are drawing-exposure starts. No fitted speed.','speed_px_s':264,'drawing_fps':12,'records':records},indent=2)+'\n')
print(json.dumps(records,indent=2))

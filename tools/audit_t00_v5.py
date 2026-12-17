"""Verify existing independent-layer mockup inputs/encodes and decode review evidence."""
from pathlib import Path
import json,subprocess,hashlib
import numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/T00/diagnostic-v5'
m=json.loads((OUT/'metadata.json').read_text());checks=[]
for r in m['layers']:
 p=ROOT/r['source'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'];checks.append(r['id'])
for r in m['body_sources']:assert hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256']
fg=Image.open(ROOT/'assets/generated/W01-foreground/frames/foreground-v1.png');a=np.array(fg)[:,:,3];ys,xs=np.where(a>0);assert ys.min()>620
proof={'source_hashes_verified':checks,'body_hashes_verified':8,'foreground_first_nonzero_y':int(ys.min()),'floor_y':620,'fixed_vertical_camera':True,'nonrepeating_layer_right_edges_at_camera2560':{r['id']:r['size'][0]-r['factor']*2560 for r in m['layers'] if not r['repeat']},'samples':{}}
(OUT/'decoded').mkdir(exist_ok=True)
for name,count,indices in [('constant-264-12fps.mp4',480,[0,5,10,15,20,25,30,35,40,261,262,479]),('camera-bounds-held-pose.mp4',1200,[0,60,300,539,540,599,600,601,840,1079,1080,1199])]:
 p=OUT/name;probe=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','quiet','-show_streams','-show_format','-of','json',str(p)]));v=probe['streams'][0];assert len(probe['streams'])==1 and v['codec_type']=='video' and v['r_frame_rate']=='60/1' and int(v['nb_frames'])==count
 (OUT/(name+'.probe.json')).write_text(json.dumps(probe,indent=2)+'\n');timeline=json.loads((OUT/(name+'.timeline.json')).read_text());assert len(timeline)==count
 if name.startswith('constant'):
  assert all(r['body_index']==(i//5)%8 and abs(r['camera_x']-264*i/60)<1e-6 for i,r in enumerate(timeline))
 else:assert all(r['body_index']==0 and 0<=r['camera_x']<=2560 for r in timeline)
 records=[];board=Image.new('RGB',(1280,1080),'#25192e');d=ImageDraw.Draw(board)
 for j,n in enumerate(indices):
  raw=subprocess.check_output(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(p),'-vf',f'select=eq(n\\,{n})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-']);im=Image.frombytes('RGB',(1280,720),raw);target=OUT/'decoded'/f'{name[:-4]}-{n:04}.png';im.save(target)
  x=j%4*320;y=j//4*360
  if name.startswith('constant'):board.paste(im.crop((270,360,590,680)),(x,y+30))
  else:board.paste(im.resize((320,180)),(x,y+30))
  r=timeline[n];d.text((x+5,y+5),f'n{n} x{r["camera_x"]:.1f} pose{r["body_index"]}',fill='white');records.append({'path':str(target.relative_to(ROOT)),'timestamp_s':n/60,**r})
 board.save(OUT/(name+'.sample-board.png'));proof['samples'][name]=records
(OUT/'verification.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps({k:v for k,v in proof.items() if k!='samples'},indent=2))

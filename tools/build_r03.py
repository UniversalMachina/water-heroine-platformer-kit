from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib,subprocess
ROOT=Path(__file__).resolve().parents[1];p=ROOT/'references/motion/R03';(p/'frames').mkdir(exist_ok=True)
phases=['near contact','near down/passing','near push-off, far knee forward','flight far forward','far contact','far down/passing','far push-off, near knee forward','flight near forward']
hips=[(262,302),(265,305),(263,300),(261,292)]*2
support=['near','near','near',None,'far','far','far',None]
feet=[(276,359),(257,359),(233,359),None,(285,359),(257,359),(230,359),None]
frames=[];records=[]
for i in range(8):
 src=p/f'frames-source/frame_{i:03}.png';im=Image.open(src).convert('RGBA');f=im.transform((512,512),Image.Transform.AFFINE,(.5,0,128,0,.5,140),resample=Image.Resampling.BICUBIC);f.save(p/f'frames/frame_{i:03}.png');frames.append(f)
 records.append({'source_file':f'frames-source/frame_{i:03}.png','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'source_index':i+1,'source_time_s':None,'source_exposure_ms':None,'target_index':i,'target_time_s':i/12,'target_exposure_ms':1000/12,'phase':phases[i],'near_limb_identity':'light/white foot and hand in original','far_limb_identity':'gray foot and hand in original','source_hip':hips[i],'hip_root':[256+(hips[i][0]-256)*2,440+(hips[i][1]-360)*2],'supporting_foot':support[i],'source_support_foot':feet[i],'registered_support_foot':None if feet[i] is None else [256+(feet[i][0]-256)*2,440+(feet[i][1]-360)*2],'intended_travel_canvas_px':44,'file':f'frames/frame_{i:03}.png'})
meta={'asset_id':'R03','gate_id':'R01','status':'in-progress','canvas_size':[512,512],'pivot':[256,440],'drawing_fps':12,'display_scale':.5,'source_fps':None,'source_exposures':'unspecified in provided archive and source page','retiming':'all eight poses in original order, deliberately exposed equally at 12/sec; no claim of original temporal speed','count_rationale':'eight authored run poses include light and gray leg support and flight; no forced subsampling','loop_seconds':8/12,'stride_estimate':{'method':'near support x relative to hip between source 1 and 3: (276-262)-(233-263)=44 source px over 2 exposures; factor2 normalization','canvas_travel_per_drawing':44,'game_speed_px_s':264,'game_stride_px':176,'status':'provisional until final heroine stance tuning'},'frames':records}
(p/'pose-map.json').write_text(json.dumps(meta,indent=2)+'\n');board=Image.new('RGBA',(2048,1088),'#30212f');d=ImageDraw.Draw(board)
for i,f in enumerate(frames):
 x=i%4*512;y=i//4*544;board.alpha_composite(f,(x,y));d.text((x+10,y+515),f'{i} {phases[i]}',fill='white')
board.convert('RGB').save(p/'pose-guide-atlas.png')
proc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','512x512','-r','60','-i','-','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(p/'reference-loop-60fps.mp4')],stdin=subprocess.PIPE)
for _ in range(9):
 for f in frames:
  b=Image.new('RGBA',(512,512),'#30212f');b.alpha_composite(f);raw=b.convert('RGB').tobytes()
  for _ in range(5):proc.stdin.write(raw)
proc.stdin.close();assert proc.wait()==0
print('R03 guide/map/loop saved; awaiting visual review')

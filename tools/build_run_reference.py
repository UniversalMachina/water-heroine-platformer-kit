"""Deterministic photo registration/exposure export; no generated motion."""
from pathlib import Path
import json, hashlib, subprocess
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]; out=ROOT/'references/motion/R01'
src=out/'source/muybridge-plate-60.jpg'; im=Image.open(src).convert('RGB')
# Explicit scan coordinates determined by inspecting the actual plate.
xs=[40,680,1350,2014,2678]; hips=[350,1015,1670,2338,3000,350,1020,1700,2350,3002]
ys=[376,370,365,388,382,1205,1205,1215,1225,1210]
phases=['flight far leg forward','descending far leg forward','far contact/down','far support passing','far push-off; near knee forward','near launch/flight','descending near leg forward','near contact/down','near support passing','near push-off; far knee forward']
support=[None,None,'far','far','far','far toe leaving',None,'near','near','near']
# Ball-of-foot x from inspected support phases; used for provisional stride estimate.
feet=[None,None,1805,2340,2910,166,None,1925,2510,3035]
(out/'frames').mkdir(exist_ok=True); frames=[]; records=[]; s=.50
for i in range(10):
    row=i//5; x=xs[i%5]; y=52 if row==0 else 854; ground=744 if row==0 else 1584
    crop=im.crop((x,y,x+640,y+760))
    target=Image.new('RGB',(512,512),'#2d2928')
    dx=round(256-(hips[i]-x)*s); dy=round(440-(ground-y)*s)
    target.paste(crop.resize((320,380),Image.Resampling.LANCZOS),(dx,dy))
    target.save(out/f'frames/frame_{i:03}.png');frames.append(target)
    records.append({'source_plate_frame':i+1,'source_time_s':None,'source_fps':None,'target_index':i,'target_time_s':i/12,'duration_ms':1000/12,'phase':phases[i],'near_leg':'trailing then recovery' if i<5 else 'forward then support','far_leg':'forward then support' if i<5 else 'trailing then recovery','source_hip':[hips[i],ys[i]],'registered_hip':[256,440+(ys[i]-ground)*s],'ground_line_y':440,'supporting_foot':support[i],'source_support_ball_x':feet[i],'support_ball_relative_to_hip':None if feet[i] is None else (feet[i]-hips[i])*s,'source_crop':[x,y,640,760],'uniform_scale':s,'translation':[dx,dy],'file':f'frames/frame_{i:03}.png'})
# Far stance: contact to toe-off, same-limb x shift relative to hip, 2 target exposures.
travel=(records[2]['support_ball_relative_to_hip']-records[4]['support_ball_relative_to_hip'])/2
meta={'asset_id':'R01','status':'in-progress','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'source_fps':None,'source_exposure_times':'unknown in available source; printed ordered photographs','retiming':'all ten numbered lateral photos in printed order, equally exposed at 12/sec; original timing unknown, not preserved as a measured rate','drawing_fps':12,'cycle_seconds':10/12,'count_rationale':'ten consecutive lateral photos span both alternating support phases and flight-to-flight seam; none omitted to force eight','canvas_size':[512,512],'pivot':[256,440],'display_scale':.5,'stride_estimate':{'method':'far stance ball x relative to hip, source frames 3 to 5; approximate manual landmarks','frame_travel_canvas_px':travel,'cycle_travel_canvas_px':travel*10,'game_speed_px_s':travel*.5*12,'uncertainty':'manual landmarks and stylized proportions require tuning against final heroine stance; not original subject speed'},'frames':records}
(out/'pose-map.json').write_text(json.dumps(meta,indent=2)+'\n')
board=Image.new('RGB',(2560,1088),'#171a24');d=ImageDraw.Draw(board)
for i,f in enumerate(frames):
    x=(i%5)*512;y=(i//5)*544;board.paste(f,(x,y));d.text((x+10,y+516),f'{i:02} | source {i+1} | {phases[i]}',fill='white')
board.save(out/'pose-guide-atlas.png')
# Silent 60fps loop: five exact display exposures per authored drawing, six cycles.
for scale,name in [(1,'reference-loop-60fps.mp4')]:
    proc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','512x512','-r','60','-i','-','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(out/name)],stdin=subprocess.PIPE)
    for _ in range(6):
        for f in frames:
            for _ in range(5):proc.stdin.write(f.tobytes())
    proc.stdin.close();assert proc.wait()==0
frames[0].save(out/'reference-loop.gif',save_all=True,append_images=frames[1:],duration=[80,80,90]*3+[80],loop=0)
print(json.dumps(meta['stride_estimate']))

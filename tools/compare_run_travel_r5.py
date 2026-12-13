"""Compare fixed-r5/guide geometry at explicit constant trial speeds. No artwork edits."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib,subprocess
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/H01/travel-audit-r5';SOURCE=ROOT/'assets/generated/H01/diagnostic-v5-r5'
if OUT.exists():raise SystemExit('Preserve prior travel audit; choose a new version.')
OUT.mkdir();(OUT/'decoded').mkdir()
gmeta=json.loads((ROOT/'references/motion/R03/pose-map.json').read_text());hmeta=json.loads((SOURCE/'metadata.json').read_text());hstance=json.loads((SOURCE/'stance-comparison.json').read_text())
heroes=[];guides=[];hashes=[]
for i in range(8):
 hp=SOURCE/'frames'/f'frame_{i:03}.png';gp=ROOT/'references/motion/R03/white-guides'/f'frame_{i:03}.png'
 heroes.append(Image.open(hp).convert('RGBA'))
 g=Image.new('RGBA',(512,512),'white');g.alpha_composite(Image.open(gp).convert('RGBA'),(-12,3));guides.append(g)
 for p in [hp,gp]:hashes.append({'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
# Both guides and heroine share target hip coordinates. Global guide translation only.
board=Image.new('RGB',(1320,840),'#25192e');d=ImageDraw.Draw(board)
for j,i in enumerate([0,1,2,4,5,6]):
 x=j%3*440;y=j//3*420
 for k,src in enumerate([guides[i],heroes[i]]):
  bg=Image.new('RGBA',(512,512),'#25192e');bg.alpha_composite(src);dr=ImageDraw.Draw(bg)
  for xx in range(120,341,20):dr.line((xx,365,xx,455),fill='#658e85');dr.text((xx+1,367),str(xx),fill='#333333' if k==0 else 'white')
  dr.line((120,440,340,440),fill='#df3972')
  if k==0:
   sx,sy=gmeta['frames'][i]['registered_support_foot'];sx-=12;sy+=3;dr.ellipse((sx-3,sy-3,sx+3,sy+3),fill='#0099dd')
  board.paste(bg.crop((120,365,340,455)).resize((440,180),Image.Resampling.NEAREST),(x,y+30+k*195))
 d.text((x+8,y+5),f'{i:03}: shifted R03 above | r5 below; 2x',fill='white')
board.save(OUT/'guide-foot-comparison.png')
# One three-row movie; guide left, heroine right. Each row has independent ground travel.
speeds=[264,360,396];size=(1280,720);timeline=[]
p=subprocess.Popen(['/opt/homebrew/bin/ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(OUT/'trial-speeds.mp4')],stdin=subprocess.PIPE)
for n in range(320):
 idx=(n//5)%8;t=n/60;bg=Image.new('RGBA',size,'#25192e');d=ImageDraw.Draw(bg)
 for row,speed in enumerate(speeds):
  yy=row*240;floor=yy+220
  # The complete 256px guide is cropped only in transparent/white margins by row boundaries.
  guide=guides[idx].resize((256,256),Image.Resampling.LANCZOS)
  bg.paste('#f1eef3',(0,yy,640,yy+240));bg.alpha_composite(guide,(192,yy));bg.alpha_composite(heroes[idx].resize((256,256),Image.Resampling.LANCZOS),(832,yy))
  # Draw ground markers after body, only below floor to avoid obscuring contact.
  d=ImageDraw.Draw(bg)
  for left in [0,640]:
   for world in range(-40,4001,40):
    sx=left+world-speed*t
    if left<=sx<left+640:
     d.line((round(sx),floor,round(sx),floor+16),fill='#409e94',width=2)
  d.line((0,floor,1280,floor),fill='#c34571');d.line((640,yy,640,yy+240),fill='#90677d')
  d.text((8,yy+8),f'R03 guide | {speed}px/s | drawing{idx}',fill='#33243c');d.text((648,yy+8),f'H01r5 | {speed}px/s | 12 drawings/sec | MOCKUP NEEDS-FIX',fill='#f5d8a4')
 timeline.append({'render_frame':n,'t':t,'drawing':idx,'root_travel_px':[s*t for s in speeds]});p.stdin.write(bg.convert('RGB').tobytes())
p.stdin.close();assert p.wait()==0
meta={'status':'needs-fix','purpose':'trial ground speeds, no accepted speed or source changes','source_hashes':hashes,'speeds_game_px_s':speeds,'drawing_fps':12,'render_fps':60,'guide_translation_export':[-12,3],'hero_registration':'unchanged r5','display_scale':0.5,'row_floor_y':[220,460,700],'guide_position_x':192,'hero_position_x':832,'duration_s':320/60,'no_generation':True,'no_interpolation':True,'normal_speed_playback_inspected':False}
(OUT/'metadata.json').write_text(json.dumps(meta,indent=2)+'\n');(OUT/'timeline.json').write_text(json.dumps(timeline,indent=2)+'\n')
probe=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','quiet','-show_streams','-show_format','-of','json',str(OUT/'trial-speeds.mp4')]));assert len(probe['streams'])==1 and int(probe['streams'][0]['nb_frames'])==320 and probe['streams'][0]['r_frame_rate']=='60/1';(OUT/'probe.json').write_text(json.dumps(probe,indent=2)+'\n')
records=[]
for speed in speeds:
 deltas=[]
 for a,b in [(0,1),(1,2),(4,5),(5,6)]:
  ga=gmeta['frames'][a]['registered_support_foot'];gb=gmeta['frames'][b]['registered_support_foot'];ha=next(r for r in hstance['records'] if r['drawing']==a);hb=next(r for r in hstance['records'] if r['drawing']==b)
  deltas.append({'pair':[a,b],'guide_support_proxy_delta_game':[speed/12+(gb[0]-ga[0])/2,(gb[1]-ga[1])/2],**{f'hero_{key}_delta_game':[speed/12+(hb['landmarks'][key]['export'][0]-ha['landmarks'][key]['export'][0])/2,(hb['landmarks'][key]['export'][1]-ha['landmarks'][key]['export'][1])/2] for key in ['heel','toe']}})
 records.append({'speed':speed,'deltas':deltas,'within_hold_travel_px':speed*4/60})
(OUT/'measurements.json').write_text(json.dumps({'warning':'Guide support proxy from historical pose map is not the toe landmark. Compare temporal deltas within each method; do not subtract unlike absolute points. Hero manual proxy uncertainty +/-3 export px.','trials':records},indent=2)+'\n')
for n in [0,5,10,20,25,30,39,40]:
 raw=subprocess.check_output(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(OUT/'trial-speeds.mp4'),'-vf',f'select=eq(n\\,{n})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-']);Image.frombytes('RGB',size,raw).save(OUT/'decoded'/f'frame-{n:03}.png')
print(json.dumps(records,indent=2))

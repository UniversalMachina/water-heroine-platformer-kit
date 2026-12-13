"""Non-destructive arm landmark audit at unchanged r6 registration."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/generated/H01/arm-audit-r6';OUT.mkdir(exist_ok=True);(OUT/'pairs').mkdir(exist_ok=True)
records=[]
for i in range(8):
 hp=ROOT/f'assets/generated/H01/diagnostic-v5-r6/frames/frame_{i:03}.png';gp=ROOT/f'references/motion/R03/white-guides/frame_{i:03}.png'
 g=Image.new('RGBA',(512,512),'white');g.alpha_composite(Image.open(gp).convert('RGBA'),(-12,3));h=Image.new('RGBA',(512,512),'#25192e');h.alpha_composite(Image.open(hp).convert('RGBA'))
 b=Image.new('RGBA',(1024,544),'#25192e');b.alpha_composite(g,(0,0));b.alpha_composite(h,(512,0));d=ImageDraw.Draw(b)
 for col in [0,512]:
  overlay=Image.new('RGBA',b.size);od=ImageDraw.Draw(overlay)
  for x in range(100,451,50):od.line((col+x,150,col+x,380),fill=(10,160,160,55));d.text((col+x+1,365),str(x),fill='#009999')
  for y in range(150,351,50):od.line((col+100,y,col+450,y),fill=(10,160,160,55));d.text((col+100,y+1),str(y),fill='#009999')
  b.alpha_composite(overlay)
 d=ImageDraw.Draw(b);d.text((12,520),f'{i:03}: R03 shifted(-12,+3) | r6; coordinates in512px export space',fill='white');b.convert('RGB').save(OUT/f'pairs/frame_{i:03}.png')
 records.append({'drawing':i,'files':[{'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [gp,hp]]})
(OUT/'inputs.json').write_text(json.dumps({'guide_translation':[-12,3],'hero_registration':'unchanged r6','records':records},indent=2)+'\n')

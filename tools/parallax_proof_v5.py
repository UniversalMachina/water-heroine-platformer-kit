"""Five actual scenery planes plus H01r7; versioned external diagnostic only."""
from pathlib import Path
import json, hashlib, math
from PIL import Image, ImageDraw, ImageOps
import parallax_proof_v2 as base

OUT = base.ROOT / 'assets/generated/T00/diagnostic-v5'
NEAR_PATH = base.ROOT / 'assets/generated/W01-near/frames/near-v1.png'
FG_PATH = base.ROOT / 'assets/generated/W01-foreground/frames/foreground-v1.png'
NEAR, FG = Image.open(NEAR_PATH).convert('RGBA'), Image.open(FG_PATH).convert('RGBA')
base.BODY_PATHS = sorted((base.ROOT / 'assets/generated/H01/diagnostic-v5-r7/frames').glob('frame_*.png'))
assert len(base.BODY_PATHS) == 8
base.BODIES = [Image.open(p).convert('RGBA').resize((256,256),Image.Resampling.LANCZOS) for p in base.BODY_PATHS]

def scene(x, frame=0, old=False, left=False, label=''):
    b = Image.new('RGBA', (1280,720), '#30212f')
    for key in ['far','middle']:
        s = base.SETTINGS[key]
        b.alpha_composite(base.LAYERS[key], (round(-x*s['factor']),round(s['position'][1])))
    b.alpha_composite(NEAR, (round(-x*.5),0))
    tex = base.LAYERS['terrain']; s = base.SETTINGS['terrain']
    start = math.floor(x/tex.width)-1
    for i in range(start,start+5):
        b.alpha_composite(tex,(round(-x+i*tex.width),round(s['position'][1])))
    body = ImageOps.mirror(base.BODIES[frame]) if left else base.BODIES[frame]
    b.alpha_composite(body,(302,400))
    b.alpha_composite(FG,(round(-x*1.1),0))
    d=ImageDraw.Draw(b);d.rectangle((0,0,1280,44),fill='#171421')
    d.text((12,8),'FIVE-PLANE EXTERNAL MOCKUP / NEEDS-FIX | '+label,fill='#f0c697')
    return b.convert('RGB')

def main():
    OUT.mkdir(parents=True,exist_ok=False)
    meta=json.loads((base.OUT/'metadata.json').read_text())
    for key in ['inspection','encoding_verified','verified_at']:meta.pop(key,None)
    meta.update(revision=5,inspection='pending',missing=['modular terrain','accepted run','bright water FX','native integration'],rasterization='integer rounded layer positions; no subpixel camera smoothing; temporal review needed')
    for key,path,tex,factor,z in [('near',NEAR_PATH,NEAR,.5,20),('foreground',FG_PATH,FG,1.1,50)]:
        meta['layers'].append({'id':key,'source':str(path.relative_to(base.ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'source_size':list(tex.size),'size':list(tex.size),'position':[0,0],'factor':factor,'repeat':False,'z':z,'scroll_axis':'x','valid_camera_bounds':[0,2560]})
    meta['body_sources'] = [{'path':str(p.relative_to(base.ROOT)), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in base.BODY_PATHS]
    meta['layers'].sort(key=lambda x:x['z'])
    meta['coverage'].update(near_right_at_max=NEAR.width-1280,foreground_right_at_max=FG.width-2816)
    meta['foreground_safety']='All nonzero alpha at y649 or below; floor620 is unobscured for all horizontal camera positions. Fixed vertical camera only.'
    (OUT/'metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
    for x in [0,640,1151,1152,1153,1280,1920,2560]:
        scene(x,label=f'camera{x}').save(OUT/f'scroll-{x:04}.png')
    (OUT/'REVIEW.md').write_text('# T00 v5 — needs-fix\n\nAll five independent source planes assembled with H01r7. Metadata/source hashes saved. Static and temporal inspection pending; no native test.\n')
    base.OUT,base.scene=OUT,scene
    base.movie('constant-264-12fps.mp4',480,'constant')
    base.movie('camera-bounds-held-pose.mp4',1200,'bounds')

if __name__=='__main__':main()

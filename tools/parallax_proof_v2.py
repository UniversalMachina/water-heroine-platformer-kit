"""Versioned external composition diagnostic; never native gameplay footage."""
from pathlib import Path
import argparse, hashlib, json, math, subprocess
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/generated/T00/diagnostic-v2'
W, H, FLOOR, BOUND = 1280, 720, 620, 2560
FILES = {'far': 'assets/environment/far.png', 'middle': 'assets/environment/middle.png', 'terrain': 'assets/environment/ground.png'}
SETTINGS = {
    'far': {'size': [1600, 900], 'position': [0, -100], 'factor': .06, 'repeat': False, 'z': 0},
    'middle': {'size': [1952, 976], 'position': [0, -356], 'factor': .25, 'repeat': False, 'z': 10},
    'terrain': {'size': [1152, 384], 'position': [0, FLOOR - 528 * 384 / 724], 'factor': 1, 'repeat': True, 'z': 30},
}
LAYERS = {k: Image.open(ROOT / p).convert('RGBA').resize(tuple(SETTINGS[k]['size']), Image.Resampling.LANCZOS) for k, p in FILES.items()}
OLD_MIDDLE = Image.open(ROOT / FILES['middle']).convert('RGBA').resize((1536, 768), Image.Resampling.LANCZOS)
BODY_PATHS = sorted((ROOT / 'assets/generated/H01/diagnostic-v5-r3/frames').glob('frame_*.png'))
assert len(BODY_PATHS) == 8
BODIES = [Image.open(p).convert('RGBA').resize((256, 256), Image.Resampling.LANCZOS) for p in BODY_PATHS]

def scene(x, frame=0, old=False, left=False, label=''):
    canvas = Image.new('RGBA', (W, H), '#30212f')
    for key in ['far', 'middle', 'terrain']:
        s = SETTINGS[key]
        tex, y, repeat = LAYERS[key], s['position'][1], s['repeat']
        if old and key == 'middle':
            tex, y, repeat = OLD_MIDDLE, -148, True
        px = -x * s['factor']
        if repeat:
            start = math.floor(-px / tex.width) - 1
            for n in range(start, start + math.ceil(W / tex.width) + 3):
                canvas.alpha_composite(tex, (round(px + n * tex.width), round(y)))
        else:
            canvas.alpha_composite(tex, (round(px), round(y)))
    body = ImageOps.mirror(BODIES[frame]) if left else BODIES[frame]
    canvas.alpha_composite(body, (302, FLOOR - 220))
    d = ImageDraw.Draw(canvas)
    d.rectangle((0, 0, W, 44), fill='#171421')
    d.text((12, 8), 'EXTERNAL MOCKUP / NEEDS-FIX | H01 r3 | ' + ('REPEATED middle' if old else 'BOUNDED middle') + ' | ' + label, fill='#f0c697')
    return canvas.convert('RGB')

def camera(t):
    if t < 1: return 0
    if t < 9: return BOUND * (.5 - .5 * math.cos(math.pi * (t - 1) / 8))
    if t < 10: return BOUND
    if t < 18: return BOUND * (.5 + .5 * math.cos(math.pi * (t - 10) / 8))
    return 0

def movie(name, count, mode):
    target = OUT / name
    if target.exists(): raise FileExistsError(target)
    p = subprocess.Popen(['/opt/homebrew/bin/ffmpeg', '-n', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1280x720', '-r', '60', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '20', '-pix_fmt', 'yuv420p', str(target)], stdin=subprocess.PIPE)
    samples = []
    for n in range(count):
        t = n / 60
        if mode == 'constant':
            x, idx, left = 264 * t, (n // 5) % 8, False
            label = f'264px/s UNVALIDATED | 12 drawings/s | x={x:.1f}'
        else:
            x, idx, left = camera(t), 0, 10 <= t < 18
            label = f'CAMERA ONLY / held pose / mirrored return | x={x:.1f}'
        p.stdin.write(scene(x, idx, left=left, label=label).tobytes())
        samples.append({'video_frame': n, 'camera_x': x, 'body_index': idx, 'mirrored': left})
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError('ffmpeg failed')
    (OUT / (name + '.timeline.json')).write_text(json.dumps(samples) + '\n')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--movies', action='store_true')
    args = parser.parse_args()
    if args.movies:
        movie('constant-264-12fps.mp4', 480, 'constant')
        movie('camera-bounds-held-pose.mp4', 1200, 'bounds')
        return
    OUT.mkdir(parents=True, exist_ok=False)
    points = [0, 1151, 1152, 1153, 2560]
    for x in points:
        for old in [False, True]:
            scene(x, old=old, label=f'camera={x}').save(OUT / f'{"repeat" if old else "bounded"}-{x:04}.png')
    board = Image.new('RGB', (2560, 1440))
    for row, x in enumerate([0, 2560]):
        for col, old in enumerate([True, False]):
            board.paste(scene(x, old=old, label=f'camera={x}'), (col * W, row * H))
    board.save(OUT / 'comparison.png')
    meta = {'status': 'needs-fix', 'type': 'external animation mockup', 'viewport': [W, H], 'camera_bounds': [0, BOUND, 0, 0], 'floor_y': FLOOR, 'layers': [], 'body_sources': [], 'body_scale': .5, 'body_pivot': [256, 440], 'body_screen_position': [430, 620], 'timing': {'constant_pass': '480 render frames at60fps;8seconds;five identical body inputs per drawing;12/sec;264px/s unvalidated', 'bounds_pass': '20sec eased camera sweep;held drawing0;not locomotion proof;mirror return diagnostic only'}, 'missing': ['near', 'foreground', 'modular terrain', 'accepted run', 'FX', 'native integration'], 'inspection': 'pending'}
    for key, path in FILES.items():
        meta['layers'].append({'id': key, 'source': path, 'sha256': hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), 'source_size': list(Image.open(ROOT / path).size), **SETTINGS[key], 'scroll_axis': 'x', 'valid_camera_bounds': [0, BOUND]})
    for p in BODY_PATHS:
        meta['body_sources'].append({'path': str(p.relative_to(ROOT)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()})
    meta['coverage'] = {'far_right_at_max': 1600 - .06 * BOUND, 'middle_right_at_max': 1952 - .25 * BOUND, 'middle_bottom': 620, 'far_opaque': LAYERS['far'].getchannel('A').getextrema() == (255, 255)}
    (OUT / 'metadata.json').write_text(json.dumps(meta, indent=2) + '\n')

if __name__ == '__main__': main()

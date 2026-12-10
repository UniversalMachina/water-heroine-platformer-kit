"""Rebuild the approved still from unchanged separate sources; no image generation."""
from pathlib import Path
import hashlib
import json
import math
from PIL import Image, ImageOps, ImageChops

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'previews'
OUT.mkdir(exist_ok=True)
ENV = ROOT / 'assets/environment'
layout = json.loads((ENV / 'layout.json').read_text())
canvas = Image.new('RGBA', (1280, 720), layout['background_fill'])
baseline = 620
sources = []
for name in ('far', 'middle', 'ground'):
    path = ENV / f'{name}.png'
    sources.append(path)
    raw = Image.open(path).convert('RGBA')
    size = tuple(layout['display_sizes'][name])
    tile = raw.resize(size, Image.Resampling.LANCZOS)
    period = size[0] * 2
    strip = Image.new('RGBA', (period * (math.ceil(1280 / period) + 2), size[1]))
    for n in range(strip.width // size[0]):
        strip.alpha_composite(ImageOps.mirror(tile) if n % 2 else tile, (n * size[0], 0))
    y = 0 if name == 'far' else baseline - size[1]
    if name == 'ground':
        y = baseline - layout['ground_visible_top_px'] * size[1] / raw.height
    sample = strip.transform(canvas.size, Image.Transform.AFFINE,
                             (1, 0, 0, 0, 1, -y), Image.Resampling.BICUBIC)
    canvas.alpha_composite(sample)

hero_path = ROOT / 'assets/heroine/heroine.png'
sources.append(hero_path)
hero_source = Image.open(hero_path)
assert hero_source.mode == 'RGBA'
alpha = hero_source.getchannel('A')
assert alpha.getextrema() == (0, 255)
solid = alpha.point(lambda value: 255 if value >= 128 else 0).getbbox()
crop = (max(0, solid[0]-2), max(0, solid[1]-2),
        min(hero_source.width, solid[2]+2), min(hero_source.height, solid[3]+2))
factor = 180 / (solid[3] - solid[1])
hero = hero_source.crop(crop)
size = (round(hero.width * factor), round(hero.height * factor))
hero = hero.resize(size, Image.Resampling.LANCZOS)
position = (round(430-size[0]/2), round(baseline-(solid[3]-crop[1])*factor))
overlay = Image.new('RGBA', canvas.size)
overlay.alpha_composite(hero, position)
result = Image.alpha_composite(canvas, overlay)
outside = overlay.getchannel('A').point(lambda value: 255 if value == 0 else 0)
diff = ImageChops.difference(result.convert('RGB'), canvas.convert('RGB'))
assert all(ImageChops.multiply(channel, outside).getbbox() is None for channel in diff.split())
canvas.save(OUT / 'background-only.png')
overlay.save(OUT / 'heroine-overlay.png')
result.convert('RGB').save(OUT / 'heroine-composed.png')
report = {
    'method': 'Deterministic alpha composition of separate PNG assets',
    'canvas': [1280,720], 'draw_order': ['far','middle','ground','heroine'],
    'sources': [{'path': p.relative_to(ROOT).as_posix(),
                 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources],
    'hero_source_crop_bounds': crop, 'hero_solid_alpha_bounds': solid,
    'hero_uniform_scale': factor, 'hero_display_size': size, 'hero_top_left': position,
    'baseline': baseline, 'outside_hero_pixels_unchanged': True,
    'source_hero_file_unchanged': True, 'hero_repainted_by_compositor': False,
    'animation': False, 'audio': False
}
(OUT / 'composition.json').write_text(json.dumps(report, indent=2) + '\n')
print('Rebuilt separate layers and verified unchanged background outside heroine alpha.')

#!/usr/bin/env python3
# Witcher Cover: обложка и иконка из картинки в patch/*.jpg
import os, sys, glob
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
COVER = sys.argv[2] if len(sys.argv) > 2 else None
cands = ([COVER] if COVER else []) + glob.glob('patch/*.jpg') + glob.glob('patch/*.jpeg') + glob.glob('patch/*.png')
cands = [c for c in cands if c and os.path.isfile(c)]
if not cands:
    print('cover: не найдена картинка в patch/ — пропускаю')
    sys.exit(0)
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
img = Image.open(cands[0]).convert('RGB')
W, H = img.size
RES = os.path.join(SRC, 'app/src/main/res')
sq = min(W, H)
top = max(0, int((H - sq) * 0.25))
ic = img.crop((0, top, sq, top + sq))
sizes = {'mipmap-mdpi': 48, 'mipmap-hdpi': 72, 'mipmap-xhdpi': 96,
         'mipmap-xxhdpi': 144, 'mipmap-xxxhdpi': 192}
for folder, size in sizes.items():
    d = os.path.join(RES, folder)
    os.makedirs(d, exist_ok=True)
    ic.resize((size, size), Image.LANCZOS).save(os.path.join(d, 'ic_launcher.png'))
    s = size * 4
    big = ic.resize((s, s), Image.LANCZOS)
    mask = Image.new('L', (s, s), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, s - 1, s - 1], fill=255)
    rnd = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    rnd.paste(big, (0, 0), mask)
    rnd.resize((size, size), Image.LANCZOS).save(os.path.join(d, 'ic_launcher_round.png'))
TW, TH = 1080, 1920
scale = max(TW / W, TH / H)
nw, nh = int(W * scale + 0.5), int(H * scale + 0.5)
bg = img.resize((nw, nh), Image.LANCZOS)
x0, y0 = (nw - TW) // 2, (nh - TH) // 2
bg = bg.crop((x0, y0, x0 + TW, y0 + TH))
bg = ImageEnhance.Brightness(bg).enhance(0.62)
bg = ImageEnhance.Contrast(bg).enhance(1.08)
ov = Image.new('L', (TW, TH), 0)
od = ImageDraw.Draw(ov)
for y in range(TH):
    t = y / TH
    od.line([(0, y), (TW, y)], fill=int(60 + 120 * t))
black = Image.new('RGB', (TW, TH), (6, 5, 4))
bg = Image.composite(black, bg, ov)
draw = os.path.join(RES, 'drawable')
os.makedirs(draw, exist_ok=True)
bg.save(os.path.join(draw, 'witcher_bg.png'))
print('cover: applied', cands[0])

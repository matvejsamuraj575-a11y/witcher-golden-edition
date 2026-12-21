  #!/usr/bin/env python3
# Witcher menu style: медальон-эмблема из обложки + затемнение фона
import glob, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
DRAW = os.path.join(SRC, 'app/src/main/res/drawable')
os.makedirs(DRAW, exist_ok=True)
img_path = None
for ext in ('*.jpg', '*.jpeg', '*.png'):
    hits = glob.glob(os.path.join('patch', ext))
    if hits:
        img_path = hits[0]
        break
if img_path is None:
    print('cover not found: медальон из фото пропущен, рисую классический')
    med = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
else:
    src = Image.open(img_path).convert('RGB')
    W, H = src.size
    sq = min(W, H)
    top = int((H - sq) * 0.25)
    left = (W - sq) // 2
    face = src.crop((left, top, left + sq, top + sq)).resize((512, 512))
    med = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
    glow = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([28, 28, 484, 484], fill=(255, 116, 20, 140))
    glow = glow.filter(ImageFilter.GaussianBlur(30))
    med = Image.alpha_composite(med, glow)
    mask = Image.new('L', (512, 512), 0)
    ImageDraw.Draw(mask).ellipse([52, 52, 460, 460], fill=255)
    med.paste(face, (0, 0), mask)
    d2 = ImageDraw.Draw(med)
    d2.ellipse([52, 52, 460, 460], outline=(201, 162, 75, 255), width=9)
    d2.ellipse([70, 70, 442, 442], outline=(120, 96, 44, 170), width=2)
    big = src.resize((1080, 1920))
    bg = ImageEnhance.Brightness(big).enhance(0.45)
    bg = ImageEnhance.Contrast(bg).enhance(1.12)
    shade = Image.new('L', (1080, 1920), 0)
    sd = ImageDraw.Draw(shade)
    for y in range(1920):
        t = y / 1920
        sd.line([(0, y), (1080, y)], fill=int(30 + 150 * t))
    dark = Image.new('RGB', (1080, 1920), (0, 0, 0))
    bg = Image.composite(dark, bg, shade)
    bg.save(os.path.join(DRAW, 'witcher_bg.png'))
    print('cover: medallion + darkened bg: OK')
med.save(os.path.join(DRAW, 'witcher_medallion_menu.png'))
print('Menu style assets: OK')

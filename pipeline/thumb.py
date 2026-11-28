"""Generic 1280x720 thumbnail.  WORK=<dir> python3 thumb.py "BIG LINE" "AMBER LINE 1" "AMBER LINE 2" "subtitle" out.png [map:Country1,Country2|us:State]"""
import os, sys
WORK = os.environ.get('WORK', os.getcwd()); PIPE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PIPE); sys.path.insert(0, WORK)
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R
from render import font, INK, AMBER, WHITE, TEAL
big, a1, a2, sub, out = sys.argv[1:6]
hl = sys.argv[6] if len(sys.argv) > 6 else ''
W, H = 1280, 720
yy, xx = np.mgrid[0:H, 0:W]
a = np.zeros((H, W, 3), np.float32) + np.array([11, 16, 32])
g = np.clip(1 - np.sqrt(((xx - 0.78 * W) / W) ** 2 + ((yy - 0.55 * H) / H) ** 2) * 1.6, 0, 1) ** 2
a += g[..., None] * np.array([40, 70, 150])
g2 = np.clip(1 - np.sqrt(((xx - 0.15 * W) / W) ** 2 + ((yy - 0.1 * H) / H) ** 2) * 1.8, 0, 1) ** 2
a += g2[..., None] * np.array([20, 90, 100])
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
if hl:
    kind, names = hl.split(':', 1)
    sel = {n.strip(): TEAL for n in names.split(',')}
    res = (R.draw_us(sel) if kind == 'us' else R.draw_map(sel)); hi = res[1]
    bb = hi.getbbox()
    if bb:
        fl = hi.crop(bb); sc = min(520 / fl.height, 600 / fl.width)
        fl = fl.resize((max(1, int(fl.width * sc)), max(1, int(fl.height * sc))), Image.LANCZOS)
        glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); glow.alpha_composite(fl, (W - fl.width - 40, (H - fl.height) // 2 + 30))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(25))); img.alpha_composite(glow)
def sh(xy, txt, f, fill, blur=8):
    s = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s).text((xy[0] + 5, xy[1] + 7), txt, font=f, fill=(0, 0, 0, 220))
    img.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(img).text(xy, txt, font=f, fill=fill)
d = ImageDraw.Draw(img)
f = font('bold', 30); t = getattr(R.script, 'BRAND', 'DEEP RECORD'); tw = d.textlength(t, font=f)
d.rounded_rectangle([50, 40, 50 + tw + 40, 94], radius=27, fill=AMBER); d.text((70, 47), t, font=f, fill=INK)
maxw = 1180 if not hl else 760
sh((44, 110), big, R.fit_font(big, 'black', 210, maxw), WHITE)
sh((50, 350), a1, R.fit_font(a1, 'black', 92, maxw), AMBER)
if a2: sh((52, 455), a2, R.fit_font(a2, 'black', 92, maxw), AMBER)
sh((54, 585), sub, R.fit_font(sub, 'semi', 40, 1170), (235, 238, 248), 6)
img.convert('RGB').save(out); print('thumb ok', os.path.getsize(out))

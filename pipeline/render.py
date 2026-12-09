import sys, os, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
WORK = os.environ.get('WORK', os.getcwd()); PIPE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WORK); sys.path.insert(1, PIPE)
try:
    import script
except ImportError:
    import types
    script = types.SimpleNamespace(TITLE='DEEP RECORD', CHAPTERS=['Intro'], B=[], SOURCES=[], TTS_FIX={})

W, H, FPS = 1920, 1080, 30
INK = (11, 16, 32)
AMBER = (245, 184, 65)
TEAL = (94, 234, 212)
CORAL = (255, 122, 107)
WHITE = (240, 242, 248)
DIM = (150, 158, 180)

F = '/usr/share/fonts/opentype/inter/'
def font(name, size):
    p = {'black': F + 'InterDisplay-Black.otf', 'dbold': F + 'InterDisplay-Bold.otf',
         'dsemi': F + 'InterDisplay-SemiBold.otf', 'bold': F + 'Inter-Bold.otf',
         'semi': F + 'Inter-SemiBold.otf', 'med': F + 'Inter-Medium.otf', 'reg': F + 'Inter-Regular.otf',
         'ital': '/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf',
         'math': '/usr/share/fonts/truetype/dejavu/DejaVuMathTeXGyre.ttf'}[name]
    return ImageFont.truetype(p, size)

GLYPHS = ['●', '■', '▶', '+', '·']
GLYPHS = getattr(script, 'GLYPHS', GLYPHS)

# ---------- background ----------
_bg_cache = {}
def background(ch):
    if ch in _bg_cache:
        return _bg_cache[ch]
    img = Image.new('RGB', (W, H), INK)
    # radial glow
    yy, xx = np.mgrid[0:H, 0:W]
    cx, cy = (0.72 if ch % 2 else 0.28) * W, 0.35 * H
    d = np.sqrt(((xx - cx) / W) ** 2 + ((yy - cy) / H) ** 2)
    glow = np.clip(1 - d * 1.6, 0, 1) ** 2
    arr = np.array(img, dtype=np.float32)
    tint = np.array([40, 52, 96], dtype=np.float32)
    arr += glow[..., None] * tint
    vig = np.clip(1 - (np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) - 0.35) * 1.2, 0.55, 1)
    arr *= vig[..., None]
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(lay)
    for x in range(0, W, 80):
        d2.line([(x, 0), (x, H)], fill=(255, 255, 255, 9))
    for y in range(0, H, 80):
        d2.line([(0, y), (W, y)], fill=(255, 255, 255, 9))
    rnd = random.Random(ch * 7 + 3)
    for _ in range(9):
        g = rnd.choice(GLYPHS)
        f = font('math', rnd.randint(22, 34))
        d2.text((rnd.randint(-40, W - 100), rnd.randint(60, H - 160)), g, font=f, fill=(255, 255, 255, rnd.randint(10, 20)))
    img = img.convert('RGBA')
    # header (drawn on overlay so alpha blends)
    d3 = ImageDraw.Draw(lay)
    name = script.CHAPTERS[ch].upper()
    label = (getattr(script, 'INTRO_LABEL', 'INTRO') if ch == 0 else f"{getattr(script, 'CH_LABEL', 'CH')} {ch:02d}  ·  {name}")
    d3.ellipse([70, 62, 86, 78], fill=AMBER)
    d3.text((102, 54), label, font=font('semi', 26), fill=(220, 224, 236))
    t = script.TITLE
    f = font('semi', 24)
    tw = d3.textlength(t, font=f)
    d3.text((W - 70 - tw, 56), t, font=f, fill=(255, 255, 255, 110))
    # chapter bar
    n = len(script.CHAPTERS)
    x0, x1, y = 70, W - 70, 1028
    seg = (x1 - x0 - (n - 1) * 8) / n
    for i in range(n):
        a = x0 + i * (seg + 8)
        col = (255, 255, 255, 110) if i < ch else (255, 255, 255, 34)
        if i == ch:
            col = (255, 255, 255, 34)
        d3.rounded_rectangle([a, y, a + seg, y + 5], radius=2, fill=col)
    img = Image.alpha_composite(img, lay)
    out = np.array(img.convert('RGB'))
    _bg_cache[ch] = (out, (x0 + ch * (seg + 8), seg, y))
    return _bg_cache[ch]

_hdr_cache = {}
def header_layer(ch):
    """Only the header line + chapter bar (RGBA float), drawn on top of photo/clip backgrounds."""
    if ch in _hdr_cache:
        return _hdr_cache[ch]
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d3 = ImageDraw.Draw(lay)
    name = script.CHAPTERS[ch].upper()
    label = (getattr(script, 'INTRO_LABEL', 'INTRO') if ch == 0 else f"{getattr(script, 'CH_LABEL', 'CH')} {ch:02d}  ·  {name}")
    d3.ellipse([70, 62, 86, 78], fill=AMBER)
    d3.text((102, 54), label, font=font('semi', 26), fill=(220, 224, 236), stroke_width=2, stroke_fill=(0, 0, 0, 120))
    f = font('semi', 24); tw = d3.textlength(script.TITLE, font=f)
    d3.text((W - 70 - tw, 56), script.TITLE, font=f, fill=(255, 255, 255, 150), stroke_width=2, stroke_fill=(0, 0, 0, 100))
    n = len(script.CHAPTERS); x0, x1, y = 70, W - 70, 1028
    seg = (x1 - x0 - (n - 1) * 8) / n
    for i in range(n):
        col = (255, 255, 255, 130) if i < ch else (255, 255, 255, 60)
        d3.rounded_rectangle([x0 + i * (seg + 8), y, x0 + i * (seg + 8) + seg, y + 5], radius=2, fill=col)
    _hdr_cache[ch] = El(lay, 0, 0, -1.0, rise=0)
    return _hdr_cache[ch]

# ---------- text helpers ----------
def wrap(text, f, maxw, draw):
    lines = []
    for para in text.split('\n'):
        words, cur = para.split(), ''
        for w_ in words:
            t = (cur + ' ' + w_).strip()
            if draw.textlength(t, font=f) <= maxw:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w_
        lines.append(cur)
    return lines

_scratch = ImageDraw.Draw(Image.new('RGB', (10, 10)))

class El:
    """An RGBA element with position, appearing at time `at`."""
    def __init__(self, img, x, y, at=0.0, rise=28):
        self.arr = np.array(img).astype(np.float32)
        self.x, self.y, self.at, self.rise = int(x), int(y), at, rise

def text_el(txt, f, color, x, y, at, maxw=None, spacing=1.18, align='left', anchor_w=None, balance=False):
    lines = wrap(txt, f, maxw, _scratch) if maxw else txt.split('\n')
    if maxw and balance and len(lines) > 1:
        n0, mw = len(lines), maxw
        while mw > 300 and len(wrap(txt, f, mw - 20, _scratch)) == n0:
            mw -= 20
        lines = wrap(txt, f, mw, _scratch)
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * spacing)
    widths = [_scratch.textlength(l, font=f) for l in lines]
    bw = int(max(widths) + 8)
    bh = lh * len(lines) + desc
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        lx = (bw - widths[i]) / 2 if align == 'center' else 0
        d.text((lx, i * lh), l, font=f, fill=color)
    if align == 'center':
        x = x - bw / 2
    return El(im, x, y, at), bh

def rect_el(x, y, w, h, color, at, radius=0):
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=color)
    return El(im, x, y, at, rise=0)

def fit_font(txt, name, start, maxw):
    s = start
    while s > 40:
        f = font(name, s)
        if _scratch.textlength(txt, font=f) <= maxw:
            return f
        s -= 6
    return font(name, s)


# ---------- world map ----------
import json as _json
_GEO = None
MX, MY, MW, MH = 110, 150, 1700, 740
LAT0, LAT1 = 84, -58
LABEL = {"United States of America": "USA", "Russia": "RUSSIA", "China": "CHINA", "Ukraine": "UKRAINE", "Iran": "IRAN",
         "Venezuela": "VENEZUELA", "Greenland": "GREENLAND", "Taiwan": "TAIWAN", "Denmark": "DENMARK"}
def _proj(lon, lat):
    return ((lon + 180) / 360 * MW, (LAT0 - lat) / (LAT0 - LAT1) * MH)
def _polys(geom):
    if geom['type'] == 'Polygon':
        return [geom['coordinates']]
    if geom['type'] == 'MultiPolygon':
        return geom['coordinates']
    return []
def draw_map(hl):
    global _GEO
    if _GEO is None:
        _GEO = _json.load(open(PIPE + '/mapdata/countries.geojson'))['features']
    S = 2
    base = Image.new('RGBA', (MW * S, MH * S), (0, 0, 0, 0)); hi = Image.new('RGBA', (MW * S, MH * S), (0, 0, 0, 0))
    db, dh = ImageDraw.Draw(base), ImageDraw.Draw(hi)
    labels = []
    for f in _GEO:
        name = f['properties'].get('name')
        if name == 'Antarctica':
            continue
        col = hl.get(name)
        best = None
        for poly in _polys(f['geometry']):
            pts = poly[0]
            lons = [p[0] for p in pts]
            if max(lons) - min(lons) > 180:
                pts = [((x + 360) if x < 0 else x, y) for x, y in pts]
            ring = [(_proj(x, y)[0] * S, _proj(x, y)[1] * S) for x, y in pts]
            if len(ring) < 3:
                continue
            xs = [p[0] for p in ring]
            db.polygon(ring, fill=(255, 255, 255, 30), outline=(11, 16, 32, 255))
            if col:
                dh.polygon(ring, fill=col + (235,), outline=(11, 16, 32, 255))
                area = (max(xs) - min(xs)) * (max(p[1] for p in ring) - min(p[1] for p in ring))
                if best is None or area > best[0]:
                    best = (area, (min(xs) + max(xs)) / 2, (min(p[1] for p in ring) + max(p[1] for p in ring)) / 2)
        if col and best and name in LABEL and len(hl) <= 4:
            labels.append((LABEL[name], MX + best[1] / S, MY + best[2] / S - 18))
    base = base.resize((MW, MH), Image.LANCZOS); hi = hi.resize((MW, MH), Image.LANCZOS)
    return base, hi, labels

UX, UY, UW, UH = 360, 150, 1200, 740
def draw_us(hl):
    feats = _json.load(open(PIPE + '/mapdata/states.geojson'))['features']
    lon0, lon1, lat0, lat1 = -125.0, -66.5, 49.6, 24.3
    S = 2
    base = Image.new('RGBA', (UW * S, UH * S), (0, 0, 0, 0)); hi = Image.new('RGBA', (UW * S, UH * S), (0, 0, 0, 0))
    db, dh = ImageDraw.Draw(base), ImageDraw.Draw(hi)
    import math
    k = math.cos(math.radians(37))
    sx = UW * S / ((lon1 - lon0) * k); sy = UH * S / (lat0 - lat1)
    sc = min(sx, sy)
    ox = (UW * S - (lon1 - lon0) * k * sc) / 2; oy = (UH * S - (lat0 - lat1) * sc) / 2
    for f in feats:
        name = f['properties'].get('name')
        if name in ('Alaska', 'Hawaii', 'Puerto Rico', 'Guam', 'American Samoa', 'Commonwealth of the Northern Mariana Islands', 'United States Virgin Islands'):
            continue
        col = hl.get(name)
        for poly in _polys(f['geometry']):
            ring = [(ox + (x - lon0) * k * sc, oy + (lat0 - y) * sc) for x, y in poly[0]]
            if len(ring) < 3:
                continue
            db.polygon(ring, fill=(255, 255, 255, 30), outline=(11, 16, 32, 255))
            if col:
                dh.polygon(ring, fill=col + (240,), outline=(11, 16, 32, 255))
    return base.resize((UW, UH), Image.LANCZOS), hi.resize((UW, UH), Image.LANCZOS)

# ---------- layouts ----------
def layout(v, dur, say=None):
    k = v['k']
    E = []
    if k in ('bars', 'line', 'pie', 'compare'):
        import charts
        return charts.layout(v, dur, say)
    spread0 = lambda i, n: 0.5 + i * min(3.2, (dur * 0.55) / max(n, 1))
    _sync = {}
    if say and k in ('facts', 'timeline', 'table'):
        import charts
        texts = v['items'] if k == 'facts' else [f'{a} {b}' for a, b, *_ in (v['pts'] if k == 'timeline' else v['rows'])]
        _sync = dict(enumerate(charts.synced(texts, say, spread0, dur)))
    spread = lambda i, n: _sync.get(i, spread0(i, n))
    if k == 'cover':
        f = fit_font(v['title'], 'black', 150, 1700)
        el, h = text_el(v['title'], f, WHITE, W / 2, 380, 0.3, align='center')
        E.append(el)
        E.append(rect_el(W / 2 - 90, 380 + h + 30, 180, 6, AMBER + (255,), 0.7, radius=3))
        el, _ = text_el(v['sub'], font('reg', 44), (205, 210, 228), W / 2, 380 + h + 80, 1.0, align='center', spacing=1.35)
        E.append(el)
    elif k == 'chapter':
        el, _ = text_el(v['n'], font('black', 300), AMBER, 150, 250, 0.2)
        E.append(el)
        E.append(rect_el(150, 610, 140, 6, AMBER + (255,), 0.5, radius=3))
        el, _ = text_el(v['title'], font('dbold', 96), WHITE, 150, 650, 0.6, spacing=1.12)
        E.append(el)
    elif k == 'big':
        f = fit_font(v['big'], 'black', 340, 1650)
        el, h = text_el(v['big'], f, AMBER, W / 2, 300, 0.25, align='center')
        E.append(el)
        el, _ = text_el(v['cap'], font('med', 52), WHITE, W / 2, 300 + h + 30, 0.9, align='center', maxw=1500)
        E.append(el)
    elif k == 'quote':
        el, _ = text_el('“', font('ital', 300), AMBER, 150, 120, 0.2)
        E.append(el)
        el, h = text_el(v['q'], font('ital', 92), WHITE, 210, 300, 0.4, maxw=1500, spacing=1.12, balance=True)
        E.append(el)
        y = 300 + h + 50
        E.append(rect_el(214, y + 18, 60, 4, AMBER + (255,), 1.0))
        el, _ = text_el(v['who'], font('semi', 40), WHITE, 300, y, 1.0)
        E.append(el)
        el, _ = text_el(v['where'], font('reg', 30), DIM, 300, y + 56, 1.2)
        E.append(el)
    elif k == 'facts':
        acc = CORAL if v.get('warn') else AMBER
        el, h = text_el(v['h'], font('dbold', 76), WHITE, 150, 170, 0.15, maxw=1620)
        E.append(el)
        E.append(rect_el(150, 170 + h + 14, 120, 6, acc + (255,), 0.35, radius=3))
        y = 170 + h + 75
        n = len(v['items'])
        fs = 48 if n <= 4 else 42
        f = font('med', fs)
        for i, it in enumerate(v['items']):
            at = spread(i, n)
            E.append(rect_el(156, y + fs * 0.42, 18, 18, acc + (255,), at, radius=4))
            el, hh = text_el(it, f, (232, 236, 246), 205, y, at, maxw=1520, spacing=1.2)
            E.append(el)
            y += hh + 34
        off = max(0, (1000 - y) // 2 - 40)
        for e in E:
            e.y += off
    elif k == 'timeline':
        el, h = text_el(v['h'], font('dbold', 72), WHITE, 150, 170, 0.15)
        E.append(el)
        pts = v['pts']
        n = len(pts)
        x0, x1, ly = 220, W - 220, 600
        E.append(rect_el(x0 - 60, ly - 2, x1 - x0 + 120, 4, (255, 255, 255, 70), 0.3))
        step = (x1 - x0) / (n - 1)
        for i, (a, b) in enumerate(pts):
            at = spread(i, n)
            cx = x0 + i * step
            E.append(rect_el(cx - 14, ly - 14, 28, 28, AMBER + (255,), at, radius=14))
            el, hh = text_el(a, font('black', 60), AMBER, cx, ly - 110, at, align='center')
            E.append(el)
            el, _ = text_el(b, font('med', 32), (225, 230, 242), cx, ly + 40, at + 0.1, align='center', maxw=300, spacing=1.2)
            E.append(el)
    elif k == 'split':
        for j, (side, col) in enumerate([(v['left'], TEAL), (v['right'], CORAL)]):
            x = 150 + j * 830
            at = 0.3 + j * min(4, dur * 0.35)
            E.append(rect_el(x, 200, 790, 700, (255, 255, 255, 14), at, radius=24))
            E.append(rect_el(x, 200, 790, 8, col + (255,), at, radius=4))
            el, _ = text_el(side[0], font('dbold', 80), col, x + 60, 260, at)
            E.append(el)
            y = 420
            for i, it in enumerate(side[1]):
                el, hh = text_el('·  ' + it, font('med', 46), WHITE, x + 60, y, at + 0.4 + i * 0.35, maxw=680)
                E.append(el)
                y += hh + 40
    elif k == 'table':
        el, h = text_el(v['h'], font('dbold', 68), WHITE, 150, 140, 0.15)
        E.append(el)
        y = 250
        n = len(v['rows'])
        for i, (a, b, s) in enumerate(v['rows']):
            at = spread(i, n)
            col = TEAL if s == 'ok' else CORAL
            E.append(rect_el(150, y, 1620, 84, (255, 255, 255, 12), at, radius=14))
            E.append(rect_el(150, y, 8, 84, col + (255,), at))
            el, _ = text_el(a, font('semi', 36), WHITE, 190, y + 19, at)
            E.append(el)
            el, _ = text_el(b, font('reg', 32), (210, 216, 232), 820, y + 22, at)
            E.append(el)
            tag = 'SETTLED' if s == 'ok' else 'OPEN'
            E.append(rect_el(1580, y + 22, 160, 40, col + (40,), at, radius=20))
            el, _ = text_el(tag, font('bold', 24), col, 1660, y + 28, at, align='center')
            E.append(el)
            y += 96
    elif k == 'map':
        base_im, hl_im, labels = draw_map(v['hl'])
        E.append(El(base_im, MX, MY, 0.1, rise=0))
        E.append(El(hl_im, MX, MY, 0.7, rise=0))
        for j, (name, lx, ly) in enumerate(labels):
            el, _ = text_el(getattr(script, 'MAP_NAMES', {}).get(name, name), font('bold', 30), WHITE, lx, ly, 1.0 + 0.2 * j, align='center')
            E.append(el)
        el, _ = text_el(v['cap'], font('med', 40), WHITE, W / 2, 925, 0.5, align='center', maxw=1700)
        E.append(el)
    elif k == 'three':
        for j, (name, col, txt) in enumerate(v['cols']):
            x = 150 + j * 553
            at = 0.3 + j * min(2.5, dur * 0.25)
            E.append(rect_el(x, 230, 513, 640, (255, 255, 255, 14), at, radius=24))
            E.append(rect_el(x, 230, 513, 10, col + (255,), at, radius=4))
            f = fit_font(name, 'dbold', 64, 440)
            el, _ = text_el(name, f, col, x + 40, 290, at)
            E.append(el)
            el, _ = text_el(txt, font('med', 42), (232, 236, 246), x + 40, 420, at + 0.3, maxw=430, spacing=1.3)
            E.append(el)
    elif k == 'usmap':
        base_im, hi_im = draw_us(v['hl'])
        E.append(El(base_im, UX, UY, 0.1, rise=0))
        E.append(El(hi_im, UX, UY, 0.7, rise=0))
        el, _ = text_el(v['cap'], font('med', 40), WHITE, W / 2, 925, 0.5, align='center', maxw=1700)
        E.append(el)
    elif k == 'photo':
        # the photo/clip is the star: short label box bottom-left (above the credit + chapter bar)
        f = font('bold', 46)
        _, h = text_el(v.get('cap', ''), f, WHITE, 0, 0, 0, maxw=1100, spacing=1.15)
        y = 960 - h
        el, h = text_el(v.get('cap', ''), f, WHITE, 120, y, 0.4, maxw=1100, spacing=1.15)
        E.append(rect_el(90, y - 22, min(1200, el.arr.shape[1] + 70), h + 40, (8, 10, 20, 200), 0.3, radius=16))
        E.append(rect_el(90, y - 22, 9, h + 40, AMBER + (255,), 0.3, radius=3)); E.append(el)
    elif k == 'sources':
        el, h = text_el('Sources', font('dbold', 72), WHITE, 150, 130, 0.15)
        E.append(el)
        y = 240
        for i, s in enumerate(script.SOURCES):
            el, hh = text_el(s, font('reg', 28), (215, 220, 236), 150, y, 0.3 + i * 0.12, maxw=1620)
            E.append(el)
            y += hh + 6
        note = getattr(script, 'SOURCES_NOTE', '')
        if note:
            el, _ = text_el(note, font('med', 26), AMBER, 150, 950, 1.5, maxw=1620)
            E.append(el)
    return E

def ease(t):
    t = min(max(t, 0), 1)
    return 1 - (1 - t) ** 3

def compose(base, E, t, out_alpha=1.0):
    fr = base.astype(np.float32)
    for e in E:
        gr = getattr(e, 'grow', None)
        p = (1.0 if t >= e.at else 0.0) if gr else ease((t - e.at) / 0.55)
        if p <= 0:
            continue
        a = e.arr[..., 3:4] / 255.0 * p * out_alpha
        if gr:
            import charts
            m = charts.reveal(e, t)
            if m is not None:
                a = a * m
        y = e.y + int(round((1 - p) * e.rise))
        h, w = e.arr.shape[:2]
        y0, y1, x0, x1 = max(y, 0), min(y + h, H), max(e.x, 0), min(e.x + w, W)
        if y1 <= y0 or x1 <= x0:
            continue
        sub = e.arr[y0 - y:y1 - y, x0 - e.x:x1 - e.x]
        aa = a[y0 - y:y1 - y, x0 - e.x:x1 - e.x]
        fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - aa) + sub[..., :3] * aa
    return fr.astype(np.uint8)

def flatten(E, t):
    """Elements at time t as one premultiplied layer (color, alpha) -> fast per-frame blend over moving media."""
    C = np.zeros((H, W, 3), np.float32); A = np.zeros((H, W, 1), np.float32)
    for e in E:
        gr = getattr(e, 'grow', None)
        p = (1.0 if t >= e.at else 0.0) if gr else ease((t - e.at) / 0.55)
        if p <= 0:
            continue
        y = e.y + int(round((1 - p) * e.rise)); h, w = e.arr.shape[:2]
        y0, y1, x0, x1 = max(y, 0), min(y + h, H), max(e.x, 0), min(e.x + w, W)
        if y1 <= y0 or x1 <= x0:
            continue
        sub = e.arr[y0 - y:y1 - y, x0 - e.x:x1 - e.x]
        a = sub[..., 3:4] / 255.0 * p
        if gr:
            import charts
            m = charts.reveal(e, t)
            if m is not None:
                a = a * m[y0 - y:y1 - y, x0 - e.x:x1 - e.x]
        C[y0:y1, x0:x1] = C[y0:y1, x0:x1] * (1 - a) + sub[..., :3] * a
        A[y0:y1, x0:x1] = A[y0:y1, x0:x1] * (1 - a) + a
    return C, A

def load_media(i, v):
    import media as M
    path = M.resolve(WORK, v)
    if not path:
        return None
    try:
        return M.Media(path, W, H, 0.9 if v['k'] == 'photo' else (0.24 if v['k'] in ('bars', 'line', 'pie', 'compare') else 0.4), 'doc', i)
    except Exception as ex:
        print(f'WARNING: photo/clip {path!r} not usable ({ex}); beat {i} uses the graphic background', flush=True)
        return None

def render_beat(i, b, dur, out, sample_times=None, cofs=0.0, clen=None):
    base, (bx, bw, by) = background(b['ch'])
    import charts
    E = layout(b['v'], dur, charts.words_from_text(b.get('t', ''), dur))
    med = load_media(i, b['v'])
    if med is not None:
        ov = [header_layer(b['ch'])]           # header + credit never fade: blended into the background
        if med.credit:
            cr = Image.new('RGBA', (900, 40), (0, 0, 0, 0)); dc = ImageDraw.Draw(cr)
            tw = dc.textlength(med.credit, font=font('reg', 22))
            dc.text((900 - tw, 6), med.credit, font=font('reg', 22), fill=(225, 228, 238, 190), stroke_width=2, stroke_fill=(0, 0, 0, 140))
            ov.append(El(cr, W - 70 - 900, 982, -1.0, rise=0))
        return render_media_beat(i, b, dur, out, med, E, flatten(ov, 1.0), (bx, bw, by), sample_times, cofs, clen)
    nf = int(round(dur * FPS))
    settle = max(e.at + getattr(e, 'gdur', 0) for e in E) + 0.6
    fade = 0.3
    if sample_times is not None:
        for st in sample_times:
            f = compose(base, E, st)
            Image.fromarray(f).save(out.replace('.mp4', f'_{st:.1f}.png'))
        return
    tmp = out[:-4] + '.part.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-g', '60', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    full = None
    for fi in range(nf):
        t = fi / FPS
        tl = dur - t
        if t < settle:
            fr = compose(base, E, t)
        elif tl < fade and b['v']['k'] not in ('chapter',):
            fr = compose(base, E, t, out_alpha=max(tl / fade, 0))
        else:
            if full is None:
                full = compose(base, E, settle + 1)
            fr = full.copy()
        # progress within chapter segment
        frac = min(1.0, (cofs + (fi + 1) / FPS) / clen) if clen else (fi + 1) / nf
        fr[by:by + 5, int(bx):int(bx + bw * frac)] = AMBER
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    else:
        raise SystemExit(f'ffmpeg failed on beat {i}')

def render_media_beat(i, b, dur, out, med, E, ov, bar, sample_times, cofs, clen):
    bx, bw, by = bar
    nf = int(round(dur * FPS))
    settle = max([e.at + getattr(e, 'gdur', 0) for e in E] + [0]) + 0.6
    oC, oA = ov
    bgf = lambda t: med.frame(t, dur) * (1 - oA) + oC
    fade = 0.3
    if sample_times is not None:
        for st in sample_times:
            Image.fromarray(compose(bgf(st), E, st)).save(out.replace('.mp4', f'_{st:.1f}.png'))
        med.close(); return
    tmp = out[:-4] + '.part.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-g', '60', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    still = None
    for fi in range(nf):
        t = fi / FPS
        tl = dur - t
        bg = bgf(t)
        if t < settle:
            fr = compose(bg, E, t)
        elif tl < fade and b['v']['k'] not in ('chapter',):
            fr = compose(bg, E, t, out_alpha=max(tl / fade, 0))
        else:
            if still is None:
                still = flatten(E, settle + 1)
            C, A = still
            fr = np.clip(bg * (1 - A) + C, 0, 255).astype(np.uint8)
        frac = min(1.0, (cofs + (fi + 1) / FPS) / clen) if clen else (fi + 1) / nf
        fr[by:by + 5, int(bx):int(bx + bw * frac)] = AMBER
        p.stdin.write(fr.tobytes())
    p.stdin.close(); med.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    else:
        raise SystemExit(f'ffmpeg failed on beat {i}')

if __name__ == '__main__':
    mode = sys.argv[1]
    os.makedirs(WORK + '/video', exist_ok=True)
    if mode == 'sample':
        for i in map(int, sys.argv[2].split(',')):
            render_beat(i, script.B[i], 20, f'{WORK}/video/s{i:03d}.mp4', sample_times=[30])
    else:
        import soundfile as sf
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        D = []
        for i, b in enumerate(script.B):
            pad = 1.1 if b['v']['k'] == 'chapter' else 0.7
            p_ = f'{WORK}/audio/b{i:03d}.wav'
            D.append(round((sf.info(p_).duration + pad + 0.3) * FPS) / FPS if os.path.exists(p_) else None)
        ready = {c: all(D[i] is not None for i, b in enumerate(script.B) if b['ch'] == c) for c in set(b['ch'] for b in script.B)}
        D = [d if d is not None else 0.0 for d in D]
        clen, cofs, acc = {}, [], {}
        for i, b in enumerate(script.B):
            cofs.append(acc.get(b['ch'], 0.0)); acc[b['ch']] = acc.get(b['ch'], 0.0) + D[i]
        for i in range(lo, hi):
            b = script.B[i]
            dur = D[i]
            out = f'{WORK}/video/b{i:03d}.mp4'
            if not ready[b['ch']]:
                continue
            if not os.path.exists(out):
                render_beat(i, b, dur, out, cofs=cofs[i], clen=acc[b['ch']])
                print('done', i, flush=True)

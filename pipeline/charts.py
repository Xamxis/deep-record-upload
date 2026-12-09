"""Animated charts + speech-synced labels for Shorts (1080x1920) and docs (1920x1080). Added 2026-12-09.

Beat kinds (same dict style as the other beats; every kind takes optional img=/vid= as a dark background,
an optional `note` = one short "what this means" line shown at the bottom, and `src` = small source line):

  bars    dict(k="bars", h="Heading", items=[("Label", 3.5, "$3.5T", "pic"), ...], hl=0, note="...", src="...")
          horizontal bars that grow from the left; value appears at the bar end; hl = index drawn in amber
          (others white), no hl = all amber. 4th tuple element (optional) = photo name in <job>/img/
          shown as a round face/logo next to the bar. Max 6 items (Short: max 4).
  line    dict(k="line", h="Heading", pts=[("2020", 1.2), ("2026", 2.05, "2.05 °C"), ...], mark=[-1], note=..., src=...)
          line + area that draws itself left to right; first/last point and the `mark` indices get a dot + value
          (3rd tuple element = display text). 3–12 points.
  pie     dict(k="pie", h="Heading", parts=[("Given away", 99, "99%"), ("Family", 1, "1%")], center="99%", note=..., src=...)
          donut that fills clockwise from 12 o'clock; legend items appear one by one. 2–5 parts.
  compare dict(k="compare", h="Heading", a=("Nvidia", 4.4, "$4.4T", "pic"), b=("Germany's DAX", 2.3, "$2.3T", "pic"),
               cap="Nvidia alone is worth ~2x the DAX", note=..., src=...)
          two circles whose AREAS match the values (honest size comparison), each optionally filled with a photo.

Animation: elements may carry .grow ('x' left→right, 'y' bottom→top, 'angle' clockwise, 'radial' from the centre)
and .gdur (seconds); render.compose/flatten reveal them instead of fading.

Speech sync ("Bezug zum Sprecher"): every label/item/bar appears when its keyword is spoken. `say` is a list of
(word, time) pairs for the beat (Shorts: exact from the caption timing; docs: estimated from the beat's text).
cue(text, say, default) finds the first number or meaningful word of `text` in the narration.
"""
import os, re, math
import numpy as np
from PIL import Image, ImageDraw
import render as R
from render import font, text_el, rect_el, El, AMBER, TEAL, CORAL, WHITE, DIM

PAL = [AMBER, TEAL, CORAL, (147, 197, 253), (196, 181, 253), (134, 239, 172)]
STOP = set('the a an and or of to in on for with from at by is are was were be been this that these those it its '
           'his her their our your about into than then over after before just only also more most much very new now '
           'what which who whom whose when where why how will would could should can may might must one'.split())


# ---------------- speech sync ----------------
def _norm(w):
    w = w.lower().replace('’', "'")
    w = re.sub(r"[^\w$%.,'°-]", '', w)
    w = w.strip(".,'-")
    if re.search(r'\d', w):
        w = w.replace(',', '')
    return w


def words_from_caps(caps, t0):
    """Shorts: caption chunks [(text, start, end)] -> [(word, time relative to t0)]."""
    out = []
    for c, s, e in caps:
        ws = c.split(); tot = sum(len(x) + 1 for x in ws) or 1; t = s
        for x in ws:
            out.append((_norm(x), t - t0)); t += (e - s) * (len(x) + 1) / tot
    return out


def words_from_text(text, dur, lead=0.35, tail=0.75):
    """Docs: estimate word times from the beat's narration (speech spread evenly by characters)."""
    ws = (text or '').split()
    if not ws:
        return []
    span = max(0.5, dur - lead - tail); tot = sum(len(x) + 1 for x in ws); t = lead; out = []
    for x in ws:
        out.append((_norm(x), t)); t += span * (len(x) + 1) / tot
    return out


def _keys(text):
    toks = [_norm(x) for x in str(text).split()]
    toks = [t for t in toks if t]
    nums = [t for t in toks if re.search(r'\d', t)]
    numcore = [re.sub(r'[^\d.]', '', t).strip('.') for t in nums]
    words = [t for t in toks if not re.search(r'\d', t) and len(t) >= 4 and t not in STOP]
    return [n for n in numcore if n] + words


def cue(text, say, default, lo=0.0, hi=None):
    """Time when `text`'s keyword is spoken (0.15 s early), else `default`."""
    if not say:
        return default
    for k in _keys(text):
        for w, t in say:
            wc = re.sub(r'[^\d.]', '', w).strip('.') if re.search(r'\d', k) else w
            if wc == k or (len(k) >= 5 and not re.search(r'\d', k) and wc.startswith(k[:5])):
                t = max(lo, t - 0.15)
                return min(t, hi) if hi is not None else t
    return default


def synced(texts, say, spread, dur):
    """Appear times for a list of labels: keyword cue if found, else the old spread; never earlier than the previous."""
    out, prev = [], 0.0
    for i, tx in enumerate(texts):
        t = cue(tx, say, spread(i, len(texts)), hi=max(0.3, dur - 1.0))
        t = max(t, prev); out.append(t); prev = t
    return out


# ---------------- helpers ----------------
def grow(el, mode, gdur):
    el.grow, el.gdur = mode, gdur
    return el


def _portrait():
    return R.H > R.W


def _img_dir():
    return os.path.join(os.environ.get('WORK', os.getcwd()), 'img')


def _pic(name, d):
    """Round photo (face/logo) of diameter d from <job>/img/<name>.(jpg|png), or None."""
    if not name:
        return None
    for e in ('', '.jpg', '.jpeg', '.png'):
        p = os.path.join(_img_dir(), name + e) if not os.path.isabs(name) else name + e
        if os.path.isfile(p):
            try:
                im = Image.open(p).convert('RGB')
            except Exception:
                return None
            s = min(im.size); im = im.crop(((im.width - s) // 2, max(0, (im.height - s) // 3), (im.width - s) // 2 + s,
                                           max(0, (im.height - s) // 3) + s)).resize((d, d), Image.LANCZOS)
            m = Image.new('L', (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255)
            out = Image.new('RGBA', (d, d), (0, 0, 0, 0)); out.paste(im, (0, 0), m)
            ImageDraw.Draw(out).ellipse([1, 1, d - 2, d - 2], outline=WHITE + (230,), width=max(3, d // 30))
            return out
    return None


def _fmt(v):
    a = abs(v)
    if a >= 1e12: return f'{v / 1e12:.1f}T'.replace('.0T', 'T')
    if a >= 1e9: return f'{v / 1e9:.1f}B'.replace('.0B', 'B')
    if a >= 1e6: return f'{v / 1e6:.1f}M'.replace('.0M', 'M')
    if a >= 1e4: return f'{v:,.0f}'
    return f'{v:g}'


def _heading(E, v, say):
    P = _portrait()
    x, y, size, maxw = (70, 400, 78, 940) if P else (150, 150, 72, 1620)
    el, h = text_el(v.get('h', ''), font('dbold', size), WHITE, x, y, 0.1, maxw=maxw, balance=True)
    E.append(el)
    acc = CORAL if v.get('warn') else AMBER
    E.append(rect_el(x, y + h + 14, 120, 7 if P else 6, acc + (255,), 0.3, radius=3))
    return y + h + (70 if P else 60)


def _footer(E, v, say, dur):
    """note (explanation, synced) + src line. Returns the top y of the footer area."""
    P = _portrait()
    bottom = 1250 if P else 960          # Shorts: above the captions (y 1330); docs: above credit/chapter bar
    if v.get('src'):
        el, h = text_el('Source: ' + v['src'], font('reg', 28 if P else 24), DIM, 70 if P else 150, bottom - (34 if P else 30), 0.6)
        E.append(el); bottom -= (48 if P else 40)
    if v.get('note'):
        f = font('semi', 46 if P else 40)
        maxw = 860 if P else 1500
        _, h = text_el(v['note'], f, WHITE, 0, 0, 0, maxw=maxw, spacing=1.15, balance=True)
        y = bottom - h - 24
        at = cue(v['note'], say, max(0.8, dur * 0.55), lo=max(0.6, dur * 0.45), hi=max(0.6, dur - 1.2))
        x = 70 if P else 150
        box = rect_el(x - 10, y - 18, (940 if P else 1620) + 20, h + 40, (8, 10, 20, 215), at, radius=16)
        bar = rect_el(x - 10, y - 18, 9, h + 40, TEAL + (255,), at, radius=3)
        el, _ = text_el(v['note'], f, WHITE, x + 22, y, at, maxw=maxw, spacing=1.15, balance=True)
        for e in (box, bar, el):
            e.note = True; E.append(e)
        bottom = y - 30
    return bottom


# ---------------- chart kinds ----------------
def bars(v, dur, say):
    P = _portrait(); E = []
    top = _heading(E, v, say)
    items = v['items'][:4 if P else 6]
    bottom = _footer(E, v, say, dur)
    n = len(items); hl = v.get('hl')
    x0 = 70 if P else 150
    full = 940 if P else 1620
    row = min((bottom - top) / max(n, 1), 230 if P else 150)
    pd = int(row * 0.62) if any(len(it) > 3 and it[3] for it in items) else 0
    bx = x0 + (pd + 24 if pd else 0)
    lx = bx
    if not P:
        bx += 440                               # label column
    maxbar = full - (bx - x0) - (230 if P else 260)
    vmax = max(abs(it[1]) for it in items) or 1
    spread = lambda i, k: 0.5 + i * min(1.6, dur * 0.5 / max(k, 1))
    ts = synced([f"{it[0]} {it[2] if len(it) > 2 else ''}" for it in items], say, spread, dur)
    lf, vf = font('semi', 44 if P else 38), font('black', 60 if P else 52)
    bh = int(min(row * (0.30 if P else 0.42), 56 if P else 52))
    for i, it in enumerate(items):
        lab, val = it[0], it[1]
        disp = it[2] if len(it) > 2 and it[2] else _fmt(val)
        y = top + i * row
        col = (AMBER if (hl is None or i == hl) else (205, 210, 225))
        at = ts[i]
        if P:
            el, lh = text_el(lab, lf, (236, 240, 248), bx, y, at, maxw=maxbar + 200); E.append(el)
            by = y + lh + 6
        else:                                   # docs: label column left of the bar, same line
            by = int(y + (row - bh) / 2)
            el, lh = text_el(lab, lf, (236, 240, 248), lx, int(by + bh / 2 - lf.getmetrics()[0] * 0.62), at, maxw=420); E.append(el)
        if pd:
            ph = _pic(it[3] if len(it) > 3 else None, pd)
            if ph is not None:
                E.append(El(ph, x0, int(by + bh / 2 - pd / 2), at, rise=0))
        w = max(12, int(maxbar * abs(val) / vmax))
        E.append(rect_el(bx, by, maxbar, bh, (255, 255, 255, 18), at, radius=bh // 2))
        E.append(grow(rect_el(bx, by, w, bh, col + (255,), at, radius=bh // 2), 'x', 0.9))
        el, vh = text_el(disp, vf, col, bx + w + 20, int(by + bh / 2 - vf.getmetrics()[0] * 0.62), at + 0.75)
        el.rise = 0; E.append(el)
    return E


def line(v, dur, say):
    P = _portrait(); E = []
    top = _heading(E, v, say)
    bottom = _footer(E, v, say, dur)
    pts = v['pts']; n = len(pts)
    x0 = 110 if P else 230; x1 = (1080 - 90) if P else (1920 - 230)
    y0 = top + (90 if P else 70); y1 = bottom - (80 if P else 70)
    vals = [p[1] for p in pts]
    lo, hi = min(vals), max(vals)
    if v.get('zero', lo >= 0 and lo < hi * 0.6):
        lo = 0
    pad = (hi - lo) * 0.12 or 1
    lo2, hi2 = lo - (pad if lo != 0 else 0), hi + pad
    X = lambda i: x0 + (x1 - x0) * i / max(n - 1, 1)
    Y = lambda val: y1 - (y1 - y0) * (val - lo2) / (hi2 - lo2)
    # grid
    g = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for k in range(4):
        yy = y0 + (y1 - y0) * k / 3
        d.line([(x0, yy), (x1, yy)], fill=(255, 255, 255, 26), width=2)
    d.line([(x0, y1), (x1, y1)], fill=(255, 255, 255, 90), width=3)
    gb = g.getbbox() or (0, 0, 1, 1); E.append(El(g.crop(gb), gb[0], gb[1], 0.2, rise=0))
    # line + area (one layer, revealed left to right)
    lay = Image.new('RGBA', (x1 - x0 + 40, y1 - y0 + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pp = [(X(i) - x0 + 20, Y(p[1]) - y0 + 20) for i, p in enumerate(pts)]
    area = Image.new('RGBA', lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(area).polygon(pp + [(pp[-1][0], y1 - y0 + 20), (pp[0][0], y1 - y0 + 20)], fill=AMBER + (60,))
    lay = Image.alpha_composite(lay, area); d = ImageDraw.Draw(lay)
    d.line(pp, fill=AMBER + (255,), width=10 if P else 8, joint='curve')
    gd = min(2.6, max(1.2, dur * 0.45)); t0 = 0.5
    E.append(grow(El(lay, x0 - 20, y0 - 20, t0, rise=0), 'x', gd))
    # x labels (first, last, every k-th)
    xf = font('med', 34 if P else 30)
    step = max(1, math.ceil(n / (4 if P else 7)))
    for i, p in enumerate(pts):
        if i in (0, n - 1) or i % step == 0:
            el, _ = text_el(str(p[0]), xf, DIM, X(i), y1 + 16, t0 + gd * i / max(n - 1, 1), align='center'); el.rise = 0; E.append(el)
    # value dots: first, last, marked
    marks = {0, n - 1} | {m % n for m in v.get('mark', [])}
    vf = font('black', 54 if P else 46)
    for i in sorted(marks):
        p = pts[i]; at = t0 + gd * i / max(n - 1, 1)
        disp = p[2] if len(p) > 2 and p[2] else _fmt(p[1])
        col = CORAL if (i == n - 1 and v.get('warn')) else AMBER
        E.append(rect_el(X(i) - 14, Y(p[1]) - 14, 28, 28, col + (255,), at, radius=14))
        el, h = text_el(disp, vf, WHITE, X(i), Y(p[1]) - 90, at + 0.1, align='center')
        el.x = int(min(max(el.x, x0 - 60), x1 + 60 - el.arr.shape[1])); E.append(el)
    return E


def pie(v, dur, say):
    P = _portrait(); E = []
    top = _heading(E, v, say)
    bottom = _footer(E, v, say, dur)
    parts = v['parts'][:5]; tot = sum(p[1] for p in parts) or 1
    if P:
        D = int(max(260, min(600, bottom - top - 40 - len(parts) * 74))); cx, cy = 540, top + D // 2 + 10
    else:
        D = int(min(640, bottom - top - 20)); cx, cy = 150 + D // 2 + 40, top + D // 2
    im = Image.new('RGBA', (D, D), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    a = -90.0
    for i, p in enumerate(parts):
        sweep = 360 * p[1] / tot
        d.pieslice([0, 0, D - 1, D - 1], a, a + sweep, fill=(v.get('colors') or PAL)[i % len(PAL)] + (255,))
        a += sweep
    hole = int(D * 0.56)
    d.ellipse([(D - hole) // 2, (D - hole) // 2, (D + hole) // 2, (D + hole) // 2], fill=(0, 0, 0, 0))
    gd = min(1.8, max(1.0, dur * 0.35))
    E.append(grow(El(im, cx - D // 2, cy - D // 2, 0.4, rise=0), 'angle', gd))
    if v.get('center'):
        f = R.fit_font(v['center'], 'black', 150 if P else 130, int(hole * 0.85))
        el, h = text_el(v['center'], f, WHITE, cx, int(cy - f.getmetrics()[0] * 0.6), 0.4 + gd * 0.6, align='center'); E.append(el)
    # legend
    spread = lambda i, k: 0.6 + gd * i / max(k, 1)
    ts = synced([f"{p[0]} {p[2] if len(p) > 2 else ''}" for p in parts], say, spread, dur)
    lf = font('semi', 44 if P else 40)
    if P:
        lx, ly, lstep = 110, cy + D // 2 + 30, 74
    else:
        lx, ly, lstep = cx + D // 2 + 110, top + 40, min(110, (bottom - top) / max(len(parts), 1))
    for i, p in enumerate(parts):
        col = (v.get('colors') or PAL)[i % len(PAL)]
        disp = p[2] if len(p) > 2 and p[2] else f'{100 * p[1] / tot:.0f}%'
        y = ly + i * lstep
        if P and y > bottom - 60:
            break
        E.append(rect_el(lx, y + 10, 34, 34, col + (255,), ts[i], radius=8))
        el, _ = text_el(f'{disp}  {p[0]}', lf, WHITE, lx + 56, y, ts[i], maxw=(840 if P else 760)); E.append(el)
    return E


def compare(v, dur, say):
    P = _portrait(); E = []
    top = _heading(E, v, say)
    bottom = _footer(E, v, say, dur)
    a, b = v['a'], v['b']
    big, small = (a, b) if a[1] >= b[1] else (b, a)
    capf = font('med', 46 if P else 44)
    cap_h = 0
    if v.get('cap'):
        _, cap_h = text_el(v['cap'], capf, WHITE, 0, 0, 0, maxw=900 if P else 1600, balance=True)
    avail_h = bottom - top - cap_h - (240 if P else 220)
    Rb = int(max(80, min(avail_h / 2, 300 if P else 300)))
    rs = max(26, int(Rb * math.sqrt(max(small[1], 0) / big[1]))) if big[1] > 0 else Rb
    yb = top + 2 * Rb + 10                      # common baseline: both circles stand on it
    if P:
        cxb = 1010 - Rb; cxs = 70 + max(rs, 150)
    else:
        cxb = 1150; cxs = max(150 + max(rs, 170), cxb - Rb - 90 - rs)
    cyb, cys = yb - Rb, yb - rs
    ts = synced([f"{small[0]} {small[2] if len(small) > 2 else ''}", f"{big[0]} {big[2] if len(big) > 2 else ''}"],
                say, lambda i, k: 0.5 + i * min(1.8, dur * 0.3), dur)
    order = [(big, cxb, cyb, Rb, ts[1], AMBER), (small, cxs, cys, rs, ts[0], TEAL)]   # small drawn on top
    vf, lf = font('black', 58 if P else 52), font('semi', 38 if P else 34)
    for it, cx, cy, r, at, col in order:
        r = int(r); d = 2 * r
        ph = _pic(it[3] if len(it) > 3 else None, d)
        if ph is None:
            ph = Image.new('RGBA', (d, d), (0, 0, 0, 0))
            ImageDraw.Draw(ph).ellipse([0, 0, d - 1, d - 1], fill=col + (235,))
        else:
            ring = ImageDraw.Draw(ph); ring.ellipse([2, 2, d - 3, d - 3], outline=col + (255,), width=max(5, d // 40))
        E.append(grow(El(ph, cx - r, cy - r, at, rise=0), 'radial', 0.8))
        disp = it[2] if len(it) > 2 and it[2] else _fmt(it[1])
        el, h = text_el(disp, vf, col, cx, yb + 14, at + 0.5, align='center'); el.rise = 0; E.append(el)
        el, _ = text_el(it[0], lf, WHITE, cx, yb + 14 + h, at + 0.6, align='center', maxw=400 if P else 520, balance=True); E.append(el)
    if v.get('cap'):
        at = cue(v['cap'], say, max(ts) + 1.0, hi=max(0.6, dur - 1.0))
        y = bottom - cap_h - 10
        el, _ = text_el(v['cap'], capf, AMBER, R.W / 2, y, max(at, ts[-1] + 0.6), align='center', maxw=900 if P else 1600, balance=True)
        E.append(el)
    return E


KINDS = {'bars': bars, 'line': line, 'pie': pie, 'compare': compare}


def layout(v, dur, say=None):
    E = KINDS[v['k']](v, dur, say or [])
    # the explanation note comes after the chart's own items (never before the last bar/label)
    last = max([e.at + getattr(e, 'gdur', 0) for e in E if not getattr(e, 'note', False)] + [0])
    for e in E:
        if getattr(e, 'note', False):
            e.at = min(max(e.at, last + 0.3), max(0.6, dur - 1.0))
    return E


# ---------------- reveal masks (used by render.compose / render.flatten) ----------------
_mask_cache = {}


def reveal(e, t):
    """Alpha multiplier (h, w, 1) for a growing element at time t, or None when fully shown."""
    g = R.ease((t - e.at) / max(e.gdur, 0.05))
    if g >= 1:
        return None
    h, w = e.arr.shape[:2]
    if e.grow == 'x':
        m = np.zeros((h, w, 1), np.float32); m[:, :max(0, int(w * g))] = 1; return m
    if e.grow == 'y':
        m = np.zeros((h, w, 1), np.float32); m[h - int(h * g):] = 1; return m
    key = (e.grow, h, w)
    if key not in _mask_cache:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        if e.grow == 'angle':
            ang = (np.degrees(np.arctan2(xx - w / 2, -(yy - h / 2))) + 360) % 360 / 360.0
            _mask_cache[key] = ang[..., None]
        else:
            r = np.sqrt((xx - w / 2) ** 2 + (yy - h / 2) ** 2) / (max(w, h) / 2)
            _mask_cache[key] = r[..., None]
    return (_mask_cache[key] <= g).astype(np.float32)

import sys, os, re, subprocess, json, random
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw
WORK = os.environ.get('WORK', os.getcwd()); PIPE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, PIPE); sys.path.insert(0, WORK)
import render as R
from render import font, text_el, rect_el, ease, AMBER, WHITE, CORAL, INK, DIM
import shorts_spec as SPEC
try:
    import script
except ImportError:
    script = SPEC

W, H, FPS = 1080, 1920, 30
R.W, R.H = W, H
SR = 24000

CTA_TITLE = SPEC.CTA_TITLE
CTA_KICKER = getattr(SPEC, 'CTA_KICKER', 'FULL DOCUMENTARY')
CTA_SUB = getattr(SPEC, 'CTA_SUB', 'now on Deep Record')
SHORTS = SPEC.SHORTS

# ---------------- background ----------------
def background(seed, tag):
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.sqrt(((xx - 0.6 * W) / W) ** 2 + ((yy - 0.33 * H) / H) ** 2) * 1.5, 0, 1) ** 2
    a = np.zeros((H, W, 3), np.float32) + INK
    a += g[..., None] * np.array([55, 68, 125])
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in range(0, W, 72): d.line([(x, 0), (x, H)], fill=(255, 255, 255, 9))
    for y in range(0, H, 72): d.line([(0, y), (W, y)], fill=(255, 255, 255, 9))
    rnd = random.Random(seed)
    for _ in range(7):
        gl = rnd.choice(getattr(SPEC, 'GLYPHS', R.GLYPHS))
        d.text((rnd.randint(-30, W - 200), rnd.randint(300, H - 300)), gl, font=font('math', rnd.randint(24, 36)),
               fill=(255, 255, 255, rnd.randint(10, 16)))
    # header
    d.ellipse([60, 132, 76, 148], fill=AMBER)
    d.text((92, 124), 'DEEP RECORD', font=font('bold', 30), fill=(235, 238, 248, 255))
    f = font('bold', 34)
    tw = d.textlength(tag, font=f)
    d.rounded_rectangle([60, 190, 60 + tw + 48, 190 + 62], radius=31, fill=AMBER + (255,))
    d.text((84, 199), tag, font=f, fill=INK + (255,))
    d.rounded_rectangle([60, 96, W - 60, 102], radius=3, fill=(255, 255, 255, 40))
    img = Image.alpha_composite(img, lay)
    return np.array(img.convert('RGB'))

def layout(v, dur):
    E = []
    k = v['k']
    sp = lambda i, n: 0.4 + i * min(2.2, dur * 0.5 / max(n, 1))
    if k == 'big':
        f = R.fit_font(v['big'], 'black', 300, 940)
        el, h = text_el(v['big'], f, AMBER, W / 2, 560, 0.15, align='center'); E.append(el)
        el, _ = text_el(v['cap'], font('med', 50), WHITE, W / 2, 560 + h + 40, 0.6, align='center', maxw=900, spacing=1.25, balance=True); E.append(el)
    elif k == 'facts':
        acc = CORAL if v.get('warn') else AMBER
        el, h = text_el(v['h'], font('dbold', 84), WHITE, 70, 430, 0.1, maxw=940); E.append(el)
        E.append(rect_el(70, 430 + h + 16, 120, 7, acc + (255,), 0.3, radius=3))
        y = 430 + h + 80
        n = len(v['items'])
        for i, it in enumerate(v['items']):
            at = sp(i, n)
            E.append(rect_el(74, y + 22, 20, 20, acc + (255,), at, radius=4))
            el, hh = text_el(it, font('semi', 52), (236, 240, 248), 120, y, at, maxw=840, spacing=1.18); E.append(el)
            y += hh + 36
    elif k == 'quote':
        el, _ = text_el('“', font('ital', 300), AMBER, 60, 330, 0.1); E.append(el)
        el, h = text_el(v['q'], font('ital', 100), WHITE, 90, 540, 0.3, maxw=900, spacing=1.08, balance=True); E.append(el)
        y = 540 + h + 40
        E.append(rect_el(94, y + 20, 60, 5, AMBER + (255,), 0.8))
        el, _ = text_el(v['who'], font('semi', 46), WHITE, 175, y, 0.8); E.append(el)
        el, _ = text_el(v['where'], font('reg', 34), DIM, 175, y + 62, 1.0); E.append(el)
    elif k == 'cta':
        el, h = text_el(CTA_KICKER, font('bold', 40), AMBER, W / 2, 470, 0.1, align='center'); E.append(el)
        el, h2 = text_el(CTA_TITLE, font('black', 104), WHITE, W / 2, 540, 0.3, align='center', spacing=1.0); E.append(el)
        E.append(rect_el(W / 2 - 80, 540 + h2 + 30, 160, 7, AMBER + (255,), 0.6, radius=3))
        el, _ = text_el(CTA_SUB, font('med', 52), (225, 230, 245), W / 2, 540 + h2 + 80, 0.8, align='center'); E.append(el)
    return E

# ---------------- captions ----------------
CAPFIX = getattr(SPEC, 'CAPFIX', [])
def capfix(t):
    for a, b in CAPFIX:
        t = t.replace(a, b)
    return t

def chunks(sentence, maxw=5):
    w = sentence.split()
    out, cur = [], []
    for x in w:
        cur.append(x)
        if len(cur) >= maxw or re.search(r'[,.!?:]$', x) and len(cur) >= 2:
            out.append(' '.join(cur)); cur = []
    if cur:
        if out and len(cur) == 1: out[-1] += ' ' + cur[0]
        else: out.append(' '.join(cur))
    return out

_cap_cache = {}
def caption_img(txt):
    if txt in _cap_cache: return _cap_cache[txt]
    f = font('black', 64)
    lines = R.wrap(txt, f, 900, R._scratch)
    lh = 80
    im = Image.new('RGBA', (W, lh * len(lines) + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=f)
        d.text(((W - tw) / 2, 10 + i * lh), l, font=f, fill=WHITE, stroke_width=7, stroke_fill=(8, 10, 20))
    _cap_cache[txt] = np.array(im).astype(np.float32)
    return _cap_cache[txt]

def blit(fr, arr, y):
    h = arr.shape[0]
    a = arr[..., 3:4] / 255.0
    fr[y:y + h] = (fr[y:y + h] * (1 - a) + arr[..., :3] * a).astype(np.uint8)

# ---------------- build ----------------
def main():
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
    def fix(t):
        for a, b in sorted(script.TTS_FIX.items(), key=lambda x: -len(x[0])):
            t = t.replace(a, b)
        return t
    os.makedirs(WORK + '/shorts', exist_ok=True)
    only = sys.argv[1:] or [s['slug'] for s in SHORTS]
    for si, S in enumerate(SHORTS):
        if S['slug'] not in only: continue
        voice_parts, segs = [], []   # segs: (beat_idx, start, end) ; caps: (text, start, end)
        caps = []
        t = 0.25
        voice_parts.append(np.zeros(int(0.25 * SR), np.float32))
        beat_times = []
        for bi, (v, txt) in enumerate(S['beats']):
            bstart = t
            for sent in re.split(r'(?<=[.!?])\s+', txt):
                a, _ = k.create(fix(sent), voice='af_heart', speed=1.06, lang='en-us')
                a = a.astype(np.float32); d = len(a) / SR
                cs = chunks(capfix(sent)); tot = sum(len(c) for c in cs); ct = t
                for c in cs:
                    cd = d * len(c) / tot; caps.append((c, ct, ct + cd)); ct += cd
                voice_parts.append(a); t += d
                g = np.zeros(int(0.12 * SR), np.float32); voice_parts.append(g); t += 0.12
            g = np.zeros(int(0.3 * SR), np.float32); voice_parts.append(g); t += 0.3
            beat_times.append((bstart if bi else 0.0, t))
        total = round((t + 0.6) * FPS) / FPS
        beat_times[-1] = (beat_times[-1][0], total)
        voice = np.concatenate(voice_parts)
        voice = np.pad(voice, (0, max(0, int(total * SR) - len(voice))))[:int(total * SR)]
        music, _ = sf.read(WORK + '/music.wav', dtype='float32')
        m = music[si * 40 * SR: si * 40 * SR + len(voice)].copy()
        m[:SR] *= np.linspace(0, 1, SR); m[-SR:] *= np.linspace(1, 0, SR)
        voice *= 0.95 / np.max(np.abs(voice))
        mix = voice + m * 1.0
        mix /= max(1, np.max(np.abs(mix)) / 0.98)
        wav = f'{WORK}/shorts/{S["slug"]}.wav'
        sf.write(wav, mix, SR)
        # video
        base = background(si * 11 + 4, S['tag'])
        layouts = [layout(v, e - s) for (v, _), (s, e) in zip(S['beats'], beat_times)]
        nf = int(round(total * FPS))
        tmp = f'{WORK}/shorts/{S["slug"]}.v.part.mp4'
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                              '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                              '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        for fi in range(nf):
            tt = fi / FPS
            bi = max(i for i, (s, e) in enumerate(beat_times) if tt >= s or i == 0)
            s, e = beat_times[bi]
            lt = tt - s
            alpha = min(1.0, (e - tt) / 0.2) if bi < len(beat_times) - 1 else 1.0
            fr = R.compose(base, layouts[bi], lt, out_alpha=max(alpha, 0))
            fr[96:102, 60:int(60 + (W - 120) * (fi + 1) / nf)] = AMBER
            for c, cs, ce in caps:
                if cs <= tt < ce:
                    blit(fr, caption_img(c), 1330); break
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        out = f'{WORK}/shorts/Deep_Record_{S["slug"]}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out + '.part.mp4'], check=True)
        os.replace(out + '.part.mp4', out); os.remove(tmp)
        # check frames
        for bi, (s, e) in enumerate(beat_times):
            tt = min(e - 0.4, s + 3.0); fi = int(tt * FPS)
            fr = R.compose(base, layouts[bi], tt - s)
            for c, cs, ce in caps:
                if cs <= tt < ce: blit(fr, caption_img(c), 1330); break
            Image.fromarray(fr).resize((360, 640)).save(f'{WORK}/shorts/chk_{si}_{bi}.png')
        print(S['slug'], round(total, 1), 's', flush=True)

if __name__ == '__main__':
    main()

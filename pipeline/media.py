"""Real photos and video clips as beat backgrounds (Shorts 1080x1920 and docs 1920x1080).

Files come from pipeline/images.py into <job>/img/: <name>.jpg/.png (photo) or <name>.mp4 (clip), each with a
<name>.json that holds the license credit. A beat uses them with img="<name>" (photo) or vid="<name>" (clip).

Media(path, W, H, dim, shade, seed).frame(lt, dur) -> float32 HxWx3 background for local beat time lt.
  photo: cover-cropped, slow pan (Ken Burns) over the beat.
  clip : cover-cropped, plays from the start at 30 fps; loops if the beat is longer than the clip.
         Frames are streamed from ffmpeg one at a time (no big memory use); seeking backwards re-opens the stream.
shade: 'short' (darker at top/bottom for header + captions) or 'doc' (even dim + vignette, text sits anywhere).
"""
import os, json, subprocess
import numpy as np
from PIL import Image

FPS = 30


def resolve(work, v):
    """Path of the media a beat visual asks for, or None. vid= wins over img=."""
    for key, exts in (('vid', ('.mp4',)), ('img', ('.jpg', '.jpeg', '.png'))):
        name = v.get(key)
        if not name:
            continue
        p = name if os.path.isabs(name) else f'{work}/img/{name}'
        if os.path.splitext(p)[1]:
            return p
        for e in exts:
            if os.path.exists(p + e):
                return p + e
        return p + exts[0]
    return None


def _shade(h, w, dim, shade):
    yy = np.linspace(0, 1, h)[:, None]
    if shade == 'short':
        g = dim * (1 - 0.55 * np.clip((0.16 - yy) / 0.16, 0, 1) - 0.6 * np.clip((yy - 0.55) / 0.45, 0, 1) ** 1.4)
        return np.repeat(g, w, axis=1)[..., None].astype(np.float32)
    xx = np.linspace(0, 1, w)[None, :]
    vig = np.clip(1 - (np.sqrt((xx - 0.5) ** 2 + (yy - 0.5) ** 2) - 0.3) * 1.1, 0.6, 1)
    top = 1 - 0.5 * np.clip((0.12 - yy) / 0.12, 0, 1)      # header line stays readable
    bot = 1 - 0.5 * np.clip((yy - 0.86) / 0.14, 0, 1)      # chapter bar + credit
    return (dim * vig * top * bot)[..., None].astype(np.float32)


class Media:
    def __init__(self, path, W, H, dim, shade='short', seed=0):
        self.W, self.H, self.path = W, H, path
        meta = os.path.splitext(path)[0] + '.json'
        self.credit = json.load(open(meta)).get('credit', '') if os.path.exists(meta) else ''
        self.video = path.lower().endswith('.mp4')
        self.g = _shade(H, W, dim, shade)
        self.dir = 1 if seed % 2 else -1
        if self.video:
            if not os.path.exists(path):
                raise FileNotFoundError(path)
            pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True)
            self.len = max(0.5, float(pr.stdout.strip() or 0))
            self.nclip = max(1, int(self.len * FPS) - 1)
            self.proc, self.pos, self.last = None, -1, None
        else:
            im = Image.open(path).convert('RGB')
            self.horiz = im.width / im.height > W / H
            sc = max(W * 1.10 / im.width, H * 1.10 / im.height)   # 10 % larger than the frame -> room to pan
            im = im.resize((int(im.width * sc + 0.5), int(im.height * sc + 0.5)), Image.LANCZOS)
            self.a = np.array(im).astype(np.float32)

    # ---- video stream ----
    def _open(self, start_frame):
        self.close()
        vf = (f'scale={self.W}:{self.H}:force_original_aspect_ratio=increase,crop={self.W}:{self.H},fps={FPS}')
        self.proc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', f'{start_frame / FPS:.3f}', '-i', self.path,
                                      '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                                     stdout=subprocess.PIPE, stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.pos = start_frame - 1

    def _read(self):
        n = self.W * self.H * 3
        buf = self.proc.stdout.read(n) if self.proc else b''
        if len(buf) < n:
            return None
        self.pos += 1
        return np.frombuffer(buf, np.uint8).reshape(self.H, self.W, 3)

    def _video_frame(self, idx):
        idx %= self.nclip                                   # loop the clip if the beat is longer
        if idx == self.pos and self.last is not None:
            return self.last
        if self.proc is None or idx < self.pos or idx > self.pos + 90:
            self._open(idx)
        fr = self.last
        while self.pos < idx:
            r = self._read()
            if r is None:                                   # clip ended early: hold the last frame
                break
            fr = r
        self.last = fr if fr is not None else np.zeros((self.H, self.W, 3), np.uint8)
        return self.last

    def close(self):
        if getattr(self, 'proc', None):
            try:
                self.proc.stdout.close(); self.proc.kill(); self.proc.wait()
            except Exception:
                pass
            self.proc = None

    # ---- public ----
    def frame(self, lt, dur):
        if self.video:
            return self._video_frame(int(round(lt * FPS))).astype(np.float32) * self.g
        p = min(1.0, max(0.0, lt / max(dur, 0.1)))
        p = p if self.dir > 0 else 1 - p
        h, w = self.a.shape[:2]
        if self.horiz:
            x, y = int(round((w - self.W) * p)), (h - self.H) // 2
        else:
            x, y = (w - self.W) // 2, int(round((h - self.H) * p))
        return self.a[y:y + self.H, x:x + self.W] * self.g

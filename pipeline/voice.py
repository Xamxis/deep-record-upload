"""Unified TTS: synth(text, speed) -> float32 mono @ 24 kHz.
LANG 'en' -> Kokoro (voice below) ; LANG 'de' -> Piper thorsten (de).

Channel voice settings (change here, used by shorts.py and tts.py):
  VOICE  : a Kokoro voice ('af_heart', 'am_michael', 'bm_george', ...) or a blend
           like 'am_michael:0.6+am_fenrir:0.4'. British voices (bf_/bm_) use en-gb.
  STUDIO : True -> broadcast polish on the finished voice track (EQ + compressor + loudness).
"""
import numpy as np, subprocess, tempfile, os, soundfile as sf
SR = 24000
VOICE = 'af_heart'
STUDIO = False
STUDIO_FILTER = ('highpass=f=70,equalizer=f=180:t=q:w=1:g=3,equalizer=f=3500:t=q:w=1.5:g=2.5,'
                 'acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2')


def studio(a):
    """Apply STUDIO_FILTER to a float32 mono array (returns same length/rate)."""
    if not STUDIO:
        return a
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, 'i.wav'), os.path.join(d, 'o.wav')
        sf.write(i, a, SR)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', i, '-af', STUDIO_FILTER, '-ar', str(SR), o], check=True)
        b, _ = sf.read(o, dtype='float32')
    b = b[:len(a)] if len(b) >= len(a) else np.pad(b, (0, len(a) - len(b)))
    return b.astype(np.float32)


def make(lang='en', voice=None):
    if lang == 'de':
        from piper import PiperVoice, SynthesisConfig
        from scipy.signal import resample_poly
        v = PiperVoice.load('/home/claude/tts_de/thorsten/de-thorsten-low.onnx')
        src = v.config.sample_rate
        def synth(text, speed=1.0):
            cfg = SynthesisConfig(length_scale=1.0 / speed)
            a = np.concatenate([c.audio_float_array for c in v.synthesize(text, syn_config=cfg)]).astype(np.float32)
            return resample_poly(a, SR, src).astype(np.float32)
        return synth
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
    name = voice or VOICE
    if '+' in name or ':' in name:
        style = sum(float(w) * k.get_voice_style(n) for n, w in (p.split(':') for p in name.split('+')))
        first = name.split(':')[0]
    else:
        style, first = name, name
    lang_code = 'en-gb' if first.startswith('b') else 'en-us'
    def synth(text, speed=1.0, voice=None):
        a, _ = k.create(text, voice=voice or style, speed=speed, lang=lang_code)
        return a.astype(np.float32)
    return synth

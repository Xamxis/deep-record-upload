"""Unified TTS: synth(text, speed) -> float32 mono @ 24 kHz.
LANG 'en' -> Kokoro af_heart ; LANG 'de' -> Piper thorsten (de)."""
import numpy as np
SR = 24000

def make(lang='en'):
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
    def synth(text, speed=1.0, voice='af_heart'):
        a, _ = k.create(text, voice=voice, speed=speed, lang='en-us')
        return a.astype(np.float32)
    return synth

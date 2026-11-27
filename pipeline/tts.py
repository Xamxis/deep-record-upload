import re, json, os, sys, numpy as np, soundfile as sf
WORK=os.environ.get('WORK',os.getcwd()); sys.path.insert(0,WORK)
import script
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/tts/kokoro-v1.0.onnx","/home/claude/tts/voices-v1.0.bin")
os.makedirs(WORK+'/audio',exist_ok=True)
SR=24000; gap=np.zeros(int(0.18*SR),dtype=np.float32)
def fix(t):
    for a,b in sorted(script.TTS_FIX.items(),key=lambda x:-len(x[0])): t=t.replace(a,b)
    return t
meta=[]
for i,b in enumerate(script.B):
    out=f'{WORK}/audio/b{i:03d}.wav'
    if not os.path.exists(out):
        sents=re.split(r'(?<=[.!?:])\s+',fix(b['t']))
        parts=[]
        for s in sents:
            if not s.strip(): continue
            a,sr=k.create(s,voice=sys.argv[1] if len(sys.argv)>1 else 'af_heart',speed=0.98,lang='en-us')
            parts+= [a.astype(np.float32),gap]
        sf.write(out+'.tmp.wav',np.concatenate(parts[:-1]),SR); os.rename(out+'.tmp.wav',out)
    d=sf.info(out).duration; meta.append(d); print(i,round(d,1),flush=True)
json.dump(meta,open(WORK+'/audio/durations.json','w'))
print('TOTAL',sum(meta)/60)

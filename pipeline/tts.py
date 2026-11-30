import re, json, os, sys, numpy as np, soundfile as sf
WORK=os.environ.get('WORK',os.getcwd()); sys.path.insert(0,WORK)
import script
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import voice as VOICE
synth=VOICE.make(getattr(script,'LANG','en'))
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
            a=synth(s,getattr(script,'SPEED',0.98))
            parts+= [a,gap]
        sf.write(out+'.tmp.wav',VOICE.studio(np.concatenate(parts[:-1])),SR); os.rename(out+'.tmp.wav',out)
    d=sf.info(out).duration; meta.append(d); print(i,round(d,1),flush=True)
json.dump(meta,open(WORK+'/audio/durations.json','w'))
print('TOTAL',sum(meta)/60)

import os, json, numpy as np, soundfile as sf, sys
WORK=os.environ.get('WORK',os.getcwd()); os.chdir(WORK); sys.path.insert(0,WORK); import script
SR=24000; FPS=30
durs=json.load(open('audio/durations.json'))
parts=[]
for i,b in enumerate(script.B):
    pad=1.1 if b['v']['k']=='chapter' else 0.7
    dur=round((durs[i]+pad+0.3)*FPS)/FPS
    n=int(round(dur*SR))
    a,_=sf.read(f'audio/b{i:03d}.wav',dtype='float32')
    buf=np.zeros(n,dtype=np.float32); s=int(0.3*SR); buf[s:s+len(a)]=a[:n-s]
    parts.append(buf)
voice=np.concatenate(parts)
m,_=sf.read('music.wav',dtype='float32'); m=m[:len(voice)]
if len(m)<len(voice): m=np.pad(m,(0,len(voice)-len(m)))
f=int(5*SR); m[-f:]*=np.linspace(1,0,f)
voice*=0.95/np.max(np.abs(voice))
mix=voice+m*0.8
mix/=max(1,np.max(np.abs(mix))/0.98)
sf.write('final_audio.wav',mix,SR); print('audio sec',len(mix)/SR)

import numpy as np, soundfile as sf
SR=24000; L=36*60
t=np.arange(int(L*SR))/SR
def hz(n): return 440*2**((n-69)/12)
# Am  F  C  G  (voicings, midi)
prog=[[40,52,55,59,64],[36,52,55,60,64],[43,55,59,62,67],[38,50,54,57,62]]
seg=12.0
out=np.zeros_like(t,dtype=np.float32)
nseg=int(L/seg)+1
for i in range(nseg):
    ch=prog[i%4]; s=int(i*seg*SR); e=min(int((i+1)*seg*SR+4*SR),len(t))
    if s>=len(t): break
    tt=t[s:e]-t[s]
    env=np.minimum(1,tt/4.0)*np.minimum(1,np.maximum(0,(seg+4-tt)/4.0))
    sig=np.zeros_like(tt)
    for j,n in enumerate(ch):
        f=hz(n); det=1+0.0015*(j-2)
        amp=0.6 if j==0 else 0.35
        sig+=amp*(np.sin(2*np.pi*f*det*tt)+0.25*np.sin(2*np.pi*2*f*tt+0.3)+0.1*np.sin(2*np.pi*3*f*tt))
    lfo=0.85+0.15*np.sin(2*np.pi*tt/7.3+i)
    out[s:e]+= (sig*env*lfo).astype(np.float32)
out/=np.max(np.abs(out)); out*=0.06
fade=int(3*SR); out[:fade]*=np.linspace(0,1,fade)
import os, sys; sf.write(os.path.join(os.environ.get('WORK',os.getcwd()),'music.wav'),out,SR); print('ok')

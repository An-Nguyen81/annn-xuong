import sys,subprocess,numpy as np,re
from scipy.signal import stft
f=sys.argv[1]
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','22050','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32).reshape(-1,2); m=x.mean(1); sr=22050
fr,t,Z=stft(m,sr,nperseg=2048,noverlap=2048-512); P=np.abs(Z)**2
def b(a,c): return P[(fr>=a)&(fr<c)].sum(0)
T=P.sum()
db=lambda v:round(10*np.log10(v+1e-12),1)
pc=[round(100*b(a,c).sum()/T) for a,c in((20,60),(60,150),(150,400),(400,2000),(2000,6000),(6000,11000))]
L=np.log1p(1000*np.abs(Z)); on=np.maximum(np.diff(L,axis=1),0).sum(0); on=on-np.convolve(on,np.ones(43)/43,'same')
ac=np.correlate(on,on,'full')[len(on)-1:]; fps=sr/512
bp=np.arange(80,161,.5); sc=[sum(np.interp(k*60/q*fps,np.arange(len(ac)),ac) for k in(1,2,4)) for q in bp]; bpm=bp[int(np.argmax(sc))]
pk=((on[1:-1]>on[:-2])&(on[1:-1]>on[2:])&(on[1:-1]>on.std()*.8)).sum()/(len(m)/sr)
s=x[:,0]-x[:,1]; w=round(float((s**2).sum()/((x.sum(1)**2).sum()+1e-9)),2)
e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True,encoding='utf8',errors='ignore').stderr
I=re.findall(r'I:\s+(-[\d.]+) LUFS',e)[-1]; lra=re.findall(r'LRA:\s+([\d.]+)',e)[-1]
# nang luong theo 8 giay: toan bo va tram
n=int(8*fps); tot=P.sum(0); lo=b(20,150); K=len(tot)//n
c=[db(lo[i*n:(i+1)*n].mean()/lo.mean()) for i in range(K)]
print(f"{f[:22]:22} BPM{bpm:6} LUFS{I:>6} LRA{lra:>5} rong{w:5} go/s{pk:4.1f} %dai(20/60/150/400/2k/6k){pc}\n    tram/8s {[int(round(v)) for v in c]}")

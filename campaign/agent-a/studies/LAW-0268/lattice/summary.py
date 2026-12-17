import numpy as np
from cases import cases
print('case onset w angle UV E2 E3 P3 E5 peakE3 peakP3 lastPeaks avgPeaks peakWinding loga')
for name,args in cases.items():
    onset,drift,j,w,ang,grad,c,n,h,vir,w40,a40,ph,uv,hard=np.loadtxt(name+'.log')
    r=np.loadtxt(name+'.csv',delimiter=',')
    assert np.all(np.isfinite(r)) and r[-1,0]==args[-3] and drift<.001 and j<1e-12
    assert abs(w-vir)<.002
    wind=np.max(np.loadtxt(name+'.phase')[:,1])
    masks=[]
    if args[-2]!=40:
        m=np.loadtxt(name+'.masks');peaks=m[m[:,1]>0,0]
        masks=[*m[-8:,[4,7,8,10]].mean(axis=0),m[:,7].max(),m[:,8].max(),peaks[-1] if len(peaks) else 0,m[-8:,1].mean()]
    else:masks=[-1]*8
    print(name,*['%.6g'%v for v in [onset,w,ang,uv,*masks,wind,r[-1,-1]]])
def get(k):
    return np.loadtxt(k+'.log')
for a,b in [('base','step'),('base','fine'),('late','long'),('fall','half'),('fall','resolve'),('resolve','deep')]:
    print(a,b,'pressure change %.6g'%abs(get(a)[3]-get(b)[3]))
assert get('null')[0]<0
assert get('late')[3]-get('only')[3]>.1
for n in ('base','fine','late','long'):
    assert abs(get(n)[3]-1/3)>.05
X=np.loadtxt('base.csv',delimiter=',');x=X[:,5]
from scipy.signal import find_peaks
pk=find_peaks(x,prominence=.03)[0]
print('mean X peaks before base onset, initial turn excluded',*pk[pk<get('base')[0]].tolist())
for k in ('base','fine','late','long','only'):
    y=np.loadtxt(k+'.csv',delimiter=',');s=y[:,0]
    for lo in ([120,160,200] if s[-1]==240 else [320,400,480,560]):
        hi=lo+(40 if s[-1]==240 else 80)
        z=y[(s>=lo)&(s<=hi)]
        print(k,lo,hi,'coarse w,angle,gradient',*['%.5g'%v for v in np.trapezoid(z[:,[2,4,3]],z[:,0],axis=0)/(hi-lo)])
for e in [1,.5,1.e-8]:
    print('visible equilibrium GeV g=106.75 e=',e,'%.7g'%(1555848.307*(30*e/(106.75*np.pi**2))**.25))

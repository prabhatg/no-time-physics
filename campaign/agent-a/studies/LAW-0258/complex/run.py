import numpy as np,ctypes as c
from scipy.integrate import quad,DOP853
from scipy.signal import resample
from math import pi,sqrt
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
march=c.CDLL('./early.so').march
march.argtypes=[c.c_int,c.c_double,c.c_int]+[c.c_double]*4+[P]*5
evolve=c.CDLL('./late.so').evolve
evolve.argtypes=[c.c_int,c.c_double,c.c_int,c.c_int,P,P]
mi=10.7819495619;v0=1180484.28888;H=1500**2/(sqrt(3)*2.435e18*mi)
gamma=mi**2/(64*pi*v0**2)
def p(y):return y*y*sqrt(2-y**4)/4
def initial(seed,k0=.01,km=.04,amp=1,N=48,trans=False):
 # Covariance per two-dimensional k-space cell = (mi/2πv0)^2 k² dlnk dφ/(2π)
 Y=.1;t=-sqrt(8)/Y
 y=np.zeros((2,N,N),complex)
 rng=np.random.default_rng(seed)
 for d in range(1,1+int(np.ceil((km/k0)**2))):
  for i in range(int(sqrt(d))+1):
   for j in range(-int(sqrt(d)),int(sqrt(d))+1):
    if i*i+j*j!=d or (not i and j<0) or sqrt(d)*k0>km+1.e-12:continue
    k=k0*sqrt(d);u=k*t
    f=(1-3j/u-3/u**2)*np.exp(-1j*u)
    df=k*((3j/u**2+6/u**3)*np.exp(-1j*u)-1j*f)
    if trans:
     f=(1-1j/u)*np.exp(-1j*u);df=k*(1j/u**2*np.exp(-1j*u)-1j*f)
    a,b=rng.standard_normal((2,2))@np.array([1,1j])/sqrt(2)
    r=amp*mi*k0/(2*pi*v0*sqrt(2*pi))
    y[:,i,j]=r*np.array([f.real*a+f.imag*b,df.real*a+df.imag*b])
    y[:,-i,-j]=y[:,i,j].conj()
 return y
from concurrent.futures import ThreadPoolExecutor
def launch(seed,amp):
 Y=.1
 y,dy=np.fft.ifft2(initial(seed),norm='forward').real
 z,dz=np.fft.ifft2(initial(seed+1000,amp=amp,trans=True),norm='forward').real
 loss=32*quad(lambda x:(3*H+gamma*x**6)*p(x),0,Y)[0]
 state=np.ascontiguousarray([Y+y,sqrt(p(Y)**2-loss/16)+dy,z,dz])
 t0=-quad(lambda x:1/p(x),Y,2**.25)[0]
 buf=np.zeros(1)
 cnt=march(48,.01,4,.08,200,t0,1.,state,DOP853.A.copy(),DOP853.B,buf,buf)
 assert 0<cnt<50000
 return state
jobs=[(i,n,1,4) for i in (274,275) for n in (96,144)]+[(274,96,1,8),(274,96,0,4),(274,96,1000,4)]
jobs+=[(i,216,1,4) for i in (274,275)]
starts={(i,a):launch(i,a) for i,a in sorted({(i,a) for i,n,a,s in jobs})}
def run(job):
 i,n,a,s=job
 z=np.ascontiguousarray(resample(resample(starts[i,a],n,axis=1),n,axis=2))
 out=np.zeros((181,15));evolve(n,2*pi/(n*.01),s,180,z,out)
 assert np.isfinite(out).all()
 E,u,k,d,ka,da,ell,cut,tie,w,net,deep,rmin,frac,far=out.T
 vel=abs(np.fft.fft2(z[[1,3]]))**2
 high=abs(np.fft.fftfreq(n))>=.25
 uv=vel[:,high[:,None]|high[None,:]].sum()/vel.sum()
 last=slice(-21,None)
 first=np.where(w>0)[0]
 return out,(*job,E[0],max(abs(E-E[0])),max(abs(ell-ell[0])),ka[last].mean(),da[last].mean(),(ka+da)[last].mean(),max(w),max(abs(net)),w[last].mean(),max(deep),max(tie),200+5*first[0] if len(first) else -1,cut[last].mean(),frac[last].mean(),uv,far[last].mean())
def emit(f,*x):print(*['%.11g'%v for v in x],file=f,flush=True)
with open('path.log','w') as g,ThreadPoolExecutor(2) as pool:
 print('seed n amp sub E0 maxDrift dCharge Kangle Gangle total maxW net meanW deep ties first obtuse near UV deepAngle')
 print('id t E U K D Kangle Gangle ell obtuse ties W net deep rmin near deepAngle',file=g)
 for i,(out,row) in enumerate(pool.map(run,jobs)):
  emit(None,*row)
  for j,t in enumerate(out):emit(g,i,200+j*5,*t)

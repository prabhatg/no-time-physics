from prep import *
import ctypes as ct
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f=ct.CDLL('./wave.so').solve
f.argtypes=[ct.c_int]+[ct.c_double]*4+[P]*3
m=5.e-12; M=2.435e18; D=G**4/(M*m)**2
from scipy.optimize import brentq
def weight(B):
 beta=1/sqrt(6)
 def A(q):return np.exp(beta*q+B*q*q/2)
 def eq(q):
  return (q if B else 3*beta*A(q)**2*np.expm1(2*beta*q))+(beta+B*q)*A(q)**4*4*D
 q=brentq(eq,-beta/B if B else -1.,0.,xtol=1e-21)
 a=A(q);al=beta+B*q
 return al*a**3*D*m/mi,al*a**2*D*(m/mi)**2
fixed,modified=weight(0),weight(330814)
def emit(f,*a):print(*['%.10g'%x for x in a],file=f,flush=True)
def rms(x):return np.sqrt(np.mean(x*x))
def run(seq,n,seed,cap,band=160):
 k0=.005 if seq<6 else .0025
 r=n*k0/(2*pi)
 if seq<6:y,p=init(n,k0,band,seed,0)
 else:
  y,p=(np.tile(a,2) for a in init(n//2,.005,band,seed,0))
  if seq==7:
   a,b=init(n,k0,1,257,0);y+=a-y0;p+=b-p0
 z=np.r_[y,p,np.zeros(n*2),-16*y*y,-32*y*p,np.zeros(n+3)]
 log=np.zeros((37,7)); sample=np.zeros((37,7,n))
 assert f(n,r,3*H,cap,start,z,log,sample)==37
 assert np.isfinite(sample).all()
 modes=np.arange(n//2+1)
 u=np.sin(pi*modes/n)**2
 k2=4*r*r*u*(1+u/3)
 def wave(w):return np.fft.rfft(w)/n
 for row,arr in zip(log,sample):
  t,E,W,err,werr,norm,steps=row
  y,p,w,b,v,c,local=arr
  amp=b.mean()
  a=wave(b);links=wave(w)
  spec=(np.abs(a)**2+k2*abs(links)**2)
  spec[1:-1]*=2
  assert abs(spec.sum()/2-W)<1e-5
  nz=spec[1:].sum()
  diff=rms(local-b)/max(1.e-10,b.std())
  rel=rms(c+32*y*p-b)/abs(amp)
  ans=[seq,t,E,err,W,werr,norm,amp,b.std(),nz/amp**2,local.std(),diff,rel,
       (local.mean()-amp)/amp,*[a.real for a in [a[1],a[2],a[50]]],
       *[a.imag for a in [a[1],a[2],a[50]]],*(w.max()*s[1] for s in [fixed,modified]),*(amp*s[0] for s in [fixed,modified]),
       spec[n//4:].sum()/max(nz,1.e-20)]
  if t%50==0:emit(path,*ans)
  if t in [250,600,900]:
   for b0,b1 in [(1,5),(5,21),(21,81),(81,161),(161,n//2+1)]:
    emit(spectra,seq,t,b0,b1-1,spec[b0:b1].sum()/amp**2)
 assert err<1.e-6 and rel<1.e-5
 emit(None,seq,n,seed,cap,band,steps,*ans[3:14],ans[-1])
print('id n seed cap band steps energyErr W workErr sourceNorm impulse velocityRMSnz ratio localRMSnz mismatch onShellRel meanErr uv')
with open('path.log','w') as path,open('spectrum.log','w') as spectra:
 print('id z E energyErr W workErr sourceNorm impulse velocityRMSnz ratio localRMSnz mismatch onShellRel meanErr re1 re2 re50 im1 im2 im50 qmaxFixed qmaxB vFixed vB uv',file=path)
 print('id z lo hi ratio',file=spectra)
 for j,job in enumerate([(1024,255,.25),(2048,255,.25),(2048,256,.25),(1024,255,.125),(1024,255,.25,0),(2048,255,.25,4),(2048,255,.25),(2048,255,.25)]):
  run(j,*job)

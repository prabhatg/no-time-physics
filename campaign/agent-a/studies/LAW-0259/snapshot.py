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
from bath import cooling
b=cooling();N=216
for seed in [274,275]:
 z=np.ascontiguousarray(resample(resample(launch(seed,1),N,axis=1),N,axis=2))
 out=np.zeros((181,15));evolve(N,2*pi/(N*.01),4,180,z,out)
 x,px,y,q=z;ang=np.arctan2(y,x);u=(x*q-y*px)/np.hypot(x,y)
 k=np.fft.fftfreq(N)*N
 w=abs(np.fft.fft2(u,norm='forward'))**2
 assert abs(16*w.sum()/out[-1,0]-out[-1,4])<1e-10
 print('seed angleEnergyEnd Rmean charge kinetic',seed,*['%.10g'%t for t in [sum(out[-1,4:6]),abs(np.mean(np.exp(1j*ang))),out[-1,6],16*w.sum()]])
 k2=np.hypot(k[:,None],k)
 for top in [.5,1.5,5,20,50,100,160]:print('cumulative k/kmin below',top,'%.10g'%(w[k2<top].sum()/w.sum()))
 rng=np.random.default_rng(seed)
 # one site from each of 16x16 tiles
 ids=np.arange(N)*16//N
 samples=[rng.choice(ang[(ids[:,None]==i)&(ids[None,:]==j)]) for i in range(16) for j in range(16)]
 np.savetxt('seed%d.dat'%seed,samples,fmt='%.12e')
 print('fundamental k/H8 redshift 1e2 1e4',*[('%.8g'%(.01*mi/b(0)[1]/r)) for r in (1e2,1e4)])

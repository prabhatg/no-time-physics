import numpy as np,ctypes as c
from scipy.integrate import quad,DOP853
from scipy.signal import resample
from math import pi,sqrt
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
march=c.CDLL('./initial.so').march
march.argtypes=[c.c_int,c.c_double,c.c_int]+[c.c_double]*4+[P]*5
evolve=c.CDLL('./area.so').evolve
evolve.argtypes=[c.c_int,c.c_double,c.c_int,c.c_int,P,P]
mi=10.7819495619;v0=1180484.28888;H=1500**2/(sqrt(3)*2.435e18*mi)
gamma=mi**2/(64*pi*v0**2)
def p(y):return y*y*sqrt(2-y**4)/4
def initial(seed,k0=.01,km=.04,amp=1,N=48):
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
    a,b=rng.standard_normal((2,2))@np.array([1,1j])/sqrt(2)
    r=amp*mi*k0/(2*pi*v0*sqrt(2*pi))
    y[:,i,j]=r*np.array([f.real*a+f.imag*b,df.real*a+df.imag*b])
    y[:,-i,-j]=y[:,i,j].conj()
 return y
def launch(y,k0=.01,N=48):
 Y=.1
 dy,dp=np.fft.ifft2(y,norm='forward').real
 loss=32*quad(lambda x:(3*H+gamma*x**6)*p(x),0,Y)[0]
 state=np.r_[Y+dy.ravel(),sqrt(p(Y)**2-loss/16)+dp.ravel(),0.,0.]
 t0=-quad(lambda x:1/p(x),Y,2**.25)[0]
 log=np.zeros((4096,19));buf=np.zeros(2*N*N)
 cnt=march(N,k0,4,.08,200,t0,1.,state,DOP853.A.copy(),DOP853.B,log,buf)
 assert cnt>0 and log[cnt-1,0]==200
 return state[:-2].reshape(2,N,N),log[:cnt]
def signed(a,mode):
 if mode==0:return a
 if mode==1:return -a
 return a*(1-2*(np.arange(48)%2))[None,:,None]
def audit(a):
 dy=np.fft.ifft2(a[0],norm='forward').real
 # cubic-to-eighth terms in E. Constant, mean and quadratic common.
 r=sum(c0*np.mean(dy**i) for i,c0 in enumerate([0,0,0,-.8+56e-5,-2+70e-4,56e-3,.28,.8,1]))
 v=np.mean(dy*dy)
 T=a[0,1,0]*a[0,0,1]*a[0,1,1].conj()
 return [v,np.mean(dy**3)/v**1.5,T.real/abs(T),T.imag/abs(T),r]
def emit(f,*a):print(*['%.11g'%x for x in a],file=f,flush=True)
def run(seed,n,mode,sub=4):
 a=initial(seed);b=signed(a,mode)
 assert np.array_equal(a[0]*a[1].conj(),b[0]*b[1].conj())
 assert np.array_equal(abs(a),abs(b))
 start,pre=launch(b)
 z=np.ascontiguousarray(resample(resample(start,n,axis=1),n,axis=2))
 out=np.zeros((1801,15));evolve(n,2*pi/(n*.01),sub,len(out)-1,z,out)
 assert np.isfinite(out).all()
 E=out[:,:3].sum(axis=1)
 wt=1-np.abs(np.arange(-100,101))/100
 T=np.arange(300,1101,20);B=np.array([wt@out[i-200:i+1]/100 for i in range(200,1801,40)])
 u,k,g,m,e=B.T[:5];w=(k-u-g/3)/(u+k+g)
 def onset(w):return T[w> -1/3][0] if np.any(w> -1/3) else -1
 data=abs(np.fft.fft2(z[1]))**2;high=abs(np.fft.fftfreq(n))>=.25
 uv=data[high[:,None]|high[None,:]].sum()/data.sum()
 for j,t in enumerate(T):emit(hist,seed,n,mode,sub,t,w[j],e[j],u[j]+k[j]+g[j])
 emit(None,seed,n,mode,sub,*audit(b),pre[-1,1],pre[-1,2],E[0],max(abs(E-E[0])),onset(w),w[-1],uv)
 return w
if __name__=='__main__':
 print('seed n mode sub variance skew bisRe bisIm diffE mean200 sd200 E drift first wFinal uv')
 with open('path.log','w') as hist:
  print('seed n mode sub end w N E',file=hist)
  for seed in [274,275]:
   for n in [144,216]:
    for j in [0,1]:run(seed,n,j)
  run(274,144,2)

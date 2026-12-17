import numpy as np,ctypes as ct
from scipy.integrate import quad,DOP853
from math import pi,sqrt
P=np.ctypeslib.ndpointer(float,flags="C_CONTIGUOUS")
f=ct.CDLL('./evolve.so').calc
f.argtypes=[ct.c_int]+5*[ct.c_double]+5*[P];f.restype=None
mi=10.7819495619;v0=1180484.28888;H=1500**2/(sqrt(3)*2.435e18*mi)
def p(y):return y*y*sqrt(2-y**4)/4
Y=.1
top=2**.25
loss=96*H*quad(p,0,Y)[0]
t0=-quad(lambda y:1/p(y),Y,top,epsabs=1.e-10)[0]
spectrum=open('spectra.log','w')
print('run stage shell count yy pp yp EBplus EBminus EBnull sumEB',file=spectrum)
def spectra(stage,i,n,k0,c,z):
 y,p=z[:2]
 b=z[2:5];e=z[5:8]-.25*c*y**4*b
 def ft(a):return np.fft.fftn(a,axes=(-3,-2,-1),norm='forward')
 m=np.fft.fftfreq(n)*n
 wave=np.array(np.meshgrid(m,m,m,indexing='ij'))
 k=np.sin(wave*2*pi/n)
 k[abs(wave)==n/2]=0
 mag=np.linalg.norm(k,axis=0)
 axis=k/np.where(mag==0,1,mag)
 def helicity(w):
  v=ft(w)
  longitudinal=np.sum(v*axis,axis=0)*axis
  vt=v-longitudinal
  h=1j*np.cross(axis,v,axis=0)
  a,b=(4*np.sum(abs(vt+s*h)**2,axis=0)*(mag!=0) for s in [-1,1])
  return np.array([b,a,16*np.sum(abs(v)**2,axis=0)-a-b])
 Y,P,B,E=map(ft,[y,p,b,e])
 values=[abs(Y)**2,abs(P)**2,(Y*P.conj()).real,*list(helicity(b)+helicity(e)),16*np.sum(abs(E)**2+abs(B)**2,axis=0)]
 shell=np.ceil(np.linalg.norm(wave,axis=0)-1e-5).astype(int)
 for j in range(shell.max()+1):
  w=shell==j
  print(i,stage,j,w.sum(),*['%.11g'%v[w].sum() for v in values],file=spectrum)
def start(n,k0,c,seed):
 r=np.random.default_rng(seed)
 m=np.fft.fftfreq(n)*n
 wave=np.array(np.meshgrid(m,m,m,indexing='ij'))
 k2=np.sum(wave**2,axis=0)
 keep=(k2>0)&(k2<=16.0001)
 a=sorted(tuple(int(round(t[i])) for t in wave) for i in zip(*np.where(keep)))
 def noise():
  z=np.zeros(k2.shape,complex)
  for x in a:
   w=tuple(-u for u in x)
   if x>w:
    z[x]=complex(*r.standard_normal(2))/sqrt(2)
    z[w]=z[x].conjugate()
  return z
 dx=2*pi/(k0*n)
 k=2*np.sqrt(np.sum(np.sin(wave*pi/n)**2,axis=0))/dx
 k[0,0,0]=1
 t=-sqrt(8)/Y;u=k*t
 F=(1-3j/u-3/u**2)*np.exp(-1j*u)
 dF=k*((3j/u**2+6/u**3)*np.exp(-1j*u)-1j*F)
 norm=mi/v0/np.sqrt(2*k*(2*pi/k0)**3)
 def real(a):return np.fft.ifftn(a,axes=(-3,-2,-1),norm='forward').real
 x,b=noise(),noise()
 y=Y+real(norm*(F.real*x+F.imag*b))
 p0=sqrt(p(Y)**2-loss/16)+real(norm*(dF.real*x+dF.imag*b))
 K=np.sin(wave*2*pi/n)/dx
 for i in range(3):K[i][abs(wave[i])==n/2]=0
 mag=np.linalg.norm(K,axis=0)
 h=K/np.where(mag==0,1,mag)
 def project(X):return X-h*np.sum(h*X,axis=0)
 def vacuum():
  return real(project(np.array([noise() for _ in range(3)]))*mi/v0*np.sqrt(mag/(2*(2*pi/k0)**3)))
 B=vacuum();E=vacuum()
 D=E+real(project(np.fft.fftn(.25*c*y**4*B,axes=(-3,-2,-1),norm='forward')))
 return np.ascontiguousarray(np.concatenate((y[None],p0[None],B,D)))
def run(i,n,k0,c,seed,cap,end):
 init=start(n,k0,c,seed)
 out=np.zeros((4096,15))
 snap=np.zeros_like(init)
 spectra(-1,i,n,k0,c,init)
 f(n,k0,c,cap,t0,end,init,DOP853.A.copy(),DOP853.B,out,snap)
 if np.any(snap):spectra(0,i,n,k0,c,snap)
 spectra(1,i,n,k0,c,init)
 rows=out[(out[:,14]>0)|(out[:,0]<0)]
 assert rows[-1,0]==end and np.isfinite(rows).all()
 for row in rows:print(i,*['%.10g'%x for x in row],file=path)
 a=rows[0];b=rows[-1]
 print(i,n,k0,c,seed,cap,end,*['%.10g'%x for x in [a[6],b[6]/a[6],b[10]/a[6],b[11],b[12],b[13],b[1],b[2],b[9],b[14]]],flush=True)
print('i n k0 c seed cap end g0 gain peak div err t25 y sd trace steps')
with open('samples.log','w') as path:
 for i,(n,k,c,seed,cap) in enumerate([(12,.005,1,254,.08),(12,.005,1,255,.08),(12,.005,1,256,.08),(16,.005,1,254,.08),(12,.005,1,254,.04),(12,.005,0,254,.08),(12,.2,1,254,.08),(16,.2,1,254,.08),(12,.2,1,254,.08),(12,.2,0,254,.08)]):
  run(i,n,k,c,seed,cap,330. if i>=8 or k<.1 else 8.)

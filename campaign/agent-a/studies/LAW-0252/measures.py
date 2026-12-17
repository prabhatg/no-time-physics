import numpy as np
from pathlib import Path
import ctypes as ct,sys
from concurrent.futures import ThreadPoolExecutor
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f=ct.CDLL(sys.argv[1]).run
f.argtypes=[ct.c_int,ct.c_int,ct.c_double,ct.c_double,P,P];f.restype=None
x=np.random.default_rng(252541).standard_normal((4096,6))
def run(pair):
 a,m=pair
 out=np.zeros((6*256+1,3))
 f(len(x),256,a,m,x,out)
 out/=len(x)
 work,R,energy=np.trapezoid(out,dx=1/256,axis=0)
 ratio=R/np.trapezoid(out[:,0]**2,dx=1/256)
 return [a,m,ratio,work,out[-1,2]-out[0,2]-2*work]
print('a mass Rweighted work/2 balance')
with ThreadPoolExecutor(4) as pool:
 for r in pool.map(run,[(0,0),(1,0),(10,0),(100,0)]+[(0,m) for m in (200,400,600,800,1200)]):
  print(*['%.10g'%v for v in r],flush=True)
D=np.pi**2*106.75*170**4/30;alpha=.3**2/(4*np.pi);c=2*alpha**2*D/(45*1200**4)
print('EH tau baseline corrected difference maxFieldParameter')
dot=lambda a,b:np.sum(a*b,axis=-1,keepdims=True)
for t in (-5,-3,-2,-1,-.5,-.25,0):
 e=x.reshape(-1,2,3)*np.exp(t)/np.sqrt(6)
 b=e[:,::-1,:]
 u=dot(e,e)-dot(b,b);v=dot(e,b)
 L_E=c*(4*u*e+14*v*b);L_B=c*(-4*u*b+14*v*e)
 source=L_B[:,::-1,:]-3*L_E
 a=(1-np.exp(-2*(t+6)))/2;d=(1-np.exp(-4*(t+6)))/4
 def ratio(e,b):
  return 12*np.mean(dot(e,b)**2)/(2*np.mean(dot(e,b[:,::-1,:])))**2
 init=ratio(e,b);eh=ratio(e+.5*(a+d)*source,b+.5*(a-d)*source[:,::-1,:])
 print(*['%.10g'%v for v in [t,init,eh,eh-init,np.sqrt(dot(e,e).max()*D)*.3/1200**2]])

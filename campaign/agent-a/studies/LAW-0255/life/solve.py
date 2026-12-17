import os,sys
sys.path.insert(0,os.path.abspath("eos"))
os.chdir("eos")
from flow import *
import ctypes as ct,sys
from scipy.integrate import DOP853
from scipy.special import roots_legendre
from concurrent.futures import ThreadPoolExecutor
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f=ct.CDLL(sys.argv[1]).traceRun
f.argtypes=[P]*5+[ct.c_int]*2+[ct.c_double]*7+[P]*3;f.restype=ct.c_int
AA=np.ascontiguousarray(DOP853.A);BB=DOP853.B
m=5.e-12;C=(M*m)**2;G=1500.;unit=G**4/C;be=1/sqrt(6);v0=1180484.28888;mp=10.7819495619
gam0=mp**3/(64*pi*v0*v0*m)
B0=C/bath()[0](bath()[2](159.5))
@lru_cache(None)
def eos(mode):
 if mode==3:
  ts=np.geomspace(.005,2500.,50001)
  bs=106.75*pi**2/30*ts**4
  tr,temp,en=CubicSpline(bs,0*bs),CubicSpline(bs,ts),CubicSpline(ts,bs)
 else:tr,temp,en,_=bath(0,.24) if mode==2 else bath(mode)
 return tr,temp,en,np.ascontiguousarray(tr.x/C),np.ascontiguousarray(np.column_stack((tr.c.T*[C*C,C,1,1/C],temp.c.T*[C**3,C*C,C,1])))

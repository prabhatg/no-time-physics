import sys,os
from math import sqrt,log
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from functools import lru_cache
M=2.435e18; v=1180484.28888; f=sqrt(M*.938272); eps=f/(sqrt(6)*M)
chi=.0755**4;d=.005; seed=2.61716e-6
sys.path.insert(0,os.path.abspath('../eos'))
os.chdir("../eos")
from eos import bath
os.chdir("../screen")
@lru_cache(None)
def cooling(mode=0,size=4001):
 os.chdir('../eos')
 try:tr,_,E,_=bath(mode)
 finally:os.chdir('../screen')
 u=np.linspace(0,log(8/.95),size)
 T=8*np.exp(-u);rho=E(T);F=tr(rho);H=np.sqrt(rho/3)/M
 N=cumulative_simpson(T*E(T,1)/(4*rho-F),x=u,initial=0)
 a=chi/(1+(T/.155)**8);Y=eps*F
 return CubicSpline(N,np.c_[T,H,1+.5*F/rho,Y,a,H[0]*np.exp(-N)/H])
if __name__=='__main__':
 for mode in [-1,0,1]:
  b=cooling(mode)
  for T,H,g,Y,a,q in b(b.x[::400]):
   print('%d %.4f g %.5g F/T^4 %.6g rho/T^4 %.6g q %.5g m/H %.6g mTheta/H %.5g midpointM/H %.5g'%(mode,T,g,Y/eps/T**4,3*(M*H)**2/T**4,q,sqrt(.2825*a*Y/chi)/v/H,sqrt(chi)/f/H,sqrt(.2825*Y/2)/v/H))

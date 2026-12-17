from flow import *
import ctypes as ct,sys,csv
from scipy.integrate import DOP853
lib=ct.CDLL(sys.argv[1])
ptr=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
lib.advance.argtypes=[ptr]*4+[ct.c_int,ptr,ct.c_double,ct.c_double]
lib.advance.restype=ct.c_double
A=np.ascontiguousarray(DOP853.A)
B=np.ascontiguousarray(DOP853.B)
trace,temp,energy,_=bath()
C=3*(M*5e-12)**2
knot=trace.x/C
coeff=np.ascontiguousarray(trace.c.T*[C*C,C,1,1/C])
import pathlib
a=np.loadtxt(pathlib.Path(__file__).with_name('visible.log'),skiprows=1)
r=a[(a[:,1]==1.2)&(a[:,3]==384)&(a[:,2]==0)][0]
v,y,h,b=r[-4:]
extra=(1+y)*h*h+h*v-y*y/4-b
assert abs(extra/b-r[13])<1e-5
print("step T mt b hidden Y V ratio cold_to_plasma extra_to_plasma")
def runstep(dt):
 z=np.array([b,y,v,extra]);x=3400
 for T in (10,3,1):
  stop=float(energy(T))/C
  x+=lib.advance(A,B,knot,coeff,len(knot),z,dt,stop)
  q,p,w,j=z
  assert .9999*stop<q<=stop
  F=float(trace(C*q))/C;h1=hub(q+j,p,w);Q=p-F
  ent=C*(4*q-F)/(3*float(temp(C*q)))
  ratio=(Q**2+w*w+3*h1*Q*w-.5*Q**3-.75*F*Q*Q)*C/(4*ent*target)
  print(*['%.10g'%k for k in [dt,T,x,q,j,p,w,ratio,ratio*target*ent/(q*C),j/q]])
 for T in (.4,.25,.155,.12,.05,.005):
  rho=energy(T);s=(4*rho-trace(rho))/(3*T)
  print('adiabatic',*['%.10g'%k for k in [T,ratio,ratio*target*s/rho,j*C*(s/ent)**(4/3)/rho]])
 return ratio
assert abs(runstep(.32)/runstep(.22)-1)<.001

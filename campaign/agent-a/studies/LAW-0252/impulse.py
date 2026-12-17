from flow import *
import ctypes as ct,sys,csv
from scipy.integrate import DOP853
lib=ct.CDLL(sys.argv[1])
ptr=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
lib.advance.argtypes=[ptr]*4+[ct.c_int,ptr,ct.c_double,ct.c_double]
lib.advance.restype=ct.c_double
A=np.ascontiguousarray(DOP853.A)
B=np.ascontiguousarray(DOP853.B)
C=3*(M*5e-12)**2;u2=1500**4/C
print('sign step T x b Y V h cold_to_plasma yield_to_target')
for mode in [0,-1,1]:
 trace,temp,energy,_=bath(mode)
 knot=trace.x/C;coeff=np.ascontiguousarray(trace.c.T*[C*C,C,1,1/C])
 ratios=[]
 for dt in [.20,.1]:
  z=np.array([u2,4*u2,0.,0.])
  x=0
  for T in (float(temp(C*u2)),170,140,50,10,3,1):
   if x or T==170:
    stop=float(energy(T))/C
    x+=lib.advance(A,B,knot,coeff,len(knot),z,dt,stop)
    assert .92*stop<z[0]<=stop
   q,Y,w,j=z;assert j==0.
   F=float(trace(C*q))/C;h=hub(q,Y,w);Q=Y-F
   ent=C*(4*q-F)/(3*float(temp(C*q)))
   ratio=(Q**2+w*w+3*h*Q*w-.5*Q**3-.75*F*Q*Q)*C/(4*ent*target)
   print(*['%.11g'%k for k in [mode,dt,float(temp(C*q)),x,q,Y,w,h,ratio*target*ent/(q*C),ratio]])
  ratios.append(ratio)
  for T in (.4,.155,.12,.005):
   rho=energy(T);s=(4*rho-trace(rho))/(3*T)
   print('adiabatic',*['%.11g'%k for k in [T,ratio,ratio*target*s/rho]])
 assert abs(ratios[0]/ratios[1]-1)<.01

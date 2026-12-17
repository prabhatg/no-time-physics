import numpy as np,ctypes as c
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
run=c.CDLL('./shell.so').evolve
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
run.argtypes=[c.c_int,c.c_int,P,P]
R=300.
e0=.99945
p0=np.sqrt((e0-(1-.25**4)**2)/16)
def ode(t,z):
 y,p=z
 return [p,y**3*(1-y**4)/4-3*p/(R+t)]
def profile(end):
 return solve_ivp(ode,[0,end],[.25,p0],method='DOP853',rtol=2e-13,atol=2e-15,dense_output=True).sol
F=profile(-4)
up=profile(13)
fall=brentq(lambda t: up(t)[0]-1,10.5,12.5)
v=up(fall)[1]
base=e0-16*v**2
def ini(r):
 h=np.sqrt(R*R-r*r)
 y,p=F(h-R)
 return y,p*R/h
def bump(r,d):
 x=(r-d)/1.5
 u=np.zeros_like(x)
 i=np.abs(x)<1
 a=1/(1-x[i]**2)
 u[i]=-2*x[i]*a*a*np.exp(1-a)
 return u*d*d*ini(d)[1]/(r*r*ini(r)[1])
def evolve(L,d,A,lin):
 r=(np.arange(40*L)+.5)/L
 y,p=ini(r);b=bump(r,d)
 z=np.r_[y,p,np.zeros_like(b),b,np.zeros_like(b),np.zeros_like(b)] if lin else np.r_[y,p+A*b]
 a=np.zeros((52*L+2,8))
 m=run(L,int(lin),z,a)
 t=np.arange(m+1)/(4*L)
 assert sum((a[:m,0]>1)&(a[1:m+1,0]<=1))==1
 line=CubicSpline(t,a[:m+1])
 x=brentq(lambda t: line(t)[0]-1,10.5,12.5)
 s=line(x)
 loss=e0-16*s[1]**2
 rate=-32*v*(line(fall)[3]+3*line(fall)[2]/(R+fall))
 tq=min(d-1.5-1,11.)
 early=t<=tq
 err=np.max(abs(a[:m+1,0][early]-up(t[early])[0]))
 E2,E5,E40=a[-1,3:6]
 return rate,line,np.array([L,d,A,x,loss,base/loss-1,err,s[4]/E2,s[5]/E5,E40,max(a[-1,:3])])
print('base',p0,fall,v,base)
print('L d A t loss geomRel preError flux2 flux5 Etot bal rate JacobiAbs')
for L in [8,16,32]:
 for d in [10.25,9.,16.]:
  rate,line,row=evolve(L,d,0.,True)
  for A in ([0.,.0001,-.0001,.0003,-.0003,.001,-.001] if d<15 else [0.,.001,-.001]):
   if A:_,_,row=evolve(L,d,A,False)
   print(*['%.12g'%x for x in [*row,rate,base+rate*A-row[4]]],flush=True)

import numpy as np
from math import sqrt,log,exp,pi
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,root
M=2.435e27; G=11e9; H=G**2/(sqrt(3)*M);u=H/.005
from flow import bath
tr,T,en,_=bath()
s=(4*11**4-tr(11**4))/(3*T(11**4))
Nrad=log(H/(.05*1.973269804e-7/3.08567758e22)*2.34865e-4/1e9*(3.91*2*pi*pi/45/s)**(1/3))
def out(*v):print(*[x if type(x) is str else '%.12g'%x for x in v],flush=True)
def run(b,C,prep=.2,k0=120,step=.15,delta=.1,full=False,scale=None):
 def g(z):return 1+b*z+C*z**3
 def dg(z):return b+3*C*z**2
 z0=brentq(g,-1e4,0)
 start=z0+prep
 v0=prep*(sqrt(9+12*dg(z0))-3)/2
 def pivot(t,y):return y[0]
 pivot.terminal=True
 def bg(t,y):
  z,p=y
  return p,3*(g(z)-p)
 def sol(fun,t0,t1,Y,events=None,dense=False,tol=1e-10,dt=step):
  r=solve_ivp(fun,[t0,t1],Y,method='DOP853',max_step=dt,rtol=tol,atol=tol*1e-2,dense_output=dense,events=events)
  assert r.success
  return r
 a1=sol(bg,0,300,[start,v0],pivot,True)
 tp=a1.t[-1];vp=a1.y[1,-1]
 assert abs(a1.y[0,-1])<1e-8
 a2=sol(bg,0,14,[0,vp],dense=True)
 def mode(k):
  assert tp+k>log(k0)
  def rhs(t,y):
   z=(a1.sol(t+tp) if t<0 else a2.sol(t))[0]
   return y[1],(3*dg(z)-exp(2*(k-t)))*y[0]-3*y[1]
  end=k+10
  y=sol(rhs,k-log(k0),end,[1-1j*k0,-k0*k0+0j],tol=2e-10).y[0,-1]
  return abs(y/a2.sol(end)[1])**2*(H/(2*pi))**2
 p0=mode(0)
 aa=scale or sqrt(p0/2.1e-9)
 lo=log(mode(-delta)/p0);hi=log(mode(delta)/p0)
 tilt=1+(hi-lo)/(2*delta)
 def F(z):return 1-aa**2/(2*M**2)*(z+b*z*z/2+C*z**4/4)
 zm=brentq(F,1,1e20)
 def late(s,r):
  lp,N,Y,W=r
  z=exp(s)-1;p=exp(lp)
  V=F(z)**2;K=(p*aa/M)**2/6
  h=sqrt(V+K)
  d=exp(s)/p
  return [3*d*(F(z)*g(z)/p-h),d*h,0,0]
 y=sol(late,0,log(1+zm),[log(vp),0,4*u**2,0],dt=step).y[:,-1]
 lp,N,Y,W=y
 if not full:return (tilt-.965)*30,N-Nrad
 K=(exp(lp)*aa/M)**2/6
 h=sqrt(K)
 out('fit a b C',aa,b,C,'power tilt running N',p0/aa**2,tilt,(lo+hi)/delta**2,N)
 out('start Npre vp root_eV vacuum_GeV mass_eV K h acceleration/H02',tp,vp,z0*aa,zm*aa/1e9,sqrt(1.5)*H*aa*g(zm)/M,K,h,-2*K)
 for k in [-6,-4,-2,1.2]:
  out('ln_k P/fit',k,mode(k)/p0*exp(.035*k))
 lam=3*H**2*(C/aa**2-b**2/(4*M**2))
 out("quartic absolute, cutoff threshold ratio, unit ratio cutoff eV",lam,lam*G**2/(16*pi**2*H**2*b),4*pi*H*sqrt(b/lam))
 return aa,tilt,N,p0/aa**2
out('H u Nrad',H,u,Nrad)
f=root(lambda t:run(t[0],exp(t[1])),[.017,log(.0001)],tol=1e-7)
assert f.success
b,C=f.x[0],exp(f.x[1])
aa,_,_,_=run(b,C,full=True)
for options in [dict(prep=.025,k0=400,step=.075,delta=.05),dict(k0=700,delta=.2)]:
 a,t,n,p=run(b,C,full=True,scale=aa,**options)
 assert abs(t-.965)<.001 and abs(n-Nrad)<.1 and abs(p/2.1e-9-1)<.01
for factor in [.5,2]:
 out('C stress',factor)
 run(b,C*factor,full=True,scale=aa)

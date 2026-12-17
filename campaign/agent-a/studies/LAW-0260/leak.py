from release import *
from scipy.special import kn
from scipy.integrate import quad
from flint import arb as A,ctx
# Temperatures expressed in mI. Energies in mI^4 and time in inverse H_SM(mI).
B=pi*pi/30
def gas(t,g=1):
 x=1/t
 n=t*kn(2,x)/(2*pi*pi)
 P=n*t
 E=(x*kn(1,x)+3*kn(2,x))*t*t/(2*pi*pi)
 cv=(x*x*kn(0,x)+5*x*kn(1,x)+12*kn(2,x))*t/(2*pi*pi)
 return B*g*t**4+E,B*g*t**4/3+P,4*B*g*t**3+cv,n
def run(m,initial,xd,mult=1.,block=.5,step=.05):
 Hm=pi*sqrt(gs/90)*m*m/M;Ga=m**3/(32*pi*f*f)
 r=Ga/Hm*4*.08**2/pi**2*mult
 def rhs(N,y,split):
  T,A,W=y
  E,P,D,n=gas(A,1 if split else 1+gs)
  U=B*gs*T**4 if split else 0.
  H=sqrt((U+E+W)/(B*gs))
  td=(max(W,0.)/(B*gs))**.25
  heat=r*max(0.,1-4*(block*td)**2)**1.5*(n-gas(td)[-1])/H
  dA=(-3*(E+P)-heat)/D
  return [-T if split else dA,dA,heat-4*W]
 def end(N,y):return y[0]-1/xd
 end.terminal=True
 z=solve_ivp(lambda n,y:rhs(n,y,False),[0,6],[2,2,initial*B*gs*16],events=end,method='DOP853',max_step=step,rtol=1e-10,atol=1e-18)
 assert z.success and z.status==1
 s=solve_ivp(lambda n,y:rhs(n,y,True),[z.t[-1],6],z.y[:,-1],method='DOP853',max_step=step,rtol=1e-10,atol=1e-18)
 assert s.success
 T,X,W=s.y[:,-1];R=W/(B*gs*T**4);a=(X/T)**4*C/gs
 return r,R,a,mirror*R,a+mirror*R,(2/(T*exp(6))) # initial to final T ratio after redshift
for m,initial in [(9059.32,6.21e-7),(9032.08,4.35e-6)]:
 for xd in [1,2,3,20]:
  for mult in [0.,.3,1.,3.]:
   r=run(m,initial,xd,mult)
   rr=run(m,initial,xd,mult,step=.025)
   assert max(abs(np.array(r)-rr))<1e-6
   print('m xd mult r W/V axion mirror sum Tscale',m,xd,mult,*['%.9g'%x for x in rr])
ctx.prec=192
I=quad(lambda x:x**4*kn(2,x),0,np.inf)[0]
assert abs(I-7.5*pi)<1e-8
for m in [A('9032.08'),A('9059.32')]:
 p=A.pi();g=A('106.75');mp=A('.938272')
 r=m*4*A('.08')**2/(32*p**3*mp)/(p*(g/90).sqrt())
 val=r*15/(g*p**4)*15*p/2
 print('analytic negligible heating no inverse, r W/V',r.str(10),val.str(10))

import os,sys
sys.path.insert(0,os.path.abspath('eos'));os.chdir('eos')
from eos import bath
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from scipy.special import kn
import numpy as np
from math import pi,sqrt,exp
G=2.435e18;m=10.7819495619;v=1180484.28888
ga=m**3/(32*pi*v*v);gv=ga/2
def n(t):return m*m*t*kn(2,m/t)/(2*pi*pi)
def emit(*s):print(*['%.11g'%v for v in s])
print('mode factor fraction step lastRelaxationT Nend T Ratio deltaN entropyGain maxEnergyResidual')
def run(mode,rate,z,step):
 trace,temp,en,_=bath(mode)
 b0=float(en(10));U=b0/(1-z)
 def params(N,y):
  u,w=y[:2]; b=max(u-w,1e-18)*U*exp(-4*N);a=max(w,1e-21)*U*exp(-4*N)
  T=float(temp(b)); t=(a*30/pi**2)**.25
  H=sqrt((b+a)/3)/G;F=float(trace(b))
  r=rate*m*ga*gv/(ga+gv)/H
  return b,a,F,T,t,r
 def rhs(N,y):
  b,a,F,T,t,r=params(N,y)
  if T<=0:raise ValueError('bath')
  Q=r*(n(T)-n(t))
  return np.array([F,Q,(-4*(b+a)+F)*exp(-4*N),Q*(1/t-1/T)*exp(-N)])*exp(4*N)/U
 def stop(N,y):return params(N,y)[3]-.01
 stop.terminal=True;stop.direction=-1
 def freeze(N,y):
  b,a,F,T,t,r=params(N,y)
  return r*(3*n(T)+m**3/(2*pi*pi)*kn(1,m/T))/(4*pi*pi*T**4/30)-1
 freeze.direction=-1
 s=solve_ivp(rhs,[0,12],[1,z,1,0],events=[stop,freeze],rtol=2e-8*step,atol=[1e-10*step,1e-12*step,1e-15*step,1e-13*step],method='Radau',max_step=step)
 assert s.success and s.t_events[0].size
 def entropy(N,y):
  b,a,F,T,t,r=params(N,y)
  return ((4*b-F)/T+4*a/t)*exp(3*N)/(3*U)
 ini=entropy(0,s.y[:,0]);N=s.t[-1];end=entropy(N,s.y[:,-1])
 b,a,F,T,t,r=params(N,s.y[:,-1])
 err=max(abs(s.y[2]-s.y[0]*np.exp(-4*s.t)))
 assert err<1e-5 and abs(end-ini-s.y[3,-1])<1e-5*ini
 emit(mode,rate,z,step,params(s.t_events[1][-1],s.y_events[1][-1])[3] if s.t_events[1].size else -1,N,T,t/T,4/7*(t/T)**4,end/ini,err)
for mode in (0,1,-1):
 for rate in ([1,1e-4,1e-8,0] if mode==0 else [1]):
  for z in (1e-6,.5,2/3):
   for step in ([.08,.025] if rate==1 and mode==0 else [.04]):run(mode,rate,z,step)

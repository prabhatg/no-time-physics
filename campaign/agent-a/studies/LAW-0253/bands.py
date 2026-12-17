import numpy as np
from scipy.integrate import solve_ivp
def run(e,k,step):
 def rhs(t,x):
  y=(1-np.sqrt(e)*np.cos(t))**.25
  r=k*y**3*np.sqrt(e)*np.sin(t)/4
  f,D=x[:6].reshape(2,3)
  return np.r_[D,-f*(k*k+np.array([(7*y**6-3*y*y)/4,r,-r])),1.]/y**3
 s=solve_ivp(rhs,(0,2*np.pi),np.r_[1.,1.,1.,0.,0.,0.,0.],rtol=1.e-11,atol=1.e-13,max_step=step,method='DOP853')
 def second(t,x):
  return rhs(t,x)
 w=solve_ivp(second,(0,2*np.pi),np.r_[0.,0.,0.,1.,1.,1.,0.],rtol=1.e-11,atol=1.e-13,max_step=step,method='DOP853')
 a,b=s.y[:6,-1].reshape(2,3);c,d=w.y[:6,-1].reshape(2,3)
 period=s.y[-1,-1]
 return [e,k,step,period,max(abs(a*d-b*c-1)),*(a+d),*(np.arccosh(np.maximum(1,abs(a+d)/2))/period)]
for e in [.5,.95,.8,.25,.1,.01]:
 for k in [0,.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1]:
  for step in [.16,.08]:
   print(*['%.11g'%x for x in run(e,k,step)],flush=True)

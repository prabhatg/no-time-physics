from rates import *
from scipy.special import logsumexp
from scipy.optimize import brentq
def refined(pair):
 r,a0,b0=pair
 def val(g):return case(r,g,0,.12,10.)[7]-1
 g=brentq(val,a0,b0,xtol=5e-6)
 return r,g
def slopes(s):
 r,g=s
 def diff(f,q=.001):
  return log(f(1+q)/f(1-q))/log((1+q)/(1-q))
 def Y(t,u,v):return case(r*t,g*u,0,.14,10.,G=1500*v)[7]
 dB=diff(lambda t:Y(t,1,1));dG=diff(lambda t:Y(1,1,t));dg=diff(lambda t:Y(1,t,1))
 return [r,g,1/g,b.mp/(2*np.pi*b.m*g),dg,dG,dB,.01/abs(dg),*(case(r,g,m,.14,10.)[7] for m in [0,-1,1,2]),case(r,-g,0,.14,10.)[7],case(r,g,0,.075,10.)[7],case(r,g,0,.18,25.)[7]]
def brackets(data):
 return [(x[0],x[1],y[1]) for x,y in zip(data,data[1:]) if x[0]==y[0] and (x[7]-1)*(y[7]-1)<0]
def report(data):
 for r in [0,.5,1]:
  a=data[data[:,0]==r]
  E=-.5*(np.log(a[:,7])/.10)**2
  print('r min max crossings logScore10',r,min(a[:,7]),max(a[:,7]),sum((a[:-1,7]-1)*(a[1:,7]-1)<0),logsumexp(E)-np.log(len(a)))
  print('every_other_logScore10',logsumexp(E[::2])-np.log(len(E[::2])))
if __name__=='__main__':
 data=np.loadtxt('rates.log',skiprows=1)
 report(data)
 with ThreadPoolExecutor(3) as pool:
  list0=brackets(data)
  targets=list(pool.map(refined,list0))
  with open('cross.log','w') as f:
   print('r rate tau breaths dRate dG dB linearHalfWidth center minus plus wide cascade fine early',file=f)
   for row in pool.map(slopes,targets):save(f,row)
  for g in [7.4,1/.135]:
   print('B_estimate',g,case(1,g,0,.12,10.)[7])
  with open('cascade.log','w') as f:
   for row in pool.map(call,((r,-g) for r in (1,.5,0) for g in np.logspace(-1,4,101))):save(f,row)
  alt=np.loadtxt('cascade.log')
  report(alt)
  print('cascade brackets',brackets(alt))
  with open('low.log','w') as f:
   for row in pool.map(call,((0,g,0,.15,0.,G) for G in [11,10.810429] for g in np.logspace(-2,2,41))):save(f,row)
  low=np.loadtxt('low.log')
  for G in [11,10.810429]:
   s=low[low[:,5]==G]
   tr,temp,*_=b.eos(0)
   f=tr(G**4)/G**4
   T=temp(G**4)
   Y=(1-f/4)*G**4/b.C*T/b.target
   rate=s[:,1]
   flat=Y*abs((3+(1-f)*rate/(rate-1j))/(4-f))**2
   print('G sudden low min max single_control_rel_error',G,Y,min(s[:,7]),max(s[:,7]),max(abs(s[:,7]/flat-1)))
   print('low brackets',brackets(s))

"""Shooting weak scale K at fixed g1, top and Higgs. sm.py excerpt from LAW-0380."""
from sm import *
from math import exp
rep={'W':([0,2,0],[0,2,0]),'G':([0,0,3],[0,0,3]),
     'Q':([.2,3,2],[1/60,.75,4/3]),'U':([1.6,0,1],[4/15,0,4/3]),
     'D':([.4,0,1],[1/15,0,4/3]),'L':([.6,1,0],[3/20,.75,0]),
     'E':([1.2,0,0],[.6,0,0]),'S':([0,0,0],[0,0,0])}
def evolve(X,ms,U=MP,t=172.1,order=2):
 X=np.array(X)
 b=np.zeros(3)
 B=np.zeros((3,3))
 for m,k in sorted([(v,k) for k,v in ms.items()]+[(U,'~')]):
  def beta(l,x):
   v=flow(l,x)
   g=x[:3]
   v[:3]+=loop*g**3*(b+loop*B@(g*g))
   if order==1: v[:3]=loop*g**3*(np.array([4.1,-19/6,-7])+b)
   return v
  if m>t:
   sol=solve_ivp(beta,[0,log(m/t)],X,method='DOP853',rtol=2e-11,atol=2e-13)
   assert sol.success
   X=sol.y[:,-1]
  if k=='~': break
  I,c=map(np.array,rep[k])
  b+=2*I/3
  B+=2*np.outer(I,c)+np.diag(I*[0,20/3,10])
  t=m
 return X
def calc(ms,d=(0,0),U=MP,t=172.1,z=.118,f='flat',order=2,match=(0,0)):
 X=np.array(weak(t,125.13,z))
 X[1:3]/=np.sqrt(1+np.array(d))
 H=evolve(X,ms,U,t,order)
 I=np.full(3,6.)
 for k,m in ms.items():
  x=(m/U)**2
  I+=np.array(rep[k][0])*{'flat':1.,'heat':exp(-x),'pole':1/(1+x)}[f]
 K=H[:3]**-2
 C=K[0]/I[0]
 return K[1:]-C*I[1:]*(1+np.array(match)),C,H,X
def solve(ms,**kw):
 # trust region in ln K to keep perturbative solutions
 from scipy.optimize import least_squares
 def fn(u): return calc(ms,np.expm1(u),**kw)[0]
 sol=least_squares(fn,[0.,0.],bounds=([-.55,-.75],[2.,2.]),gtol=1e-11,xtol=1e-12)
 if max(abs(sol.fun))>1e-7:
  return None
 return np.expm1(sol.x)
def split(**kw):
 def fn(u):return calc(dict(zip('WG',10**u)),**kw)[0]
 sol=root(fn,[9.36,15.02],tol=1e-10)
 assert max(abs(sol.fun))<1e-8
 ms=dict(zip('WG',10**sol.x))
 assert min(ms.values())>1e3 and max(ms.values())<kw.get('U',MP)
 return ms
def spec(k,U=MP):
 m=sqrt(246.22*U)
 if k=='linked':return dict(W=m,G=sqrt(m*U))
 return dict.fromkeys(k,m)
def show(*x): print(' '.join('%.7g'%i if type(i)!=str else i for i in x))
if __name__=='__main__':
 # conditional weak predictions. if the physical branch terminates, test the target directly
 show('K target',*(np.array(weak(172.1,125.13,.118))[:3]**-2))
 for k in ['','S','W','G','WG','Q','QUDLE','linked']:
  ms=spec(k)
  err,C,H,X=calc(ms)
  show('UV residual at data',k or 'bare',*err)
  ds=solve(ms)
  if ds is None:
   show('unresolved outside search box',k or 'bare')
  else:
   _,C,H,X=calc(ms,ds)
   show('forecast',k or 'bare',*(ds*100),C,*X[1:3],.6*X[0]**2/(.6*X[0]**2+X[1]**2))
 for kw in [{},{'order':1},{'f':'heat'},{'f':'pole'},{'z':.1171},{'z':.1189},
            {'t':171.5},{'t':172.7},{'U':MP/2},{'U':2*MP}]+[dict(match=p) for p in product([-.01,.01],repeat=2)]:
  ms=split(**kw)
  _,C,H,_=calc(ms,**kw)
  show('split',str(kw),*ms.values(),C,*H[3:])
  for k in ('WG','linked'):
   masses=spec(k,kw.get('U',MP))
   d=solve(masses,**kw)
   if d is None: show('outside',k,str(kw))
   else: show('sensitivity',k,str(kw),*(100*d))
 def at(l):return solve(dict.fromkeys('WG',10.**l))
 for l in [3,6,9,12,14,16,18,19]:
  d=at(l)
  if d is not None: show('common',l,*(100*d))
 # balance opposite errors directly with no box on positive K
 def bal(u):
  q=u[1]
  return calc(dict.fromkeys('WG',10.**u[0]),[(1+q)**-2-1,(1-q)**-2-1])[0]
 sol=root(bal,[14,.04])
 assert max(abs(sol.fun))<1e-8
 show('balanced gauge errors log10M |dg/g|',*sol.x)

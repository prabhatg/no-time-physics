from bath import *
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from math import cos,sin,hypot,atan2
def end(b,t):return brentq(lambda n:b(n)[0]-t,0,b.x[-1])
def line(s,k=0,drag=0,x=seed,mode=0,ref=1,linear=False):
 b=cooling(mode,4000*ref+1)
 N4,N1=[end(b,t) for t in [4,1]]
 def force(n,z):
  T,H,g,Y,a,q=b(n);p,u=z
  R=hypot(chi+a,Y)
  j=.2825*p;sd=0.;cd=1.
  if not linear:
   j=d*(7*sin(7*p)+8*sin(8*p))/2
   D=d*(sin(3.5*p)**2+sin(4*p)**2)
   sd=sin(D);cd=cos(D)
   R=hypot(chi+a*cd,Y+s*a*sd)
  return [u,-(g+drag)*u-(k*q)**2*p+a*j*(s*Y*cd-chi*sd)/(v*v*H*H*R)]
 def hit(n,z):return .001-abs(z[0])
 hit.terminal=True
 sol=solve_ivp(force,[0,N1],[x,0.],rtol=2e-8/ref**3,atol=1e-16/ref**3,events=hit,max_step=.01/ref,method='DOP853',dense_output=True)
 assert sol.success
 if k==0 and drag==0 and x==seed and mode==0 and ref==2 and not linear:
  n=np.linspace(0,min(sol.t[-1],end(b,2.8)),901)
  np.savetxt('path%d.dat'%s,np.c_[b(n)[:,0],sol.sol(n)[0]/seed],fmt='%.9g')
 return [*sol.sol(N4),b(sol.t[-1])[0] if sol.status else 0.,sol.y[0,-1],max(abs(sol.y[0])),sol.t[-1]]
print('s k8 drag seed mode linear phi4 u4 ThitOrZero phiEnd peak Nend maxChange4OverSeed dT')
for s in [1,-1]:
 for k,drag,x,mode,lin in [(0,0,seed,0,False),(0,0,seed,0,True),(1,0,seed,0,True),(10,0,seed,0,True),(100,0,seed,0,True),(0,1,seed,0,False),(0,100,seed,0,False),(0,0,seed,-1,False),(0,0,seed,1,False),(0,0,seed/10,0,False),(0,0,seed*10,0,False),(0,0,0,0,False)]:
  r,t=[line(s,k,drag,x,mode,ref,lin) for ref in [1,2]]
  print(s,k,drag,x,mode,lin,*['%.9g'%a for a in (*t,abs(r[0]-t[0])/seed,abs(r[2]-t[2]))],flush=True)
  assert abs(r[2]-t[2])<.001*max(t[2],1)
  if k==drag==mode==0 and x==seed:assert (t[2]>1)==(s>0)
def patch(x,s,gamma,ref):
 b=cooling()
 n4=end(b,4)
 def ode(n,y):
  T,H,g,Y,a,q=b(n);p,u=y.reshape(2,-1)
  j=d*(7*np.sin(7*p)+8*np.sin(8*p))/2
  D=d*(1-(np.cos(7*p)+np.cos(8*p))/2)
  sd=np.sin(D);cd=np.cos(D);R=np.hypot(chi+a*cd,Y+s*a*sd)
  return np.r_[u,-(g+gamma)*u+a*j*(s*Y*cd-chi*sd)/(v*v*H*H*R)]
 z=solve_ivp(ode,[0,n4],np.r_[x,0*x],rtol=1e-8,atol=1e-12,method='DOP853',max_step=.01/ref)
 assert z.success
 return z.y[:len(x),-1]
print('seed drag s meanCosK R pabs10 50 90 maxRefine')
for i in [274,275]:
 x=np.loadtxt('seed%d.dat'%i)
 for g in [0,1,100]:
  pair=[]
  for s in (1,-1):
   a,y=[patch(x,s,g,r) for r in [1,2]]
   pair.append(y)
   print(i,g,s,*['%.9g'%t for t in [np.mean((np.cos(7*y)+np.cos(8*y))/2),abs(np.mean(np.exp(1j*y))),*np.quantile(abs(np.angle(np.exp(1j*y))),[.1,.5,.9]),max(abs(y-a))]])
  np.savetxt('patch%d_%d.dat'%(i,g),np.c_[x,*pair],fmt='%.10g')
  print('rmsPairShift %.9g'%np.mean(np.angle(np.exp(1j*(pair[0]-pair[1])))**2)**.5)

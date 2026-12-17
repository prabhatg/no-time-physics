import numpy as np
from scipy.special import xlogy
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
# GeV units. R is normalized energy, J the dimensionless time-integrated R.
mi=10.7819495619;E=mi/2;G=1500;span=1026.85919865;D=span/mi
e=E*np.arange(1.,4)/2
g=e**2*E/(2*np.pi**2)
a=1/137;me=.000511
columns=np.loadtxt('columns.dat',skiprows=1)
energies={int(row[0]):G**4*row[3]/span for row in columns}
eg=np.tile(e,3); q=np.repeat([0,-1,1],3);gg=np.tile(g,3);sign=np.repeat([1,-1,-1],3)
def entropy(x):
 return np.sum(gg*(-xlogy(x,x)+sign*xlogy(1+sign*x,1+sign*x)),axis=-1)
def equilibrium(rho):
 def occ(t):return np.exp(-eg/t)/(1-sign*np.exp(-eg/t))
 t=brentq(lambda t:(eg*gg)@occ(t)-rho,.01,1000)
 return t,occ(t)
def state(rho,kind):
 x=np.zeros(9)
 x[:3]=np.array([[0,1,0],[.5,0,.5]][kind])*rho/(E*g)
 return x
def reactions():
 A=[];B=[];rates=[]
 def add(left,right,coeff):
  A.append(np.bincount(left,minlength=9));B.append(np.bincount(right,minlength=9))
  rates.append(coeff)
 for i in range(3):
  for j in range(3):add([i,j],[3+i,6+j],g[i]*g[j]/2)
 for s in (3,6):
  for i,j,k,l in [(0,2,1,1),(2,0,1,1),(1,2,2,1),(1,0,0,1)]:
   add([s+i,j],[s+k,l],g[1]**2)
 for s in (3,6):
  add([s+2,0],[s+1,0,0],g[1]**2)
  add([s+2,1],[s+2,0,0],g[1]**2)
 return np.array(A),np.array(B),np.array(rates)
A,B,R=reactions();S=(B-A).T
assert np.max(abs(eg@S))<1e-13 and max(abs(q@S))==0
pairs=e[:,None]*e[None,:]
def kernel(m2,M):
 # Gauss-Legendre quadrature from threshold to 2, uniformly in relative angle
 X,W=M
 lo=np.minimum(2,2*m2/pairs)
 v=lo[...,None]+(2-lo[...,None])*(1+X)/2
 z=np.minimum(1,2*m2/(pairs[...,None]*v));b=np.sqrt(1-z)
 K=np.pi*a**2/pairs[...,None]*((3-b**4)*np.log((1+b)**2/z)-2*b*(2-b**2))
 return (2-lo)*(K@W)/4
def screen(x):
 return 4*np.pi*a*np.sum(g*(x[:3]+.5*(x[3:6]+x[6:]))/e)
def gas(case=2,kind=0,mode='pair',boost=1,N=24,reg=1):
 rho=energies[case];x=state(rho,kind)
 M=np.polynomial.legendre.leggauss(N)
 coeff={'null':(0,0),'pair':(0,0),'elastic':(1,0),'chem':(1,a),'fast':(1,1)}[mode]
 def rates(y):
  k=kernel(me**2+reg*max(screen(y),0),M)
  t=R*np.r_[k.ravel(), np.repeat(coeff,[8,4])*k[1,1]]
  y=y.clip(0);u=(1+sign*y).clip(0)
  t=t*(mode!='null')
  return t*np.prod(y**A*u**B,axis=1),t*np.prod(y**B*u**A,axis=1)
 def fun(t,y):
  p,m=rates(y);return D*(S@(p-m))/gg
 tt=boost*np.r_[0,np.geomspace(1e-8,1,80)]
 sol=solve_ivp(fun,(0,boost),x,t_eval=tt,method='BDF',atol=1e-13,rtol=2e-10,max_step=.05*boost)
 assert sol.success
 data=sol.y.T
 assert data.min()>-1e-11 and data[:,3:].max()<1
 data=data.clip(0)
 sk=entropy(data)
 energy=max(abs((data*gg)@eg/rho-1));charge=max(abs((data*gg)@q))*E/rho
 assert energy<1e-8 and charge<1e-8 and min(np.diff(sk))>-1e-8
 if mode in ['pair','elastic']:assert max(abs(data@gg*E/rho-1))<1e-8
 end=data[-1];pf,pb=rates(end)
 rev=pf+pb
 residual=sum(abs(pf-pb))/sum(rev) if sum(rev)>0 else -1
 flux=fun(0,end)
 mask=(pf>0)&(pb>0)
 dS=D*sum((pf[mask]-pb[mask])*np.log(pf[mask]/pb[mask]))
 support=(end>0)
 entropyDot=(gg*np.log(np.where(support,(1+sign*end)/np.where(support,end,1),1)))@flux
 assert abs(dS-entropyDot)<1e-7
 T,eq=equilibrium(rho)
 return [case,kind,mode,boost,N,reg,rho,(eg[3:]*gg[3:])@end[3:]/rho,screen(end)**.5,sk[0],sk[-1],sk[-1]/entropy(eq),end@gg*E/rho,eq@gg*E/rho,T,np.max(abs(end-eq)),residual,dS,energy,charge,*end[:6]]
if __name__=='__main__':
 print('id split model durations nodes regulator rho chargeEfrac mu S0 S Sratio Nratio Nthermal Tbin maxOccDiff fluxResidual Sdot energyErr chargeErr g1 g2 g3 f1 f2 f3')
 def out(*args,**kw):
  row=gas(*args,**kw)
  print(*[v if type(v)==str else '%.10g'%v for v in row],flush=True)
 print('ranks',*[np.linalg.matrix_rank(S[:,:n]) for n in (9,17,21)])
 for mode in ('pair','elastic','chem','fast','null'):
  for kind in (0,1):out(2,kind,mode)
 for kind in (0,1):
  for N in (48,96):out(2,kind,N=N)
  out(2,kind,N=96,reg=0)
  out(2,kind,boost=300)
  out(2,kind,'fast',boost=300)
 for case in energies:
  if case not in [2,8]:out(case)

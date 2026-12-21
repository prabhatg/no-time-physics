"""Conditional scalar run and gauge-only Pati-Salam comparison per extension."""
from running import *
# complex scalars, Weyl fermions. R,L,4. no PS Yukawa terms
A=np.array([2.,2.,4.])
b=-11*A/3
B=np.diag(-34*A*A/3)
for n,T,c,w in [(3,[2,0,1],[.75,0,15/8],1),(3,[0,2,1],[0,.75,15/8],1),
                (1,[1,1,0],[.75,.75,0],0),(1,[2,0,1],[.75,0,15/8],0)]:
 T=n*np.array(T)
 b+=(2 if w else 1)*T/3
 B+=(2 if w else 4)*np.outer(T,c)+(10/3 if w else 2/3)*np.diag(A*T)
assert np.allclose(b,[-7/3,-3,-31/3])
def integrate(F,start,ratio):
 s=solve_ivp(F,[0,log(ratio)],start,method='DOP853',rtol=2e-10,atol=1e-12)
 assert s.success
 return s.y[:,-1]
def ps(z,t,order):
 def residual(u):
  M,U=10**u
  i,j,k=evolve(weak(t,125.13,z),{},M,t,min(order,2))[:3]**-2
  def F(l,K):return -2*loop*(b+(loop*B@(1/K) if order==3 else 0))
  R,L,H=integrate(F,[(5*i-2*k)/3,j,k],U/M)
  return [R-L,H-L]
 sol=root(residual,[13.,15.5])
 assert max(abs(sol.fun))<1e-8
 return 10**sol.x
# Spectral inputs (1208.1030), y_nu^2/y_t^2=n. SM 2-loop plus extra one-loop.
def sing(l,X):
 a,b,c,y,H,v,p,s=X
 D=flow(l,X[:5])
 D[3]+=loop*y*v*v
 D[4]+=loop*(4*v*v*H+2*p*p-2*v**4)
 return np.r_[D,loop*v*(-.45*a*a-9*b*b/4+3*y*y+2.5*v*v),
   loop*p*(6*y*y+2*v*v-.9*a*a-4.5*b*b+12*H+6*s+8*p),loop*(8*p*p+18*s*s)]
def masses(n,M,U,z,unify=False,g=.52):
 x=weak(172.1,125.13,z)
 init=evolve(x,{},U)[:3]
 def down(G):
  X=[*G,2*g/sqrt(n+3),4*g*g*(n*n+3)/(3+n)**2]
  if n:
   Y=integrate(sing,[*X,X[3]*sqrt(n),8*g*g*n/(n+3),8*g*g],M/U)
   X=Y[:5].copy()
   X[4]-=Y[6]**2/Y[7]
  return integrate(flow,X,172.1/(M if n else U))
 if unify: G=np.full(3,g)
 else:
  sol=root(lambda G:down(G)[:3]-x[:3],init)
  assert max(abs(sol.fun))<1e-7
  G=sol.x
 X=down(G)
 # matched proxies anchored to weak data, tree slope away from anchor
 return [172.1+246.22/sqrt(2)*(X[3]-x[3]),sqrt(max(0,125.13**2+2*246.22**2*(X[4]-x[4]))),*X[:3]]
if __name__=='__main__':
 show('PS b and B',*b,*B.flatten())
 for order in [1,2,3]:
  for t,z in [(172.1,.118),*product([171.5,172.7],[.1171,.1189])]:
   show('PS',order,t,z,*ps(z,t,order))
 for mode in [True,False]:
  for z in ([.118] if mode else [.1171,.118,.1189]):
   for U in [1e16,1e17]:
    show('minimal',str(mode),U,z,*masses(0,0,U,z,mode))
 for M in [1e4,1e10,1e14]:
  for U in [1e16,1e17]:
   def H(n):return masses(n,M,U,.118)[1]-125.13
   if H(0.001)*H(3)<0:
    n=brentq(H,.001,3)
    for z in [.1171,.118,.1189]:
     show('portal Higgs fit',M,U,n,z,*masses(n,M,U,z))
   else:show('portal no bracket',M,U,H(.001),H(3))
 # Heavy neutrino spectral weight without portal, integrated out at U.
 for n in [1,1.5,2]:
  for z in [.1171,.118,.1189]:
   X=weak(172.1,125.13,z)
   U=1e17
   G=evolve(X,{},U)[:3]
   def down(q):
    return integrate(flow,[*q,1.04/sqrt(n+3),4*.52**2*(n**2+3)/(3+n)**2],172.1/U)
   fit=root(lambda q:down(q)[:3]-X[:3],G)
   assert max(abs(fit.fun))<1e-8
   V=down(fit.x)
   show('neutrino no portal',n,z,172.1+246.22/sqrt(2)*(V[3]-X[3]),sqrt(125.13**2+2*246.22**2*(V[4]-X[4])))

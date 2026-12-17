from split import *
P=A(1)/3
def score(k,M,g,match):
 T,D=cost(k,M,g)
 loss=(32+6*k if match else 0)
 return T+P,D-loss*exact(2,top(2,g))[1]/84
def solve2(k,M,match):
 G=solve(lambda x:B-score(k,M,x,match)[0],1,128,121)
 return G,score(k,M,G,match)[1]
def stressrows(k,M,g):
 for i,(a,c,d) in enumerate(rows):
  yield A(a),top(i,g),A(5*d)/30,A(c-2*d)/30
 for m,r,n in visible:
  a,u,_,_=sample(m,r,g)
  yield a,u,A(n)/6,A(0)
 yield 4*M*M,4*M*M+12/g,A(k)/6,A(0)
def shear(k,M,g,Q):
 # X(Q)=1-Q/B integral T/(t+Q). J5 from J3 recursion
 J=P*((1+Q)/Q).log()
 for a,b,c,d in stressrows(k,M,g):
  y=(1-a/b).sqrt()
  l=y.atanh()
  h=(1+a/Q).sqrt()
  f=2*l-2*h*(y/h).atanh()
  z=(1+a/Q)*f-2*a/Q*(l-y)
  if c!=0:J+=c*z
  if d!=0:J+=d*((1+a/Q)*z-2*a/Q*(l-y-y**3/3))
 return 1-Q*J/B
def cross(k,M,g,paired):
 def gate(x):
  Q=x*x
  a=shear(k,M,g,Q);b=shear(k,M,g,4*Q)
  # minimax relative to the fitted common normalization
  if paired:return b-4*a+3-A('.05')
  return (a-b)/(a+b)-A('.01')
 lo=A('.0001');hi=A('.3')
 assert gate(lo)<0<gate(hi)
 for _ in range(29):
  mid=(lo+hi)/2
  v=gate(mid)
  if v>0:hi=mid
  elif v<0:lo=mid
  else:break
 assert gate(lo)<0<gate(hi)
 return lo.union(hi)/MP
def charge(k,M,G,Q,match):
 s=calc(cut(top,G),lambda t,T,J:J/(t+Q))
 change=32+6*k if match else 0
 a=A(8);u=top(2,G);v=(1-a/u).sqrt()
 def f(y,an):
  t=a/(1-y*y)
  return 2*a*y**4*(A(change)/3)/((1-y*y)**2*(t+Q))
 y=C.integral(f,0,v,rel_tol=1e-22,abs_tol=1e-22)
 assert y.imag.contains(0)
 s-=y.real
 for a,r,n in visible:s+=n*value(-Q,sample(a,r,G))
 s+=value(-Q,(4*M*M,4*M*M+12/G,2*A(k),A(0)))
 assert s>0 and s.is_finite()
 return Z/s
def main():
 for k in [4,5,6]:
  for match in [False,True]:
   anchor=electron
   z=solve2(k,anchor,match)[1]
   center=(anchor*((z-Z)/(4*k)).exp()).mid()
   l=center*(1-A('1e-13'));h=center*(1+A('1e-13'))
   gl,zl=solve2(k,l,match);gh,zh=solve2(k,h,match)
   assert zl>Z>zh
   M=l.union(h);g=gl.union(gh)
   t,d=score(k,M,g,match)
   assert t.overlaps(B) and d.overlaps(Z)
   p=A(200)*GeV
   R=3*k*(1-4*M*M/p**2).sqrt()/2 if p>2*M else A(0)
   pr('model '+str(k)+' '+str(int(match))+' GeV g z margins R200',M/GeV,g,zl-Z,zh-Z,R)
   pr('VP upper e mu safe k>=5',*[alpha/A.pi()*v*v*k/(9*Z*M*M) for v in [electron,mu]])
   pr('q/q0 spacelike 1,10,200 GeV,Planck',*[charge(k,M,g,q*q,match) for q in (GeV,10*GeV,200*GeV,MP)])
   pr('gravity X at k=.25,.50 relative and old paired crossings',shear(k,M,g,A(1)/16),shear(k,M,g,A(1)/4),cross(k,M,g,False),cross(k,M,g,True))
if __name__=='__main__':main()

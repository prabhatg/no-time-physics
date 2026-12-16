import z3 as Z, sympy as s
from cuts import A,B,z0,MP,top,exact,rows,ctx
from flint import acb as C
a,t,b,g,r,p,k,w,z=Z.Reals('a t b g r p k w z')
def no(name,*cs):
 h=Z.SolverFor('QF_NRA');h.add(*cs);assert h.check()==Z.unsat
 print(name,'unsat')
no('light selection',a>0,t>a,b>0,b*b*t==t-a,r>0,g>0,
   Z.Xor(2*r*b*6>g*t*b*b*b,g*(t-a)<12*r))
no('slope strict',a>0,g>0,r>0,b>0,b<1,p>b,4*r*b-a*g*(p-b)>=4*r)
no('positive photon',t>0,k>0,w>0,z*(t+k)==w*t,Z.Or(z<=0,z>=w))
no('magnetic',r>0,75+r<=75)
x,h,c,y=s.symbols('x h c y',positive=True)
def ok(a):assert s.simplify(a)==0
# y = beta, t = x/(1-y²), h=12c/g
u=x/(1-y*y)
ok(s.diff((u*y**3-3*x*(s.atanh(y)-y))/6,y)-y**3*s.diff(u,y)/6)
ok(s.diff(4*c*(s.atanh(y)-y),y)-2*c*y*s.diff(u,y)/u)
ok(s.diff(4*c*(y**3-3*x/h*(s.atanh(y)-y-y**3/3)),y)-12*c*y*y*(1-x*y*y/(h*(1-y*y))))
print('primitives and moving-endpoint slope OK')
ctx.prec=1900
target=4*A.pi()*A('137.036')
family=[(1,9),(3,4),(3,1)]
def hyp(a,r,g):
 h=12*r/g
 t=a+h
 b=(h/t).sqrt()
 L=((1+b)*(t/a).sqrt()).log()-b
 return (t*b**3-3*a*L)/6,4*r*L,4*r*b-a*g*L
def optimize(m,groups,paired=True):
 a=4*m*m
 def evaluate(g):
  T=J=der=A(0)
  for i in range(5):
   u,z=exact(i,top(i,g))
   T+=u;J+=z
  for n,q in groups:
   r=A(q)/9
   if paired:u,z,h=hyp(a,r,g)
   else:
    # independent pure Dirac primitive from the old recursion
    rows.append((a,0,1))
    try:
     # Use t/a directly, avoiding cancellation in 1-beta²
     end=top(5,g/r)
     beta=(1-a/end).sqrt()
     L=((1+beta)*(end/a).sqrt()).log()
     P=[L];D=[(beta*end/a+L)/2]
     for j in (1,2,3):
      P.append(P[-1]-beta**(2*j-1)/(2*j-1))
      D.append(D[-1]-P[-2])
     u=a*(5*D[2]-2*D[3])/15
     z=r*4*(3*P[1]-P[2])/3
     if a>A('1e-70'):
      checkT,checkJ=exact(5,end.mid())
      assert u.overlaps(checkT) and z.overlaps(r*checkJ)
    finally:rows.pop()
    h=A(0)
   T+=n*u;J+=n*z;der+=n*h
  return T,J,der
 lo=A(1);hi=A(128)
 assert evaluate(lo)[0]>B>evaluate(hi)[0]
 for _ in range(96):
  g=(lo+hi)/2;T=evaluate(g)[0]
  if T>B:lo=g
  else:assert T<B;hi=g
 g=lo.union(hi)
 T,J,der=evaluate(g)
 assert T.overlaps(B) and J.rad()<A('1e-19')
 return g,J,der
def pr(label,*xs):print(label,*[x.str(15) for x in xs],flush=True)
pr('z0 target MP',z0,target,MP)
for K in (1,8):
 for j in [1,2,4,8]:
  m=A(10)**(-j);g,z,der=optimize(m,[(K,9)])
  assert 0<der<4*K
  pr('K,m,g,z,fraction,slope',A(K),m,g,z,z/z0,der)
  a=4*m*m
  # Independent compact integration at the midpoint multiplier
  h=12/g.mid()
  # remove square root endpoint by y=log(t/a)=s²
  for j2 in (0,1):
   def quad(s,ana):
    e=(s*s).exp()
    if not e.real>0:return C('nan')
    b=(1-1/e).sqrt(analytic=ana)
    return 2*s*(a*e*b**3/6 if j2 else 2*b)
   # algebraically divergent complex interval at zero avoided with positive cutoff
   small=A('1e-10')
   v=C.integral(quad,small,((a+h)/a).log().sqrt(),abs_tol=1e-23,rel_tol=1e-23)
   assert v.imag.contains(0)
   ref=hyp(a,A(1),g.mid())[1-j2]
   assert abs(ref-v.real)<A('1e-18')
for name,groups,hypers in [('eight',[(8,9)],True),('family',family,True),('shared',[(7,A(24)/7)],True),('three',[(3*i,j) for i,j in family],True),('Dirac',family,False)]:
 weight=sum(n*A(q)/9 for n,q in groups)
 slope=weight*(4 if hypers else A(8)/3)
 anchor=A(10)**(-32)
 g,j,d=optimize(anchor,groups,hypers)
 center=anchor*((j-target)/slope).exp()
 center=center.mid() # only a proposal, both endpoints re-evaluated
 low=center*(1-A('1e-12'));high=center*(1+A('1e-12'))
 left=optimize(low,groups,hypers)[1]
 right=optimize(high,groups,hypers)[1]
 assert left>target>right
 val=low.union(high)
 pr(name+' q2,log,g(anchor),mu,mu/MP,brackets',weight,75+slope/4,g,val,val/MP,left-target,right-target)

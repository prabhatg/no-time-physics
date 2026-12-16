from pair import *
from flint import acb as Bc
from sympy import symbols,cancel,diff
# Integrated radius check. l²=u+y², u=e²−x², y=k−x, dl/dy=y/l.
x,y,l,u=symbols('x y l u')
from sympy import log
b=l+y
J=(1-x*x+u/2)*log(b)-2*x*l-x/b+u*u/(4*b*b)
assert cancel(((J.diff(y)+y/l*J.diff(l))*l-(1-2*x*y-x*x+(x+u*y)/b)).subs(u,l*l-y*y))==0
from z3 import Reals,SolverFor,unsat
z=SolverFor('QF_NRA')
k,x,l,e,Y=Reals('k x l e Y')
z.add(k>0,l>0,e>0,l*l==e*e-2*k*x+k*k,l+k<=e,x<e)
assert z.check()==unsat
print('exact primitive and no interior emission singularity checked')
ctx.prec=184
def integral(p):
 e=(1+p*p).sqrt()
 def J(z,flag):
  x=p*z;u=e*e-x*x
  def part(y):
   l=(u+y*y).sqrt(analytic=flag);b=l+y
   return (1-x*x+u/2)*b.log(analytic=flag)-2*x*l-x/b+u*u/(4*b*b)
  return part(2-x)-part(-x)
 v=Bc.integral(J,-1,1,rel_tol=1e-22,abs_tol=1e-23)
 assert v.imag.contains(0)
 return v.real/(64*A.pi()**2*e)
c=integral(A(0))
def shift(p):return integral(p)-c/(1+p*p).sqrt()
def check():
 from scipy.special import roots_legendre
 for p in (0,.5,1.,1.5,3.):
  a=integral(A(p))
  z,w=roots_legendre(96)
  k=1+z[:,None];x=p*z; e=np.sqrt(1+p*p);l=np.sqrt(e*e-2*k*x+k*k)
  s=1-(1+x*(x-k))/(e*l)
  r=w@(-k*s/(l+k-e)+k*(2-s)/(l+k+e)+(e*e-k*x)/(e*l))@w/(64*np.pi**2)
  assert abs(r-float(a))<1e-13
  print('loop',p,*tick(a),*tick(shift(A(p))))
 planes=[]
 for P in range(4):
  p=A(P)/2; e=(1+p*p).sqrt();planes.append((P,e+shift(p),p/e))
 margin=A(1)
 for i,j in sorted(set((a*a+b*b+d*d,d) for a in range(17) for b in range(a,17) for d in range(b,17) if a*a+b*b+d*d<=256)):
  p=A(i).sqrt()/4
  t=(1+p*p).sqrt()+shift(p)
  for P,base,v in planes:
   gap=t-base-v*(A(j)/4-A(P)/2)
   if i==j*j and j==2*P:assert gap.contains(0)
   else:
    assert gap>0
    margin=min(margin,gap)
 print('support margin',*tick(margin))
def group(n,N,P):
 D,f,Vs=matrices(n,N,P,False)
 rows=modes(n,N,A(P),A(0),A(2))
 for i,group in enumerate(rows):
  p=group[0][0]
  q=sub((A(0),A(0),A(P)),p)
  a=shift(norm(p).sqrt())+shift(norm(q).sqrt())
  for v in Vs.values():v[i,i]+=a
 return D,f,Vs
def shell(n,D,f,U):
 m=D.nrows()//n
 for i in range(n):
  indices=range(i*m,(i+1)*m)
  B=sum(f[j,0]*f[j,0] for j in indices)
  yield -2*D[i*m,i*m]*sum(f[j,0]*f[k,0]*U[j,k] for j in indices for k in indices)/B
def run(n,N,ps):
 B,h,W=group(n,N,0)
 for P in ps:
  D,f,V=group(n,N,P)
  T=A(P*P+4).sqrt()
  edge=2*shift(A(P)/2)
  base=None
  for j in [('pole',0),('joint',.5)]:
   U=V[j];Z=W[j]
   dv=[b-a for a,b in zip(shell(n,B,h,Z),shell(n,D,f,U))]
   if base is not None:
    assert all(a.overlaps(b) for a,b in zip(dv,base))
   else:base=dv
   print('shells',n,P,j[1],*[tick(x)[0] for x in dv],flush=True)
   for tag in (150,199):
    m=A(tag)/100;e=(m*m+P*P).sqrt()
    a,b,c0=value(B,h,m,Z);x,y,z=value(D,f,e,U)
    assert a.overlaps(x) and b.overlaps(y)
    slope=(edge+(z-c0)/(2*e*y))/(T-e)
    a,b,_=value(B+Z,h,m,Z)
    pole=pole_energy(D+U,f,a,True)
    _,der,_=value(D+U,f,pole,U)
    S=(T+edge-pole)/(T-e);R=b/der
    print('score',n,N,P,j[1],tag,*[i for v in (slope,T+edge,pole,S,R) for i in tick(v)],flush=True)
check()
run(10,26,[1,2,3])
run(6,14,[2])
run(14,26,[2])

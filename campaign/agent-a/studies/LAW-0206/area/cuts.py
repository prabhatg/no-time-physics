from flint import arb as A,acb as C,ctx
ctx.prec=192
rows=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
B=8*A(2).log()/3
MP=(B/(2*A.pi())).sqrt()
z0=sum((s+4*d)*(A(a)/64).expint(1)/3 for a,s,d in rows)
def tick(x,p=10):
 return int((x*10**p).floor().unique_fmpz())
def show(label,*vals):
 print(label,*[tick(v) for v in vals],flush=True)
def top(i,g):
 a,s,d=rows[i]
 if s:return a+10/g
 return (a*g+40+((a*g+40)**2+12*g*(2*g*a*a+20*a)).sqrt())/(6*g)
def beta(i,u):
 a=rows[i][0]
 if u<=a:return A(0)
 assert u>a
 return (1-a/u).sqrt()
def exact(i,u):
 a,s,d=rows[i];b=beta(i,u)
 if b==0:return (A(0),)*2
 P=[b.atanh()]
 R=[(b/(1-b*b)+P[0])/2]
 for j in range(1,4):
  P.append(P[-1]-b**(2*j-1)/(2*j-1))
  R.append(R[-1]-P[-2])
 return 2*a*((s-2*d)*R[3]+5*d*R[2])/30,2*((s-2*d)*P[2]+6*d*P[1])/3
def cut(f,x):
 return [f(i,x) for i in range(5)]
def totals(us):
 return tuple(map(sum,zip(*(exact(i,u) for i,u in enumerate(us)))))
def solve(F,lo,hi,n=116):
 lo=A(lo);hi=A(hi)
 assert F(lo)<0 and F(hi)>0
 for _ in range(n):
  m=(lo+hi)/2
  u=F(m)
  if u>0:hi=m
  else:assert u<0;lo=m
 return lo.union(hi)
def common(u):return [u]*5
def alloc():
 T=solve(lambda u:totals(common(u))[0]-B,2,64)
 g=solve(lambda l:B-totals(cut(top,l))[0],1,128)
 return T,g
def calc(us,fn):
 val=A(0)
 for i,(a,s,d) in enumerate(rows):
  v=beta(i,us[i])
  if v==0:continue
  def f(y,ana):
   u=1-y*y
   if not u.real>0:return C('nan')
   t=a/u
   T=((s-2*d)*y**5+5*d*y**3)/30
   J=((s-2*d)*y**3+6*d*y)/3
   return fn(t,T,J)*2*a*y/(u*u)
  z=C.integral(f,0,v,rel_tol=1e-24,abs_tol=1e-24)
  assert z.imag.contains(0)
  val+=z.real
 return val
def X(us,q):return 1-calc(us,lambda t,T,J:T*q/(t+q))/B
def Z(us,q):return z0-calc(us,lambda t,T,J:J*q/(t*(t+q)))
def diff(us,k):
 q=k*k
 p=calc(us,lambda t,T,J:12*q*q*T/((t+q)*(t+4*q)))/B
 assert p.overlaps(X(us,4*q)-4*X(us,q)+3)
 return p
def compare(us):
 b,z=totals(us)
 assert b.overlaps(calc(us,lambda t,T,J:T))
 assert z.overlaps(calc(us,lambda t,T,J:J/t))
 assert b.overlaps(B)
 nu=calc(us,lambda t,T,J:t*T)
 show('B z fraction minimumBare chargeFactor',b,z,z/z0,z0-z,(z0/z).sqrt())
 show('rate n spacing, BD nominal 1% in MP',nu,nu*2*A.pi()/3,1/nu.sqrt().sqrt(),A('.0652038379215')*nu.sqrt().sqrt()/MP)
 for i in range(5):show('row '+str(i),us[i],*exact(i,us[i]))
 return z,nu
if __name__=='__main__':
 print('all numeric columns after labels are lower 1e-10 ticks')
 T,g=alloc()
 show('B MP softZ commonT multiplier',B,MP,z0,T,g)
 print('Independent row optimum')
 zmax,nmax=compare(cut(top,g))
 print('One cutoff')
 z,n=compare(common(T))
 assert z<zmax
 assert zmax<z0*A('.99')

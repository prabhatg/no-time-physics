from flint import arb as A, acb as C, ctx
ctx.prec=180
pi=A.pi()
z0=sum((s+4*d)*(A(a)/64).expint(1)/3 for a,s,d in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)])
e2=16*pi**2/z0
def spectrum(n=2,heavy=True):
 return [(A(1)/n**2,A(1))]+([(A(1),A(1)/16)] if heavy else [])
def D(m,q):return sum(w/(q+t) for t,w in m)
def stress(m,q,r):
 a=sum(w/((q+t)*(r+t)) for t,w in m)
 h=sum(w*t/((q+t)*(r+t)) for t,w in m)
 assert (q*a+h).overlaps(D(m,r)) and (r*a+h).overlaps(D(m,q))
 return a,h
def G(m,x):return sum((w*(x-t).sqrt()**3 for t,w in m if x>t),A(0))
def Db(m,q,b):
 return sum(w*((b-t)/(b+q)).sqrt()**5/(t+q) for t,w in m if b>t)
def show(tag,*l):
 assert all(x.rad()<A('1e-17') for x in l)
 print(tag,*[x.str(14,radius=False) for x in l])
def quad(f,lo,hi):
 v=C.integral(f,lo,hi,rel_tol=1e-26,abs_tol=1e-26)
 assert v.imag.contains(0)
 return v.real
def probe(m,q,b):
 # x=t+y², giving a smooth endpoint at y=0
 v=A(0)
 for t,w in m:
  def f(y,ana):
   if not (t+q+y*y).real>0:return C('nan')
   return 5*w*y**4/(t+q+y*y).sqrt()**7
  v+=quad(f,0,(b-t).sqrt())
 assert Db(m,q,b).overlaps(v)
def force(m,L):
 V=F=M=A(0)
 for t,w in m:
  u=t.sqrt();b=u*L;h=w*e2/(4*pi)
  V-=h*(-b).exp()/L
  F+=h*(1+b)*(-b).exp()/L**2
  # drop a rigorously bounded positive outer tail
  R=A(150)
  def plane(r,ana):
   if not r.real>0:return C('nan')
   return (1+u*r)**2*(-2*u*r).exp()/r**5
  tail=(1+u*R)**2*(-2*u*R).exp()/(R**5*2*u)
  M+=h*L**2/4*(quad(plane,L/2,R)+A(0,tail))
 assert M.overlaps(F)
 return V,F
if __name__=='__main__':
 show('z0 e²',z0,e2)
 for n in (2,4):
  for modes in (True,False):
   print('1/mu, heavy',n,modes)
   m=spectrum(n,modes);light=m[:1]
   W=sum(w for t,w in m)
   qs=[A(0),A(1)/16,A(1)/4,A(1),A(4),A(16)]
   for q in qs:
    probe(m,q,A(16))
    a,h=stress(m,q,q)
    show('Q,D,Aeq,Heq',q,D(m,q),a,h)
   for q in qs[1:-1]:
    r=4*q;a,h=stress(m,q,r)
    show('Q, A, H, projected, increment, missing mass share',q,a,h,2*q*r*a/(q+r),a/stress(light,q,r)[0]-1,h/D(m,r))
   for L in map(A,[1,2,4]):
    V,F=force(m,L)
    show('L,V,F,F/F_light',L,V,F,F/force(light,L)[1])
   for k in [2,4,8,16,32,64,128]:
    b=A(k*k);ea=[];ed=[];bound=[];bd=[]
    for q in qs:
     d=D(m,q)
     ed.append(1-Db(m,q,b)/d)
     bd.append(5*W/(2*b*d))
     assert 0<ed[-1]<bd[-1]
    for q in qs[1:-1]:
     r=4*q;a,h=stress(m,q,r)
     ea.append(1-(Db(m,q,b)-Db(m,r,b))/((r-q)*a))
     bound.append(35*W/(8*b**2*a))
     assert 0<ea[-1]<bound[-1]
    show('gap,max relative D, bound, max relative A, bound',A(k),max(ed),max(bd),max(ea),max(bound))
    assert all(x>A('.01') or x<A('.01') for x in ed+ea+bound+bd)

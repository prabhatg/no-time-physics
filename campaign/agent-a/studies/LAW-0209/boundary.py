from flint import arb as A, acb as C,ctx
ctx.prec=200
def fmt(x,n=13):return x.str(n)
def out(tag,*args): print(tag,*[fmt(x) for x in args],flush=True)
def m(z):
 k=(-C(z)).sqrt()
 return -k-2*((2*k).log()+(1-1/k).digamma()+2*A.const_euler())
def dm(z):
 k=(-C(z)).sqrt()
 return 1/(2*k)+1/k**2+(1-1/k).polygamma(1)/k**3
def mr(z,r):
 # normalized outgoing Whittaker at finite radius, u'/u + 2 log r
 k=(-C(z)).sqrt();x=2*k*r;a=1-1/k
 return -k+1/r-2*k*a*x.hypgeom_u(a+1,3)/x.hypgeom_u(a,2)+2*r.log()
def F(z,b,t,c=0):
 z=C(z)
 f=b+10*(z-1)*((t-4)/(z-t) if t else -1)
 return f-C(0,c)*(1+z/16).sqrt()
def df(z,t,c):
 z=C(z)
 return (-10*(t-4)*(t-1)/(z-t)**2 if t else -10)-C(0,c)/32/(1+z/16).sqrt()
def den(z,b,t,c):return m(z)-F(z,b,t,c)
def dp(z,t,c):return dm(z)-df(z,t,c)
def root(b,t,r=None):
 def fun(s):
  v=mr(-s,r) if r is not None else m(-s)
  return (v-F(-s,b,t)).real
 l=A('1.001');h=A('1.05')
 assert fun(l)>0>fun(h)
 for i in range(59 if r is not None else 105):
  x=(l+h)/2;y=fun(x)
  if y>0:l=x
  else:assert y<0;h=x
 assert fun(l)>0>fun(h)
 return l.union(h)
def pole(b,t,c):
 z=C(-root(b,t).mid())
 for i in range(9):z=(z-den(z,b,t,c)/dp(z,t,c)).mid()
 # bound contraction mapping on disk using derivative on enclosing square
 e=A('1e-27'); box=z+C(A(0,e),A(0,e))
 a=dp(z,t,c)
 h=abs(1-dp(box,t,c)/a)
 assert h<A('.01') and abs(den(z,b,t,c)/a)<(1-h)*e
 assert box.imag<0
 return box,1/dp(box,t,c)
def scatter(e,b,t,c):
 v=m(C(e)).conjugate();assert v.imag>0
 y=F(e,b,t,c)
 w=(v.conjugate()-y)/(v-y)
 assert abs(w)<1 if c>0 else abs(w).contains(1)
 return w
def run():
 out('critical m(-1.01)',m(A('-1.01')).real)
 for b in [385,500,300]:
  print('b',b)
  out('envelope at 1.01 lower upper',F(A('-1.01'),b,9).real,F(A('-1.01'),b,0).real)
  for t in [9,16,64,10000,0]:
   y=root(b,t);E=-y; R=1/dp(E,t,0).real;w=-R*df(E,t,0).real
   assert 0<w<1
   print('level',t or 'infinity','pass',y<A('1.01'))
   out('binding residue closed component',y,R,w)
   for c in [A('.01'),A(1)]:
    z,r=pole(b,t,c)
    ratio=2*z.imag/z.real
    assert ratio<A('.01')
    out('c pole residue width/gap linearWidthRatio',c,z,r,ratio,-z.imag/(c*(1+E/16).sqrt()*R))
   if b==385 and t:
    for c in [A(0),A(1)]:out('c S1 S4 S2',c,*[scatter(e,b,t,c) for e in (1,4,2)])
    for p in [4,6,8]:
     r=A(10)**(-p)
     fr=root(b,t,r)
     out('R binding delta',r,fr,fr-y)
if __name__=='__main__':run()

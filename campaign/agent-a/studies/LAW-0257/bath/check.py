import z3 as z
from flint import arb as A,ctx
x,h,c,p,r,s=z.Reals('x h c p r s')
def check(name,expect,*conditions):
 t=z.SolverFor('QF_NRA');t.add(*conditions);q=t.check()
 print(name,q);assert q==expect
 if q==z.sat:print(t.model())
check('cap',z.unsat,x>=0,c==x+2*h,c>4,x*(1-h)==h*(1+x),8*h>=c)
check('gain',z.unsat,x>=0,h==0,x*x*(1-h)**2<h*h*(1+x)**2)
check('loss',z.unsat,x>=0,h==1,x*x*(1-h)**2>h*h*(1+x)**2)
check('mono-equilibrium',z.sat,h>0,h<1,x>0,c==x+2*h,c>4,x*(1-h)==h*(1+x))
check('same-stress',z.sat,p>0,c==1,x==1,r==c/2,s==c/2,r*x/2+3*s*x/2==c*x,p==r*x*x/4+9*s*x*x/4-c*x*x)
check('no-inverse',z.sat,x>0,x*(1-h)==h*(1+x),h<1,x*x*(1-h)**2>0)
check('polynomial',z.unsat,c>4,c<5,h>=0,h<=.21,c-3*h-2*c*h+4*h*h<=0)
check('slope',z.unsat,c>4,h>=0,h<=.21,-3-2*c+8*h>=0)
for bits in [128,192]:
 ctx.prec=bits
 pi=A.pi();alpha=A(1)/137;mi=A('10.7819495619');E=mi/2;G=A(1500)
 span=A('1026.85919865');D=span/mi
 J=A(open('columns.dat').read().splitlines()[3].split()[3],'1e-16')
 g=E**3/(2*pi**2);c=J*G**4/(span*g*E)
 assert c>4 and c<5
 def rate(h):
  M2=A('.000511')**2+4*pi*alpha*g*(c-h)/E
  def K(v):
   z=M2*2/(v*E**2)
   if z>1:return A(0)
   assert z<1
   b=(1-z).sqrt()
   return pi*alpha**2/E**2*((3-b**4)*((1+b)**2/z).log()-2*b*(2-b**2))
  n=1024
  s=sum(K(A(2*i)/n) for i in range(1,n))
  k=(s+K(A(2))*A('.5','.5'))/n
  assert k>0
  return k
 def time(f):
  n=64;step=c*f/(2*n)
  assert n*step<.21
  # increasing K(h), decreasing reaction polynomial on the entire box
  rates=[rate(i*step) for i in range(n+1)]
  poly=[(c-h)*(c-3*h-2*c*h+4*h*h) for h in [step*i for i in range(n+1)]]
  total=A(0)
  for i in range(n):
   area=rates[i].union(rates[i+1])*poly[i].union(poly[i+1])
   assert area>0
   total+=step/area
  return 2*total/(D*g)
 lo=time(A('.091'));hi=time(A('.093'))
 print(bits,c.str(9),lo.upper().str(7),hi.lower().str(7))
 assert lo<1 and hi>1

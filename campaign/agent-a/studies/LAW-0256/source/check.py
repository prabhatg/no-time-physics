from flint import arb as A,ctx
import z3 as z
from pathlib import Path
def check(label,*clauses,want=z.unsat):
 s=z.SolverFor('QF_NRA')
 s.add(*clauses)
 out=s.check()
 print(label,out)
 assert out==want
 if out==z.sat:print(s.model())
a,b,c,d,x,y=z.Reals('a b c d x y')
check('trace_reduction',4-4*(1-x**4)**2+32*(a*a-b)!=4*x**8+32*c*x*a+16*(2*a*a+2*x*(d+x**3*(1-x**4)/4-c*a)-2*x*d-2*b))
check('jump', (x-y)**2>2*((x-a)**2+(a-y)**2))
check('gradient_sum',a>=0,b>=0,b<=4*a,3*(16*a+b)>5*(16*a-b))
check('homogeneous_not_complete',x+y==2,x>=0,y>=0,x*x+y*y>3,want=z.sat)
check('equal_mean_and_abs',x+y==0,x**2+y**2==2,want=z.sat)
check('local_rms',a>=317,b<=198,b>0,c>=a-b,c<=b/10)
check('bootstrap',x>=0,y>=0,x<=y+x/100000000,x*99999999>100000000*y)
check('mode_normalization',2*c==(x+y)**2+(x-y)**2,c!=x*x+y*y)
check('negative_site_edge',a==0,b==1,16*a-b<0,want=z.sat)
for bits in [128,192]:
 ctx.prec=bits
 m=A('5e-12')
 d=A(1500)**4/(A('2.435e18')*m)**2
 mi=A('10.7819495619')
 beta=1/A(6).sqrt()
 for B in [0,330814]:
  def A0(q):return (beta*q+B*q*q/2).exp()
  def equilibrium(q):
   a=A0(q)
   return (q if B else 3*beta*a*a*(a*a-1))+(beta+B*q)*a**4*4*d
  lo,hi=A('-.1') if B==0 else -beta/B,A(0)
  for _ in range(90):
   q=(lo+hi)/2
   if equilibrium(q)>0:hi=q
   else:
    assert equilibrium(q)<0
    lo=q
  assert equilibrium(lo)<0 and equilibrium(hi)>0
  q=lo.union(hi)
  a=A0(q)
  alpha=beta+B*q
  assert a>A('.95') and a<=1 and alpha>0 and alpha<1
  factor=alpha*a**3*d*m/mi
  print(bits,B,'q0 A alpha velocity per impulse',*[u.str(12) for u in (q,a,alpha,factor)])
 # n<=2048, energy <=2, frozen metric, linear response only
 n,T=2048,930
 nu2=(m/(mi*A('.95')))**2*(2+(330814+4)*8*n*d)
 delta=nu2*T*T
 assert delta<A('1e-8')
 X=12*A(n).sqrt()*T/(1-delta)
 eps=d*(m/mi)**2
 peak=A(n).sqrt()*T*X*eps
 frac=(mi/m)**2*(X*eps)**2/(2*d)
 print(bits,'feedback L*T², velocity error/epsilon, site |delta q|, derivative energy over G^4',*[t.str(9) for t in [delta,delta*X,peak,frac]])
 s=[r.split() for r in Path('score.log').read_text().splitlines()[1:]]
 four=[r.split() for r in Path('spectrum.log').read_text().splitlines()[1:] if r.split()[1:3]==['900','1']]
 def rounded(y):return A(y,'1e-8')
 for i in [1,2]:
  ratio=rounded(s[i][12])
  assert ratio>A('.15') and rounded(four[i][4])/ratio>A('.97')
  assert rounded(s[i][14])>A('.8')
 assert abs(rounded(s[0][12])/rounded(s[1][12])-1)<A('.1')
 assert abs(rounded(s[7][12])/rounded(s[6][12])-1)<A('.04')

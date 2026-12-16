from joint import *
import z3 as z
x,y,a,b,k,c,d,j,w=z.Reals('x y a b k c d j w')
def no(label,*args):
 s=z.SolverFor('QF_NRA');s.add(*args);assert s.check()==z.unsat
 print(label,'unsat')
no('Hardy square',x>=0,y>=0,x>=y/4,4*x<y)
no("massless remainder sign",x>0,y>0,a>0,b>0,k==a*x/(x+y)+b,d==a+b,k>=d)
no('finite Cauchy step',a>=0,b>=0,(a*x+b*y)**2>(a+b)*(a*x*x+b*y*y))
no('slope transfer',a>0,y>0,k==a*y, k/y!=a)
no('ground energy gate',x>0,c>=0,c*101<1,(1-c)*y<=x,100*y>101*x)
no('collapse',x>0,c>0,k>0,c*x>2*k,k*x*x-c*x**3>=-k*x*x)
def result(k,eta,match):
 goal=(1-eta)*Z
 z0=solve2(k,electron,match)[1]
 m=(electron*((z0-goal)/(4*k)).exp()).mid()
 l=m*(1-A('1e-13'));h=m*(1+A('1e-13'))
 gl,zl=solve2(k,l,match);gh,zh=solve2(k,h,match)
 assert zl>goal>zh
 M=l.union(h);g=gl.union(gh)
 L=(totals(cut(top,g))[1]/2+k/(3*M*M)+sum(n*moment(sample(a,r,g)) for a,r,n in visible))/Z
 # Bound works for whole distribution, including any discrete residues.
 C=4*alpha*electron*((1/eta-1)*L).sqrt()/A(1).exp()
 assert C<1
 delta=C/(1-C)
 pr('case '+str(k)+' '+str(int(match))+' '+eta.str(3)+' M GeV, me2L cap, c cap, B/B0-1 cap',M/GeV,L*electron**2,C,delta)
 assert delta<A('.01') or delta>A('.01')
 if eta.overlaps(A(1)/A(100)):assert delta<A('.01')
 # same action and regulator in the metric probe
 for rel in ['.99','1.01']:
  Q=(MP*A(rel)*A('.112'))**2
  val=shear(k,M,g,4*Q)-4*shear(k,M,g,Q)+3
  pr('paired '+rel,val)
for k in (5,6):
 for i in [100,200,1000,10000]:
  for match in (False,True):result(k,1/A(i),match)

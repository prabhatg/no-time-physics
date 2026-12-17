from flint import arb as A,ctx
import z3 as z
a,b,c,d,x,y=z.Reals('a b c d x y')
def run(name,ans,*args):
 s=z.SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==ans
 print(name,ans)
 if ans==z.sat:print(s.model())
run('noise',z.unsat,x*x+y*y<2*x*y)
run('null',z.unsat,x>0,y>0,x!=y,x*x==y*y)
run('drift',z.sat,x>0,y>0,x!=y,a>0,b>0,x*x*a==y*y*b)
run('loss',z.unsat,x>0,a>0,a<1,b>0,b*b*a==x*x,b<=x)
run('bias',z.sat,a>0,b>0,a!=b,c>0,d>0,a*c==b*d)
def out(key,*args):print(key,*(x.str(11) for x in args))
for ctx.prec in (128,192):
 print(ctx.prec)
 h=A('6.62607015e-34');hb=h/(2*A.pi());speed=A(299792458)
 L=hb*speed/(A('1.602176634e-19')*A('.005'))
 M=A('1e-4');w=2*A.pi();k=2*A.pi()/A('1.064e-6')
 # denominator W, measured-F branch
 wq=A('.28446226', '4e-8')
 def field(rho,q):
  g=2*A.pi()*A('6.67430e-11')*rho
  sig=q/wq*(g*L/3)*(-A('55e-6')/L).exp()*(1-(-A('1e-4')/L).exp())*L/A('2e-5')*(1-(-A('2e-5')/L).exp())
  return g*A('1e-4'),sig,sig*(1-(-A('30e-6')/L).exp())**2
 g1,s1,d1=field(1550,A('.28375718','2e-8'))
 g2,s2,d2=field(1860,A('.28462959','2e-8'))
 J=2*(d1*1860/(d2*1550)).log()
 out('Newton,scalar,difference Ca40',g1,s1,d1)
 out('Newton,scalar,difference Ca48',g2,s2,d2)
 out('log product, spacing and fractional density budgets',J,-J*L/10,-J/20)
 inv=24*(1/d1**2+1/d2**2)
 tyear=A(365*86400)
 goal=-J/30
 out('per second difference tolerance, individual signal setting, fractional clock tolerance',goal*d1/4,goal*d1/16,goal*d1/16/(g2+s2))
 for radius in (A('.04'),A('.1')):
  bound=g2*(A('.000236')/radius)**3/2
  out('R residual, worst linear log effect',radius,bound,16*bound/d1)
 for eta in (A('1'),A('.25')):
  flux=M*w*w/(8*k*k*hb*eta.sqrt())
  power=flux*h*speed/A('1.064e-6')
  shot=hb*w*w/(M*eta.sqrt())
  thermal=2*A('1.380649e-23')*4*w/(M*10**6)
  out('eff,powerW,SQL and thermal coefficients',eta,power,shot,thermal)
  for var in (shot,shot+thermal):
   total=24*9*inv*var/J**2
   out('duration s, years, SNR yearly',total,total/tyear,3*(tyear/total).sqrt())
  out('required Q at 4K',10**6*thermal/(tyear*J**2/(24*9*inv)-shot))

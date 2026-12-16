from z3 import Reals,SolverFor,unsat
x,w,a,b,d,q,c,z,h=Reals('x w a b d q c z h')
def test(*args):
 u=SolverFor("QF_NRA")
 u.add(*args)
 assert u.check()==unsat
 print("certified",unsat)
test(w>0,w*w+x*x==2*w*w,x!=w,x!=-w)
test(w>=0,d>=0,a>=b,a+2*w+2*d<=q,2*d>q-b)
test(a>0,a<1,c*c==1-a*a,1/(1-a**2)*c**2!=1)
from flint import arb as A,ctx
ctx.prec=180
def out(n,*x):print(n,*[a.str(12) for a in x])
# Rates in ns^(-1), frequency width in GHz, time in ps.
g0=A('7.9909')+A('.0070401')
u=A('.0017')+A('.0000007')
gl=g0-2*u
gu=g0+2*u
fit=A('11.2')
a=A('2.3');b=A('1.9');e=A('1.3')
lo=fit-2*(a+e);hi=fit+2*(b+e)
assert lo<gl<gu<2*gl<2*gu<hi
out('angular width g0, line fit, band, doubled',g0,fit,lo,hi,2*g0)
out('FWHM in GHz g0, fit, lo, hi, doubled',*[v/(2*A.pi()) for v in [g0,fit,lo,hi,2*g0]])
out('time ps g0, fit, range, half',*[2000/v for v in [g0,fit,hi,lo,2*g0]])
out('pure decay excess at center, conservative upper, extra contrast factor at baseline efold',(fit-g0)/2,(hi-gl)/2,(-(fit-g0)/g0).exp())
out('independent quadrature sensitivity lo hi',fit-2*(a*a+e*e).sqrt(),fit+2*(b*b+e*e).sqrt())
out('previous para experimental fractional input ppm, insertion relative to quoted error',10**6*A('1.7')/A('7990.9'),A('7990.9')*A('2.414272619e-6')/A('1.7'))
L=A('.24')
y=L/2
s=(y.sin()/y)**2
arm=(5*L).cos()*s
deriv=-5*L*(5*L).sin()*s+2*arm*(y*y.cos()/y.sin()-1)
t=A(2).log()/(3000*A('.00011638'))
for v in (A(1),A('.5')):
 I=(v*deriv)**2/(1-(v*arm)**2)
 def clock(z):return (v*z*z.sin())**2/(1-(v*z.cos())**2)
 S=clock(t);M=clock(t/A(2).sqrt())
 out('V, Irest, Imoving, Iarm, NT/NL rest, moving, ratio optimum',v,S,M,I,I/S,I/M,I*(1/S.sqrt()+1/M.sqrt())**2)
 assert I/S<A('.5')<I/M

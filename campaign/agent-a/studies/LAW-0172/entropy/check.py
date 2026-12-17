"""Exact algebra, outward-rounded trial outputs, and rational exclusions."""
from flint import arb as A,ctx
import sympy as s
import z3
ctx.prec=240

u,t,z,m=s.symbols('u t z m', positive=True)
# single jump moments up to order 4
K=s.log(1+m*t + m*(m+2)*t**2/2 + m*z*z*t**3/6 + m*(m+2)*z*z*t**4/24)
k=[s.factor(K.diff(t,i).subs(t,0)/m) for i in range(1,5)]
assert k[1]==2 and s.expand(k[2])==z**2-6*m-m**2
print('VERIFIED standardized cumulant rates kappa_i/m', [s.expand(v) for v in k])
# Exact energy and detailed balance at resolved levels
C,S=s.symbols('C S',real=True)
U=s.Matrix([[C,-s.I*S],[-s.I*S,C]])
assert s.simplify(U.H*U)==s.eye(2)*(C*C+S*S)
assert U*(z*s.eye(2))==(z*s.eye(2))*U
g,h=s.symbols('g h',positive=True)
hot=g/(g+2); cold=g/(g+2*h)
assert s.factor(hot*(1-cold)/cold/(1-hot))==h
print('VERIFIED unitary resonant block and Gibbs ratio')
def reject(name,*conds):
    solver=z3.SolverFor('QF_NRA');solver.set(timeout=5000)
    solver.add(*conds)
    ans=solver.check()
    print('VERIFIED Z3',name,ans)
    assert ans==z3.unsat
p,q,w,j,V,R,F,a,b,l,d,e,alpha=z3.Reals('p q w j V R F a b l d e alpha')
reject('edge score deformation',p>0,q>0,(p+q)*w==p-q,p*(1+l*w)-q*(1-l*w)!=(1+l)*(p-q))
reject('edge Fisher identity',p>0,q>0,(p+q)*w==p-q,(p+q)**2*w*w!=(p-q)**2)
reject('strict bound from covariance', b>0,j>0,2*j<b,V*j>=b*b,V<=2*b)
reject('clock excess after randomizing attempts',b>0,F>0,R==2+F*b,R<=2)
reject('mean drift demanded by equality',a>0,R==a-b,R==2,b!=a-2)
reject('finite trial infeasible g=1',e>=z3.Q(7389,1000),e<=z3.Q(739,100),alpha>=0,alpha<=1,
       d*(1+2*e)==1,b==2*alpha*(z3.Q(1,3)-d),b*(e-1)==4)
reject('finite trial g=2 needs partial swap',e>=z3.Q(7389,1000),e<=z3.Q(739,100),d*(1+e)==1,
       b==2*alpha*(z3.Q(1,2)-d),b*(e-1)==4,
       z3.Or(alpha<=z3.Q(82,100),alpha>=z3.Q(83,100)))
reject('third cumulant at two nats', b>z3.Q(626,1000),b<z3.Q(627,1000),4-6*b-b*b>=0)
def show(tag,*args):
    print(tag,' '.join(x.str(10) for x in args))
As=A('3.044').exp()/10**10
B=2/As
for step,G in [(A(1),2),(A(2),2),(20*A.pi()/A(3).sqrt(),64),(A(2),1)]:
    E=step.exp()
    mtarget=step*(E+1)/(E-1)-2
    d=A(G)/(G+2)-G/(G+2*E)
    strength=mtarget/(step*d)
    assert strength>0
    show('CONDITIONAL z,g,m,alpha',step,A(G),mtarget,strength)
    if G==1:
        assert strength>1
        print('REFUTED g=1 at z=2')
        continue
    assert strength<1
    fp=mtarget/step*E/(E-1); fm=fp/E; f0=1-fp-fm
    assert fm>0 and f0>0 and fp>0
    mu=step*(fp-fm)
    var=(fp+fm)*step**2-mu**2
    assert (var/mu).contains(2)
    def central(r):
        return fp*(step-mu)**r+fm*(-step-mu)**r+f0*(-mu)**r
    k3=central(3)/mu
    k4=(central(4)-3*var**2)/mu
    assert k3<0 and (k3-step**2+6*mu+mu*mu).contains(0)
    assert (k4-step**2*(2-3*mu)+12*mu-12*mu**2-3*mu**3).contains(0)
    assert (fp/E+fm*E+f0).contains(1)
    show('Pplus,Pminus,Pnull,Poisson ratio',fp,fm,f0,2+mtarget)
    show('k3/m,k4/m,attempts per e-fold,skewness over one nominal e-fold',k3,k4,B/mu,k3/(2*(2*B).sqrt()))
show('z=2 exp(2) check',A(2).exp())
assert A(2).exp()>A('7.389') and A(2).exp()<A('7.39')

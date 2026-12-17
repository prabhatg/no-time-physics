from flint import arb as A,ctx
import z3 as z
import sympy as sp
from rows import rows,B
ctx.prec=240
pi=A.pi()
G=A.const_catalan()
C0=3/(2*pi*G)
lam=16*G/(pi**3*A(4).zeta())
Z=A(19)/4
K=2*C0/Z*3/2*15/4/4
L=A(2).log()
C=96*pi*C0*A(2).zeta()**2*Z*Z.sqrt()
def out(tag,*vals):
    print(tag,*[v.str(11) if isinstance(v,A) else v for v in vals])
def reject(tag,*constraints):
    q=z.Solver()
    q.add(*constraints)
    ans=q.check()
    print(tag,ans)
    assert ans==z.unsat
out('C0, Z, lambda, K, long cap, short cap',C0,Z,lam*Z,K,C,64*C)
c1=C0*(A(7)/3)**2/Z
out('low saturated one-step coefficient and weight',c1,1/(2*pi*c1))
a,b,c,j,y=z.Reals("a b c j y")
reject('height support',a>=1,a<=2,c*a*j==2,j>=y,y>0,j<=z.Q(1,2),z.Or(c<2,c*y>2))
reject('single-chart gap',j>0,j<z.Q(1,2),a<=2,a>=1,c<=2,c>=1,c*a*j==2)
reject('height Jacobian',c*a*j==2,c!=0,j!=0,4*a*b*c**2 != j**2*b*a**3*c**4)
reject('gain floor conservation',j>0,a>0,b>0,c>0,c<=a*j*j,b*c>=j/8,b*8*a*j<1)
reject('bounded prefix',a>=0,b>=0,c>=0,a<=10,b<=10,c<=10,a*b*c>1000)
# Independent angular reductions and Laplace tails
u,v,x,t=sp.symbols('u v x t',positive=True)
def box(g):
    return sp.integrate(g,(u,1,2),(v,1,2))
assert box(u*v-sp.Rational(1,16))==sp.Rational(35,16)
assert box(((4*u*v)**2-sp.Rational(1,16))/2)==sp.Rational(392,9)-sp.Rational(1,32)
assert sp.simplify(box(sp.log(16*u*v))-8*sp.log(2)+2)==0
assert sp.simplify(sp.integrate(x**3*sp.exp(-x)/6,(x,t,sp.oo))-sp.exp(-t)*(1+t+t*t/2+t**3/6))==0
print('Angular integrals and four-fold exponential tail exact')
def tail(t):
    return (-t).exp()*(1+t+t*t/2+t**3/6)
def study(J):
    l=A(2)**(-J-1)
    H=2/l
    kap=1/((J+1)*L)
    diag=J*L/(16*pi**2*K*kap)
    longmean=pi**2*K*kap*(A(1)/4-l*l)/2
    cap=128**2*diag+(512*128/(4*pi*pi*K))*(J+1)/8
    gain=1/(4*pi**2*K*kap*l)
    alt=H/(2*pi**2*K)
    out('J, low, high, kappa, long mean count, power floor, diagonal, cap, max gain, alternate gain cap',
        J,l,H,kap,longmean,J*J/(64*C),diag,cap,gain,alt)
    assert 0<kap<1 and diag>J*J/(64*C)
    for Q in [400,10000,1000000]:
        q=A(Q)
        lost=q*l/4+tail((q/2).sqrt())
        # scaled residual, against the full spectral target
        comp=lost
        const=lost+1/q
        upper=tail((q*l).sqrt())
        out('Q, compressed error cap/M3, constant error cap/M3, retained magnitude cap/M3',
            Q,comp,const,upper)
        if J>=64: assert comp< A('.01') and const<A('.01')
        if J==1: assert upper<A('.02')
        if q*l<=A(1)/4 and Q>=32:
            N=pi*pi*K*kap*(A(392)/9-A(1)/32)/q**3
            D=q**3*(8*L-2)/(16*pi*pi*K*kap)
            out('short mean paths, 95% hit necessary offers (union), diagonal power',N,A('.95')/N,D)
            assert N<A(1)/1000
    out('at Q=400/l high-frequency cap',tail(A(20)))
    assert tail(A(20))<A('.000004')
for J in [1,4,16,64,256]:
    study(J)
# Fixed H and explicit gain/credit comparisons.
out('short unweighted and Laplace normalized mean',A(35)/16,(2*(-A(1)).exp()-3*(-A(2)).exp())**2-((-A(1)).exp()-(-A(2)).exp())**2/16)
# Check photon-subtracted timelike cut using threshold monotonicity.
lo,hi=A('.08'),A('.10')
cut=A(0)
for t,U,_,_,j,h in rows:
    assert U>hi and h==0
    if t>hi: continue
    assert t<lo
    beta=(1-t/lo).sqrt().union((1-t/hi).sqrt())
    cut+=j*(hi-lo)*beta**3/B
out('mu cut, nu cut conservative lower bound',cut,lo**2*cut.lower())
assert cut>A('.001')
for mid,r in [('.017412','7.2e-7'),('.06573','7.35e-6'),('.11265','3.81e-6')]:
    t=A(mid,r)
    assert t<lo or hi<t
print('photon-subtracted three-pole weight 0')
grid=-(1-A('.0034')).log()/L+A('7.32e-6')
out('shifted octave assignment error cap',grid)
assert grid<A('.00493')

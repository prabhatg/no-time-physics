"""Reset, finite thermal bath and pairwise calibrated record attacks."""
from math import sqrt, sin, cos, pi, log, exp, expm1
from fractions import Fraction as F
from flint import arb, ctx
import z3 as z
import sympy as s
ctx.prec=160
def row(label,*xs):print(label,*[f'{float(x):.10g}' for x in xs])
def test(name,*terms,sat=False):
    solver=z.SolverFor("QF_NRA")
    solver.add(*terms)
    check=solver.check()
    assert check==(z.sat if sat else z.unsat)
    print(name,check)
r,t,c,d,p,q,v,h=z.Reals('r t c d p q v h')
test('two-sign response',r>=0,r<=1,
     r**2*(1+c)*(1+d)+r*(1-r)*(1+c)+r*(1-r)*(1+d)+(1-r)**2!=(1+r*c)*(1+r*d))
test('tomography defeats selector',v<=1,r>=0,r<1,r*v==1)
test('positive erasure',r>=0,t>0,c>=0,d>=0,q==t*(r+c+d),q<t*r)
test('conditional copy control',d==1,c==1,d-c==0,sat=True)
test('identical one and pair fair, different triples',v==0,t==0,r==0,h>0,h<=1,
     *[1+i*v+j*t+k*r+i*j*k*h>=0 for i in [-1,1] for j in [-1,1] for k in [-1,1]],sat=True)
# Cross terms of the inherited ground and rotated vector in the two pointer quadratures.
A,B,S,C,L=s.symbols('A B S C L',positive=True,real=True)
common=s.Matrix([0,0,-B,0,-A,0,0,0])
perp=s.Matrix([-A,0,0,B*(s.I*S/L+(1-C)/(2*L**2)),0,-B*(1-C)/L**2,0,0])
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
for op,want in [(X,B*(A-B/2)*(1-C)/L**2),(-Y,B**2*S/L)]:
    M=s.kronecker_product(s.eye(4),op)
    assert s.simplify((common.H*M*common)[0])==s.simplify((perp.H*M*perp)[0])==0
    assert s.simplify(s.re((common.H*M*perp)[0])-want)==0
print("two echo quadratures match exact reduced cross terms")
l=arb(21).sqrt()/2
alpha=((1-1/arb(5).sqrt())/2).sqrt()
beta=((1+1/arb(5).sqrt())/2).sqrt()
bx=beta*(alpha-beta/2)*(1-(2*arb.pi()*l).cos())/l**2
by=beta**2*(2*arb.pi()*l).sin()/l
assert bx>0 and by>0
row('x minusY best',bx,by,(bx**2+by**2).sqrt())
for bits,n,k,contrast in [(7,127,39,arb(1)),(16,65521,65410,(bx**2+by**2).sqrt())]:
    assert s.isprime(n) and 2**bits>n
    assert k*contrast>n*by
    assert 3*bits+k<n
    # Count affine maps with the first three slots unselected. With
    # v0=u and v1=v residues, v2=(2v-u) mod p.
    residual=n-k
    triples=sum((2*j-i)%n<residual for i in range(residual) for j in range(residual))
    parity=F(triples,n*n)
    # Under a fresh uniform sign at each input, mask-only contributes +1.
    # Treat distinct blocks as independent for the Hoeffding design.
    row('n k prefix_bits matched_slope_at_selection third_parity',n,k,k+3*bits,n*by/k,parity)
    assert parity>0
    if bits==7:
        # Verify all first 3 label mask signs, all pairs of mask columns,
        # and all selectors for the three challenge inputs
        signs=lambda i,u: 1-2*((i&u).bit_count()%2)
        for i in range(1,n+1):
            assert sum(signs(i,x) for x in range(2**bits))==0
            for j in range(1,i):
                assert sum(signs(i,x)*signs(j,x) for x in range(2**bits))==0
        assert all(signs(1,x)*signs(2,x)*signs(3,x)==1 for x in range(128))
        maps=[[(a*i+b)%n>=k for i in [1,2,3]] for a in range(n) for b in range(n)]
        assert sum(all(m) for m in maps)==triples
        assert sum(m[0] and m[1] for m in maps)==residual**2
        from math import ceil
        count=ceil(8*log(1000)/float(parity)**2)
        row('threshold and blocks for <=.001 per error',parity/2,count)
def H(p):return -p*log(p)-(1-p)*log(1-p)
p=.5*(1+float(by)*sin(.1))
info=log(2)-H(p)
row('correct wrong I_nats I_bits',p,1-p,info,info/log(2))
row('correct wrong missing unresolved revoked per preparation',.9*p,.9*(1-p),.05,.03,.02)
flagH=-sum(u*log(u) for u in (.90,.05,.03,.02))
row('flags, flags+valid bit only nats',flagH,flagH+.9*log(2))
# Independent fair outputs. No side information or residual memory.
N=127
eV=8.617333262e-5*2.7255
d=N*log(2)
row('heat kBT infinite, C=1000, bits at 10% cap',d,1000*expm1(d/1000),1000*log(1.1)/log(2))
def root(target):
    lo,hi=1/(1+exp(1)),.5
    for _ in range(100):
        md=(lo+hi)/2
        if H(md)<target:lo=md
        else:hi=md
    return hi
p0=1/(1+exp(1))
for err in [0,.001]:
    target=H(p0)+(d-(H(err)+127*err*log(2) if err else 0))/1024
    assert target<log(2)
    p1=root(target)
    assert abs(H(p1)-target)<1e-14
    row('err ideal-Gibbs-envelope heat[kBT] T/T0',err,1024*(p1-p0),1/log((1-p1)/p1))
row('1024 Gibbs bits at 10% cap',1024*(H(1/(1+exp(1/1.1)))-H(p0))/log(2))
H0=67.4e3/3.085677581491367e22*6.582119569e-16
M=2.435e27
crit=3*M**2*H0**2
red=.2133979779
for name,rate in [('fresh bit',log(2)),('minimum mutual information',info),('pair lower 127',7*log(2)/127)]:
    rate_limit=crit*H0/(eV*rate*red)
    row(name+' max reset rate[eV4], fraction Planck',rate_limit,rate_limit/M**4)

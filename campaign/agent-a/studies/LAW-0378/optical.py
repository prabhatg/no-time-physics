"""Fourier network with traced internal modes. SymPy exact, Arb for tail bounds."""
from itertools import permutations, product
from math import factorial, prod
from hashlib import sha256
from pathlib import Path
from sympy import Rational as Q, I, sqrt, expand, conjugate, Matrix
from flint import arb as R, ctx
ctx.prec=192
print('plan',sha256(Path('opticalplan.md').read_bytes()).hexdigest())
def out(*xs):
    print(*(x.str(13) if isinstance(x,R) else x for x in xs))
def real(t):
    a=expand(t)
    return R(str(a.coeff(sqrt(3),0)))+R(3).sqrt()*R(str(a.coeff(sqrt(3))))
perm=list(permutations(range(3)))
states=[n for n in product(range(4),repeat=3) if sum(n)==3]
def H(x,y,z): return (x-y)*(y-z)*(z-x)//2
def F(x,y,z): return (x-y)**4
def M(x,y,z): return (x-y)**2*(x+y-2*z)**2
def mean(p,f):return expand(sum(a*f(*n) for n,a in p.items()))
def calc(b,c):
    G=Matrix([[1,b,conjugate(c)],[b,1,b],[c,b,1]])
    C=b*b*c
    S=2*b*b+c*conjugate(c)
    assert G.is_positive_semidefinite
    w=(-1+I*sqrt(3))/2
    p={}
    for n in states:
        o=[j for j,x in enumerate(n) for k in range(x)]
        # Slots carry output port o and assigned input s in ket, t in bra.
        m=sum(w**(sum(o[k]*(s[k]-t[k]) for k in range(3))%3)
              *prod(G[t[k],s[k]] for k in range(3)) for s in perm for t in perm)
        p[n]=expand(m/(27*prod(factorial(x) for x in n)))
        a,d=C.as_real_imag()
        closed=((1+S+2*a)/27 if max(n)==3 else
                (2-S+4*a)/9 if max(n)==1 else
                (1-a+H(*n)*sqrt(3)*d)/9)
        assert p[n]==expand(closed) and p[n]>=0
    assert expand(sum(p.values()))==1 and mean(p,F)==mean(p,M)
    assert mean(p,H)==expand(2*sqrt(3)*C.as_real_imag()[1]/3)
    out('det p300 p111 p210 p201 fourth H',G.det(),p[3,0,0],p[1,1,1],p[2,1,0],p[2,0,1],mean(p,F),mean(p,H))
    return p
b=Q(1,2)
A=calc(b,I*b)
B=calc(b,-I*b)
null=calc(b,b)
classical=calc(Q(0),Q(0))
identical=calc(Q(1),Q(1))
mixture={n:expand((A[n]+B[n])/2) for n in states}
assert mean(mixture,H)==0 and all(A[n]==B[n[::-1]] for n in states)
# Every polynomial count moment through degree two agrees.
for ex in product(range(3),repeat=3):
    if sum(ex)>2:continue
    f=lambda *n:prod(x**j for x,j in zip(n,ex))
    assert mean(A,f)==mean(B,f)
eff=[Q(3,4),Q(4,5),Q(17,20)]
def acceptance(n,s): return prod(eff[j]**x for x,j in zip(n,s))
def twirl(n):return sum(acceptance(n,s) for s in perm)/6
def detect(p,rot):return {n:expand(v*(twirl(n) if rot else acceptance(n,perm[0]))) for n,v in p.items()}
for name,p in [('plus',A),('minus',B),('mixture',mixture),('real',null)]:
    fixed=detect(p,False)
    q=detect(p,True)
    assert mean(q,F)==mean(q,M)
    assert mean(q,H)==expand(mean(p,H)*twirl((2,1,0)))
    out(name,'fixed H, randomized H, total counted, fourth, second of H',mean(fixed,H),mean(q,H),expand(sum(q.values())),mean(q,F),mean(q,lambda *n:H(*n)**2))
    if name=='plus':
        for n,x in q.items():out('plus',n,'ideal, detected per 100000',A[n],100000*real(x))
assert mean(detect(mixture,False),H)!=0
# Adaptive true-occupation veto can copy every clean triple and total unresolved fraction.
for p in (A,B):
    for s in perm:
        for n in states:
            fake=expand(acceptance(n,s)*p[n]/mixture[n])
            assert 0<fake<1 and expand(fake*mixture[n]-acceptance(n,s)*p[n])==0
out('adaptive veto feasible for both signs and all routings')
q=detect(A,True)
N=100000
mu=real(mean(q,H))
accepted=real(expand(sum(q.values())))
m2=real(mean(q,lambda *n:H(*n)**2))
radius=(2*R(4000000).log()/N).sqrt()
guard=mu-radius-R('.02')
se=((m2-mu*mu)/N).sqrt()
out('210 efficiency, H mean, SE, simultaneous radius, guard',twirl((2,1,0)),mu,se,radius,guard)
out('preparations, expected complete, incomplete, H sum, H SE in counts',N,N*accepted,N*(1-accepted),N*mu,N*se)
assert guard>R('.03')
# Additional uniform transmission t on all photons, contamination per original trial fixed.
out('extra per-photon transmission at zero guard',((radius+R('.02'))/mu).root(3))
# Exploratory proof on every detector kernel basis matrix, including misclassification.
def route(n,s):
    return tuple(n[s.index(i)] for i in range(3))
def decode(n,s):
    return tuple(n[i] for i in s)
checked=0
for source,target in product(states,repeat=2):
    f={n:Q(sum(H(*decode(target,s)) for s in perm if route(n,s)==source),6) for n in states}
    assert all(f[n]==H(*n)*f[(2,0,1)] for n in states)
    checked+=1
out('basis matrices in detector response check',checked)

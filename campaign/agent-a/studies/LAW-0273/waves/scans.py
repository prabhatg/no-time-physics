"""First-shell Galerkin accessibility. Pure Python, exact integer bookkeeping."""
from flint import arb as A,ctx
from itertools import product
import math
ctx.prec=160
p=(1,0,0)
def add(u,v):return tuple(i+j for i,j in zip(u,v))
def dot(u,v):return sum(i*j for i,j in zip(u,v))
def sq(u):return dot(u,u)
def show(*args):print(*[v.str(10) if isinstance(v,A) else v for v in args])
def uv(K,L):
    c=2*A.pi()/L
    # outgoing invariant cannot reach 4 even allowing finite detuning W:
    # 4 <= so + 2W c(1+|q|) + W^2
    W=A('.001')
    b=2*c**2*(A(3).sqrt()+1)*K
    bound=b+2*W*c*(1+A(3).sqrt()*K)+W**2
    assert bound<4
    H=K
    while 2*c**2*(A(3).sqrt()+1)*H < 4:H+=1
    assert 2*c**2*(A(3).sqrt()+1)*H>4
    show('axis_cap inherited so_max W_relaxed upper minK minN',K,b,bound,H,3*H)
def scan(L,K):
    f=2*math.pi/L
    roots=[math.sqrt(x) for x in range(3*K*K+1)]
    e=[math.sqrt(1+f*f*x) for x in range(3*K*K+1)]
    W=.001
    peaks={'triad':[],'pair':[]}
    for x in range(-K,K+1):
        for y in range(K+1):
            for z in range(y+1):
                q=x,y,z
                if sq(q)==0:continue
                P=add(p,q)
                E=f*(1+roots[sq(q)])
                if x<K:peaks['triad'].append((abs(e[sq(P)]-E),q,(P,)))
                if 2*math.sqrt(1+f*f*sq(P)/4)>E+W+1.e-10:continue
                # Restricted constructive search, components of r-s in [-2,2]
                for d in product(*(range(-2+(a%2),3,2) for a in P)):
                    if d<(0,0,0):continue
                    r=tuple((i+j)//2 for i,j in zip(P,d))
                    s=tuple(i-j for i,j in zip(P,r))
                    if max(map(abs,r+s))>K:continue
                    peaks['pair'].append((abs(e[sq(r)]+e[sq(s)]-E),q,(r,s)))
    c=2*A.pi()/L
    for chan,hits in peaks.items():
        if not hits:
            print(L,K,chan,'empty')
            assert chan=='pair' and K=={32:18,36:21}[L]
            continue
        gap,q,legs=min(hits)
        assert add(p,q)==tuple(map(sum,zip(*legs)))
        exact=sum((1+c*c*sq(t)).sqrt() for t in legs)-c*(1+A(sq(q)).sqrt())
        assert abs(exact-gap)<1.e-12 or abs(exact+gap)<1.e-12
        show(L,K,chan,legs,'to',p,q,'signed gap',exact,'number in windows',*[sum(h[0]<limit for h in hits) for limit in [.001,.0001,2*math.pi/20000]])
        if chan=='pair':
            # continuous retune exact resonance: x=(mL/2pi)^2. E=1+sqrt(q.q).
            a,b=map(sq,legs)
            E=1+A(sq(q)).sqrt()
            X=((E**2+a-b)/(2*E))**2-a
            assert X>0 and E**2>abs(a-b)
            L0=2*A.pi()*X.sqrt()
            assert ((X+a).sqrt()+(X+b).sqrt()).overlaps(E)
            show('exact_resonant_mL and ppm shift',L0,(L0/L-1)*10**6)
def elastic(L,N):
    c=2*A.pi()/L
    q,r,s=(-1,2,2),(0,0,2),(0,2,0)
    assert add(p,q)==add(r,s) and list(map(sq,[p,q,r,s]))==[1,9,4,4]
    invariants=[v*c**2 for v in (8,-4,-4)]
    ampl=sum(t**2/(1-t) for t in invariants)
    assert ampl>0
    def chord(k):
        return A(2*N)/L*sum((A.pi()*j/N).sin()**2 for j in k).sqrt()
    def gap(w):return w(r)+w(s)-w(p)-w(q)
    show('elastic',L,'tree, lattice, leapfrog',ampl,gap(chord),gap(lambda k:16*(chord(k)/16).asin()))
for L,N in [(32,56),(36,64)]:
    elastic(L,N)
    uv(N//3,L)
    for K in [N//3,N//2-1,2*N//3]:scan(L,K)

"""Neutral-memory alternatives. Dimensionless energies in units of the gap."""
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter
from math import pi, sqrt, exp, factorial
import mpmath as mp

# Exact parity-reduced dimer.
mp.mp.dps=56
for s in ('.01','.025','.05'):
    r=mp.mpf(s)
    def e(p):
        H=mp.diag([0]+[1]*7)
        for i in range(7):
            H[i,i+1]-=r
            H[i+1,i]-=r
        for i in range(8):
            H[i,7-i]-=p*r
        return mp.eigsy(H,eigvals_only=True)[0]
    half=(e(-1)-e(1))/2
    print('dimer',s,'half',mp.nstr(half,10),'scaled',mp.nstr(half/r**8,10))
    assert abs(half/r**8-8)<1

# Four neutral bits per vertex. Exact order-eight amplitudes by counting 
# insertions in the unrotated bit basis, with resolvents after each move.
def edge(x,y,c):
    bits=1<<(4*c+3)
    for a in (x,y):
        bits |= 7<<(4*a)
    return (x,y,bits)
def step(q,b,op):
    x,y,bits=op
    h=list(q)
    h[x]-=1
    h[y]+=1
    return tuple(h),b^bits
def cost(q,b,ground):
    return sum(k*k for k in q)+b.bit_count()-ground
def route(ops):
    B=0
    for _,_,bits in ops: B^=bits
    letters=ops+[(0,0,1<<i) for i in range(B.bit_length()) if B>>i&1]
    assert len(letters)==8
    # dynamic programming over the subsets of letters
    m={0:((1,0,0),0,F(1))}
    for S in range(255):
        q,b,t=m[S]
        for i,op in enumerate(letters):
            if S>>i&1: continue
            T=S|1<<i
            u,c=step(q,b,op)
            h=cost(u,c,1) if T!=255 else 1
            assert h>0
            q0,b0,t0=m.get(T,(u,c,0))
            assert q0==u and b0==c
            m[T]=(u,c,t0+t/h)
    assert m[255][:2]==((0,1,0) if len(ops)==1 else (0,0,1),0)
    return m[255][2]
t1=sum(route([edge(0,1,c)]) for c in (0,1))
t2=route([edge(0,1,1),edge(1,2,1)])
assert t1==256 and t2==F(80,3)
print('spin-register hoppings',t1,t2)
# all coin choices and orders for one oriented square
den=Counter()
for ends in product(range(2),repeat=4):
    ops=[edge(i,(i+1)%4,(i+c)%4) for i,c in enumerate(ends)]
    for word in permutations(ops):
        q,b=(0,0,0,0),0
        d=[]
        for h in word:
            q,b=step(q,b,h)
            d.append(cost(q,b,0))
        if d[-1]==0: den[tuple(d[:3])]+=1
assert sum(den.values())==48
K=sum(F(2*v,a*b*c) for (a,b,c),v in den.items())
print('square costs and counts',sorted(den.items()),'K',K)
curv=2*t1+24*t2
assert curv==1152
A=4*pi/137.035999206
print('bare curvature coefficient',curv,'harmonic eta proxy %.9g'%((A*float(K))**2/curv))
for r in (.01,.025,.05):
    print('r',r,'static onsite overlap %.9g direct hop ratio %.9g photon band/rest %.8g'%(2*r/sqrt(1+4*r*r),(1+4*r*r)**(-3.5),2*sqrt(3)*A*float(K)*r**4))

# Leturcq et al., arXiv:0812.3826 Fig 3f and 3g. Blue trace readings in pixels.
# n=0 unresolved. n=1.. from negative bias f, n=2.. from positive bias g.
def compare(name,n,zero,points):
    a,b=zero-points[0][1],zero-points[1][1]
    S=(n+1)*b/a
    print(name,'S %.6g elastic probability %.6g'%(S,exp(-S)))
    print('absolute voltage steps mV',*[round(abs(x-u)/8.4,3) for (x,y),(u,v) in zip(points,points[1:])])
    for i,(_,y) in enumerate(points[2:],2):
        q=(n+1)**i*factorial(n)/factorial(n+i)
        def values(error,baseline):
            return [(b+e2+e0)**i/(a+e1+e0)**(i-1) for e1,e2,e0 in product((-error,error),(-error,error),(-baseline,baseline))]
        vals=values(2,1)
        print('n',n+i,'observed',zero-y,'range',zero-y-3,zero-y+3)
        for model,c in [('oscillator',q),('geometric',1)]:
            print(model,'center %.4g interval %.4g %.4g'%(c*b**i/a**(i-1),c*min(vals),c*max(vals)))
compare('f-negative',1,317,[(920,295),(907,270),(893,287),(878,285),(865,300),(856,309)])
compare('g-positive',2,458,[(951,431),(966,419),(980,412),(997,418),(1010,394)])
# independent activation check, Fig 2g thermal line and spacing
print('thermal minus spacing normalized %.6g'%((.96-.88)/sqrt(.08**2+.15**2)))

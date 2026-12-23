"""Moment and exact arithmetic replay, independent of LAW-0431's eigensolver and path-pair sum."""
import numpy as np
from math import pi,sqrt,cos,sinh,asinh,log,exp
from itertools import product,combinations,permutations
from collections import defaultdict
rng=np.random.default_rng(432)
# C times sqrt(3) in Gaussian integers. Evolve the full density matrix at count positions.
M=[[0,1,1,1],[1,0,1j,-1j],[1,-1j,0,1j],[1,1j,-1j,0]]
def plus(x,j):return tuple(a+int(k==j) for k,a in enumerate(x))
def trial(tag,phase):
    x=(1,0,0,0)
    rho={(x,0,x,0,0):1}
    # Use a formal cube root. Exponents modulo three are stored separately.
    for r in range(2,5):
        out=defaultdict(complex)
        for (x,i,y,j,g),v in rho.items():
            for a,b in product(range(4),repeat=2):
                if (tag and a!=b) or a==i or b==j:continue
                h=(g+(a-b if phase and r==2 else 0))%3
                out[plus(x,a),a,plus(y,b),b,h]+=M[a][i]*v*complex(M[b][j]).conjugate()
        rho=out
    coeff=[sum(v for (x,i,y,j,g),v in rho.items() if x==y==(1,1,1,1) and i==j and g==e) for e in range(3)]
    assert coeff[1]==coeff[2]
    return int((coeff[0]-coeff[1]).real)
for i,j in product((0,1),repeat=2):
    p=trial(i,j);assert p==((6 if i else 3) if j else (6 if i else 12))
    print('marked',i,'phased',j,'return',p,'/ 27')
C=np.array(M,complex)/sqrt(3)
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
I=np.eye(4)
# Each Fourier layer has compressed velocity operators satisfying the Clifford identities.
V=[]
for t in T.T:
    A=np.diag(t)
    V.append((A+C@A@C)/2)
for i,j in product(range(3),repeat=2):
    assert np.allclose(V[i]@V[j]+V[j]@V[i],(2/9)*(i==j)*I)
print('9 midpoint Clifford identities, speed 1/3')
def bound(s):return asinh(sinh(s/sqrt(3))/sqrt(3))
for n in range(1000):
    u=rng.normal(size=3);u/=np.linalg.norm(u)
    s=rng.uniform(.01,6)
    R=np.diag(np.exp(.5*s*(T@u)))
    actual=np.linalg.norm(R@C@R,2)
    q=np.cosh(2*s*u/sqrt(3)).mean()
    assert abs(2*log(actual)-np.arccosh(q))<1e-10
    assert log(actual)<=bound(s)+1e-12
print('1000 arbitrary tilt checks')
def rate(v):
    h=sqrt(3)*v
    if h>=1-1e-12:return log(3)
    b=asinh(sqrt((3*h*h-1)/(1-h*h)))
    return 2*(h*b-bound(b*sqrt(3)))
for v in [.34,.36,.4,.45,.5,.55,1/sqrt(3)]:
    print('speed %.8f rate %.9f centered tail at 128 %.8e'%(v,rate(v),exp(-128*rate(v))))
for n in (2,4,8,16,32,64):
    print('steps',n,'ray probability %.9e'%(3.**(1-n)))
# Full tags. Every squared fermionic minor agrees with uniform random derangement.
D=[p for p in permutations(range(4)) if all(j!=k for j,k in enumerate(p))]
assert len(D)==9
def determinant(rows,cols):
    ans=0
    for p in permutations(cols):
        v=(-1)**sum(a>b for a,b in combinations(p,2))
        for r,c in zip(rows,p):v*=M[r][c]
        ans+=v
    return ans
checks=0
for k in range(5):
    for A,B in product(combinations(range(4),k),repeat=2):
        d=determinant(A,B)
        matches=sum(sorted(p[i] for i in B)==list(A) for p in D)
        assert 9*int(d.real*d.real+d.imag*d.imag)==matches*3**k
        checks+=1
print('squared minors',checks,'derangements',len(D))
# Recheck LAW-0431 two-arm power with integer hypergeometric comparisons.
from math import comb
power=0
for a,b in product(range(101),repeat=2):
    t=a+b
    if 100*sum(comb(100,j)*comb(100,t-j) for j in range(a,min(t,100)+1))<=comb(200,t):
        power+=comb(100,a)*comb(100,b)*4**a*5**(100-a)*8**(100-b)
print('four-step one-sided power %.9f'%(power/9**200))

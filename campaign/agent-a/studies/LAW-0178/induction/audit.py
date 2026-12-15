"""Check normalized tests in protocol.md. All numerical controls synthetic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import math
import numpy as np
from scipy.special import j0
import z3 as z

checks = []
def check(label, result, *terms):
    s=z.Solver()
    s.add(*terms)
    print(label,s.check())
    assert s.check()==result
    checks.append(result)

print('angle  ground  copies-N  replicated  shared  matched-cosine')
for theta in (0.,.01,.5,np.pi/2):
    for J in (0.,1.):
        A=np.roll(np.eye(4),1,axis=1)*np.exp(1j*theta/4)
        e=np.linalg.eigvalsh(-J*(A+A.T.conj()))[0]
        assert abs(e+2*J*np.cos(theta/4))<1.e-13
        for N in (1,2,8,64):
            assert abs(N*(e+2*J)-2*J*N*(1-np.cos(theta/4)))<1.e-11
            print(f'{theta:.9g} {e:.10g} {N} {N*(e+2*J):.10g} {e+2*J:.10g} {N*J/8*(1-np.cos(theta)):.10g}')
print('p   Bbefore  Bafter  Pbefore Pafter  nats_per_retained')
for k in range(1,5):
    p=2.**-k
    b0,b1=1.5*p**4,1.5*p
    q0,q1=1-j0(p**2)**2,p**3*(1-j0(1/p)**2)
    assert 0 < q0 < q1 and b0 < b1
    print(p,b0,b1,format(q0,'.10g'),format(q1,'.10g'),format(-np.log(p)-(1/p-1)*np.log1p(-p),'.10g'))
a=z.Real('a')
check('fixed-kick',z.unsat,a>6,3*a-8<=0)
check('weighted-variance',z.unsat,2*a-12-2*a>=0)
check('finite-running-bill-and-old-sufficient',z.unsat,a>16,a-8<=0)
j=z.Int('j')
check('overlapping-triples',z.unsat,j>=3,j<=5,64-10*j-2<12)
u,v,w=z.Reals('u v w')
check('closed-bound',z.unsat,u>=0,v>=0,w<=9*u*u+9*u,
      w+14*u*v+9*v+9*v*v>9*(u+v)**2+9*(u+v))
check('variable-count-vacuum',z.unsat,u!=v,w!=0,u*w==v*w)
check('compensation',z.sat,u==1,v==2,w==-1,u==v+w)
print('n inventory Q W c a ratio fine')
count=fine=joint=0
for n in range(1,9):
    for r in combinations_with_replacement(range(8),n):
        Q=sum((y%4+1)**2*(4 if y<4 else 1) for y in r)
        if 100*abs(Q-41*n)>41*n: continue
        S=2*sum(y>=4 for y in r)
        W=2*n
        D=W-S
        ratio=F(12*Q,5*n)
        tighter=(1000*abs(Q-41*n)<=41*n)
        count+=1
        fine+=tighter
        joint+=any(abs(k*W/(24*math.pi)-1)<=.01 for k in range(1,39))
        print(n,','.join('DP'[y//4]+str(1+y%4) for y in r),Q,W,
              F(S+3*D,120),F(2*S+11*D,720),ratio,tighter)
print('survivors',count,fine,joint)
ys=z.Ints('d1 d2 d3 d4 p1 p2 p3 p4')
n=sum(ys)
Q=sum(b*c for b,c in zip(ys,[4,16,36,64,1,4,9,16]))
base=[y>=0 for y in ys]+[n>=1,n<=8,100*z.Abs(Q-41*n)<=41*n]
check('one-field',z.unsat,*base,n==1)
check('mixture',z.sat,*base,*[y==k for y,k in zip(ys,[1,0,0,3,0,0,1,0])])
check('joint',z.unsat,*base,z.Or(*[2*n*k==76 for k in range(1,39)]))
check('fixed-vector-SM',z.unsat,j>=1,49*j-48>=75,49*j-48<=76)
print('Z3',z.get_version_string(),checks.count(z.unsat),'unsat',checks.count(z.sat),'sat')

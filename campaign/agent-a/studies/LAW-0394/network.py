"""All record cuts, an indistinguishable simple graph and independent-copy readout."""
from itertools import product,combinations
from math import log,ceil,exp,pi
import numpy as np
from scipy.stats import binom
import z3 as z
letters=range(3); logd=log(3)
def V(s,r):return (r,(r+s)%3,(r-s)%3)
C={(r,s,(r+s)%3,(r-s)%3) for s,r in product(letters,repeat=2)}
D={(a,b,(b-a)%3,(a+b)%3) for a,b,_,_ in C}
assert C&D=={(0,)*4}
for code in [C,D]:
    for i,j in combinations(range(4),2):
        assert len({(v[i],v[j]) for v in code})==9
for x in product(letters,repeat=4):
    assignments=[r for r in C if tuple((u+v)%3 for u,v in zip(r,x)) in C
                 and tuple((u-v)%3 for u,v in zip(r,x)) in D]
    assert assignments==([x] if x in C else [])
print('K43 checked all 81 exterior words, 9 unique surviving assignments')
# Entropy in trits
for p in [[1/3]*3,[.5,1/3,1/6],[1.,0,0]]:
    psi=np.zeros((3,)*6)
    for s,r,t in product(letters,repeat=3):
        psi[V(s,r)+V(s,t)]=np.sqrt(p[s])/3
    h=-sum(v*log(v) for v in p if v)/logd
    mismatch=0
    for bits in product(range(2),repeat=6):
        i,j=sum(bits[:3]),sum(bits[3:])
        order=sorted(range(6),key=lambda k:1-bits[k])
        M=psi.transpose(order).reshape(3**sum(bits),-1)
        ev=np.linalg.svd(M,compute_uv=False)**2
        S=-sum(v*log(v) for v in ev if v>1e-15)/logd
        if sum(bits)==2 and (i==1 or p[0]==1/3):assert np.allclose(M@M.T,np.eye(9)/9,atol=1e-14,rtol=0)
        def cut(w):
            return min((3-i if a else i)+(3-j if b else j)+w*(a!=b)
                       for a,b in product(range(2),repeat=2))
        assert abs(S-cut(h))<1e-12
        mismatch+=abs(S-cut(1))>1e-10
    print('h in trits %.9g weighted matches 64 capacity mismatches %d'%(h,mismatch))
    assert mismatch==(0 if p[0]==1/3 else 32)
def check(label,*conditions,expected=z.unsat):
    sl=z.Solver();sl.add(*conditions);answer=sl.check()
    print(label,answer);assert answer==expected
    if answer==z.sat:
        m=sl.model();assert all(z.is_true(m.eval(v,model_completion=True)) for v in conditions)
i,j=z.Ints('i j'); w,h=z.Reals('w h');a,b=z.Bools('a b')
f=lambda i,a:z.If(a,3-i,i)
cost=lambda a,b:w*(f(i,a)+f(j,b))+z.If(a==b,0,h)
check('beat majority',0<=i,i<=3,0<=j,j<=3,w>0,h>=0,h<=w,cost(a,b)<cost(i>=2,j>=2))
B=z.Bools('b0 b1 b2 b3 b4 b5 b6')
check('split K43 across <=2',z.Or(*B),z.Not(z.And(*B)),sum(z.If(i!=j,1,0) for i in B[:4] for j in B[4:])<=2)
# A different split with exactly the same one- and two-body entropy vector
T=z.Bools('t0 t1 t2 t3 t4 t5')
check('pair ambiguity',T[0],z.Not(T[1]),sum(z.If(t,1,0) for t in T)==3,
      *[z.And(*[f(z.If(x,1,0)+z.If(y,1,0),r)+f(z.If(x,0,1)+z.If(y,0,1),s)+int(r!=s)>=2
       for r,s in product((False,True),repeat=2)]) for x,y in combinations(T,2)],expected=z.sat)
q,e,zr=z.Ints('q e zr')
check('charge leak',(q-e)%3==0,(zr+e)%3==0,(q+zr)%3!=0)
check('no flux with charge',(q-e)%3==0,e==0,q%3!=0)
check('extra bulk trit',q>=27,q<=9)
n=ceil(2*log(20/.05)/(4/27)**2)
# Decode each test separately. Strictly above midpoint => triad.
th=int(n*(1+5/27)/2)
miss=binom.cdf(th,n,2/3)
fp=binom.sf(th,n,14/27)
print('SWAP per triple',n,'copies',20*n,'Hoeffding %.7g exact any error %.7g'%(20*exp(-n*(4/27)**2/2),1-(1-miss)*(1-fp)**9))
for d in (1,2):print('stack',d,'nats %.7g G/ell^2 per cell %.7g'%(d*logd,1/(4*d*logd)))
X=np.roll(np.eye(3),1,axis=0);Z=np.diag(np.exp(2j*pi*np.arange(3)/3))
U=np.zeros((27,3))
for s,r in product(letters,repeat=2):U[np.ravel_multi_index(V(s,r),(3,3,3)),s]=1/np.sqrt(3)
assert np.linalg.norm(np.kron(np.eye(3),np.kron(X,X.T))@U-U@X)<1e-14
assert np.linalg.norm(np.kron(Z.conj(),np.kron(Z,np.eye(3)))@U-U@Z)<1e-14
print('Weyl logical X,Z intertwined, wrong-side product defect %.8g'%np.linalg.norm((X@Z-Z@X)/np.sqrt(3)))
for t in [1,.5]:print('temperature',t,'pull %.6g'%((3.046+4*t**4/7-2.99)/.17))

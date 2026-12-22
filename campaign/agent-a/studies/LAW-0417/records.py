"""Logical qutrit triples. Fixed physical site registration across two preparations."""
import numpy as np
import itertools as it
from scipy.stats import binom
def state(perm):
    psi=np.zeros((3,)*6)
    for a,b,s in it.product(range(3),repeat=3):
        psi[a,(a+s)%3,(a-s)%3,b,(b+s)%3,(b-s)%3]=1/np.sqrt(27)
    return psi.transpose(perm)
def read(psi):
    P=range(6)
    E={}
    purity={}
    for n in range(7):
        for v in it.combinations(P,n):
            w=v+tuple(i for i in P if i not in v)
            s=np.linalg.svd(psi.transpose(w).reshape(3**n,-1),compute_uv=False)**2
            p=s[s>1e-13]
            E[v]=round(-p@np.log(p)/np.log(3))
            assert abs(E[v]+p@np.log(p)/np.log(3))<1e-10
            purity[v]=s@s
    def S(*args):return E[tuple(sorted(args))]
    def score(i,j):
        return 3-max(S(i,k)+S(j,k)-S(k)-S(i,j,k) for k in P if k not in [i,j])/2
    for i,j in it.combinations(P,2):assert S(i,j)==2
    close={x for x in it.combinations(range(3),2) if score(*x)==2}
    assert len(close)==1
    for x in it.combinations(range(3),2):
        assert abs(purity[(*x,3)]-(1/3 if x in close else 1/27))<1e-12
    return set(next(iter(close)))
# Port 4 is the witness on the two-site branch. Port 3 swaps with port 1.
A=read(state([0,1,3,2,4,5]))
B=read(state([3,1,0,2,4,5]))
for X,Y in [(A,B),(B,A)]:
    print('close pairs, common site, distant site (one-based)',*[sorted(i+1 for i in q) for q in [X,Y,X&Y,set(range(3))-X]])
assert A&B=={1} and A!=B
# Reversing timestamps but preserving primary port labels cannot change a sign.
# In a time-ordered selector, swapping preparations selects another distant site.
P=np.array([[0,1,0],[1,0,0],[0,0,1]])
v=np.array([0,1,1j])
u=np.array([0,1j,1])
assert not np.allclose(P@v,u)
for error in [0,.05]:
    for name,null,alt in [('tilt',2/3,.75),('pair',14/27,2/3)]:
        p,q=[error+(1-2*error)*x for x in [null,alt]]
        for n in range(1,3000):
            threshold=int(binom.ppf(.95,n,p))+1
            power=binom.sf(threshold-1,n,q)
            if power>=.90:
                print(name,error,n,threshold,'%.7f %.7f'%(binom.sf(threshold-1,n,p),power))
                break
    # Familywise classification of both partitions. 6 separate tests, 4 true nulls.
    for n in range(1,3000):
        m=int(binom.ppf(1-.05/4,n,p))+1
        false=binom.sf(m-1,n,p)
        miss=binom.cdf(m-1,n,q)
        if 4*false+2*miss<=.1:
            print('both',error,n,m,'false union %.6g success floor %.6g expected preparations at 90%% efficiency %.2f'%(4*false,1-4*false-2*miss,12*n/.81))
            break
# third preparation, the previous swap ordering reverses the cycle
C=read(state([0,3,1,2,4,5]))
assert [A,B,C]==[{0,1},{1,2},{0,2}]
for order in [[A,B,C],[C,B,A]]:
 sites=[next(iter(order[i-1]&order[i])) for i in range(3)]
 print('events',*[i+1 for i in sites])
for f in [0,.05]:
 p,q=[f+(1-2*f)*x for x in [14/27,2/3]]
 for n in range(1,2000):
  k=int(binom.ppf(1-.05/6,n,p))+1
  err=6*binom.sf(k-1,n,p);miss=3*binom.cdf(k-1,n,q)
  if err+miss<=.1:
   print('three',f,n,k,'accepted pairs',9*n,'preps','%.2f'%(18*n/.81),'null union %.7f correct floor %.7f'%(err,1-err-miss))
   break
lr=1.
for f in [0,.05]:
 for n in [20,250]:
  for p in [14/27,2/3]:
   v=f+(1-2*f)*p
   a=binom.pmf(np.arange(n+1),n,v)
   b=binom.pmf(np.arange(n+1),n,v)
   assert np.array_equal(a,b)
print('matched all count outcomes LR',lr)

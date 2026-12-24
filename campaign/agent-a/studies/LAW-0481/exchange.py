"""Finite permutation kernels, entropy certificate, exact path sums on a tritter."""
import itertools as it, math
import numpy as np
from scipy.special import xlogy
from scipy.stats import binom

def cycles(g):
    unseen=set(range(len(g)))
    sizes=[]
    while unseen:
        i=min(unseen)
        k=0
        while i in unseen:
            k+=1
            unseen.remove(i)
            i=g[i]
        sizes.append(k)
    return sizes

def values(g,v):
    shape=cycles(g)
    moved=len(g)-shape.count(1)
    sign=(-1)**(len(g)-len(shape))
    p=v*v
    q=(1+math.sqrt(2*p-1))/2
    return [sign*v**moved,sign,1 if moved==0 else 0,
            sign*math.prod(q**k+(1-q)**k for k in shape),1 if sign==1 else -p]

def gram(n,v=.8):
    ps=list(it.permutations(range(n)))
    tags=np.column_stack((np.full(n,math.sqrt(v)),np.eye(n)*math.sqrt(1-v)))
    overlap=tags@tags.T
    vals={g:values(g,v) for g in ps}
    for g in ps:
        assert abs(vals[g][0]-vals[g][1]*math.prod(overlap[i,j] for i,j in enumerate(g)))<1e-10
    rows=[]
    for a in ps:
        inv=np.argsort(a)
        rows.append([vals[tuple(inv[i] for i in b)] for b in ps])
    return ps,np.array(rows).transpose(2,0,1)

print('n ranks (diffuse sign zero binary parity) S lower S actual S upper (nats)')
for n in range(2,6):
    ps,M=gram(n)
    w=np.linalg.eigvalsh(M)
    assert w.min()>-1e-10
    ranks=np.sum(w>1e-10,axis=1).tolist()
    assert ranks[:3]==[math.factorial(n),1,math.factorial(n)]
    x=w[0]/math.factorial(n)
    S=-sum(xlogy(x,x))
    dist=binom(n,.2)
    lo=sum(dist.pmf(j)*math.log(math.factorial(n)//math.factorial(n-j)) for j in range(n+1))
    hi=lo-n*(.2*math.log(.2)+.8*math.log(.8))
    assert .2*math.lgamma(n+1)<=lo+1e-10 and lo<=S+1e-10 and S<=hi+1e-10
    print(n,ranks,'%.7f %.7f %.7f'%(lo,S,hi))
    if n==3:
        U=np.exp(2j*math.pi*np.outer(range(n),range(n))/n)/math.sqrt(n)
        total=np.zeros(5)
        bunch=np.zeros(5)
        for out in it.combinations_with_replacement(range(n),n):
            a=np.array([math.prod(U[j,i] for j,i in zip(out,g)) for g in ps])
            prob=(a.conj()@M@a).real/math.prod(math.factorial(out.count(i)) for i in set(out))
            assert min(prob)>-1e-10
            total+=prob
            if len(set(out))==1: bunch+=prob
        assert np.max(abs(total-1))<1e-10
        assert np.max(abs(bunch-[.104/9,0,1/9,0,(3-3*.64)/9]))<1e-10
        print('all exit together',*(('%.8f'%abs(t)) for t in bunch))

# Conditional finite lab design. Independent resolved triples, any one of three ports.
e=.90
b=1e-4
signal=.104/9
s1=b+(1-b)*e**3*signal
for n in range(1,10000):
    k=int(binom.isf(.01,n,b))+1
    power=binom.sf(k-1,n,s1)
    if power>=.99:
        print('trials %d threshold %d size %.8f power %.8f alt %.9f'%(n,k,binom.sf(k-1,n,b),power,s1))
        break
print('conditional common tag survival .8^3',format(.8**3,'.3f'))
for v in [.8,.95,.99]:
    print('v %.2f asymptotic entropy coefficient %.2f'%(v,1-v))
# Bound retained weight with 2^n dimensions, using j*=argmin over integer cuts.
from fractions import Fraction as F
for n in [5,50,100,200,500,1000,2000]:
    cdf=0
    pm=4**n
    falling=1
    best=F(1)
    cut=0
    den=5**n
    for j in range(1,n+1):
        cdf+=pm
        pm=pm*(n-j+1)//(4*j)
        falling*=n-j+1
        if falling<2**n:continue
        upper=F(cdf,den)+F(2**n,falling)
        if upper<best:best,cut=upper,j
        if F(cdf,den)>=best: break
    print('D=2 v=.8 n %d j %d upper bound (rounded) %.7g'%(n,cut,float(best)))

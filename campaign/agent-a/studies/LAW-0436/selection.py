from math import factorial,lgamma,log2,log,comb,ceil
from itertools import permutations,combinations
import numpy as np
def lb(n,bias):
    q=(1+(n-1)*bias)/n
    H=0 if q==1 else -q*log2(q)-(1-q)*log2((1-q)/(n-1))
    return max(0,lgamma(n+1)/log(2)-n*H)
def chain(n,bias):
    q=bias+(1-bias)/n
    if bias==1:return log2(factorial(n))
    total=0
    for m in range(1,n+1):
        s=bias/m+(1-bias)/n
        total+=q*log2(q/s)+(1-q)*log2((1-q)/(1-s))
    return total
def stored(n,k):return log2(factorial(n)//factorial(n-k))
for n in (2,4,6):
    patterns=np.array([[1 if x in a else -1 for x in range(n)] for a in combinations(range(n),n//2)])
    gram=patterns.T@patterns/len(patterns)
    assert np.allclose(gram,(n*np.eye(n)-1)/(n-1))
    perms=np.array(list(permutations(range(n))))
    outputs=patterns[:,perms]
    assert len({o.tobytes() for o in outputs.transpose(1,0,2)})==factorial(n)
    counts=np.zeros((n,n),dtype=int)
    for i,j in combinations(range(n),2):
        p=np.arange(n)
        p[i],p[j]=j,i
        counts[np.arange(n),p]+=1
    assert np.all(counts[~np.eye(n,dtype=bool)]==1)
    print("ports",n,"matchings",len(perms),"patterns",len(patterns),"specified new partner",1/comb(n,2))
    for k in range(n+1):
        # deterministic +1 guesses on omitted receivers have fair mean
        prediction=outputs.copy()
        prediction[:,:,k:]=1
        b=float((prediction*outputs).mean())
        assert abs(b-k/n)<1e-12
        assert lb(n,b)-1e-8<=chain(n,b)<=stored(n,k)+1e-8
        print('kept',k,'bias %.6f lower %.6f used %.6f'%(b,chain(n,b),stored(n,k)))
for n in (2,3,4):
    z=np.arange(1<<(n*n))[:,None]
    graphs=((z>>np.arange(n*n))&1).reshape(-1,n,n)
    d=np.c_[graphs.sum(1),graphs.sum(2)]
    E=(d*(d-1)-d).sum(1)
    assert E.min()==-2*n and (E==E.min()).sum()==factorial(n)
    print('graphs',n,len(E),'minimizers',int((E==E.min()).sum()))
print('90% accuracy: ports weak chain prefix perfect')
for n in (4,8,16,32,64,128,256,1024):
    print(n,'%.5f %.5f %.5f %.5f'%(lb(n,.8),chain(n,.8),stored(n,ceil(.8*n)),stored(n,n)))
from scipy.optimize import brentq
from scipy.stats import binom
p=brentq(lambda p:chain(4,2*p-1)-2,.5,.99999)
assert p<.87 and chain(4,.74)>2
n,k=267,245
alpha,power=(binom.sf(k-1,n,r) for r in (.87,.95))
assert alpha<=.01 and power>=.99
print('four-level ceiling %.10f size %.10f power %.10f'%(p,alpha,power))
# Independent finite quantum checks. Optimize the binary measurement for
# every receiver and sign string. Compare the chain bound to Holevo information.
def entropy(rho):
    w=np.linalg.eigvalsh(rho)
    w=w[w>1e-13]
    return float(-w@np.log2(w))
n=4
perms=np.array(list(permutations(range(n))))
S=np.array([[1 if i in a else -1 for i in range(n)] for a in combinations(range(n),2)])
rng=np.random.default_rng(436)
for D in (2,4,8,24):
    for label in ('pure','mixed','labels'):
        z=rng.standard_normal((24,D,1 if label=='pure' else 2))+1j*rng.standard_normal((24,D,1 if label=='pure' else 2))
        if label=='labels': z=np.eye(D)[np.arange(24)%D,:,None]
        rho=z@z.conj().transpose(0,2,1)
        rho=rho/np.trace(rho,axis1=1,axis2=2)[:,None,None]
        chi=entropy(rho.mean(0))-np.mean([entropy(r) for r in rho])
        deltas=np.einsum('skj,kab->sjab',S[:,perms],rho)/24
        bias=min(1.,float(np.abs(np.linalg.eigvalsh(deltas)).sum(-1).mean()))
        assert chain(n,bias)<=chi+1e-8 and chi<=log2(D)+1e-8
        print('quantum',D,label,'bias %.7f bound %.7f chi %.7f'%(bias,chain(n,bias),chi))

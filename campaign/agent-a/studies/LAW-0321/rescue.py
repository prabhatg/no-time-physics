from kernels import *
from scipy.special import gammaln
from collections import defaultdict
def tables(k):
    for i,j in product(range(k+1),repeat=2):
        if i+j>k:continue
        for a in range(k-i+1):
            for b in range(min(k-j,k-a)+1):
                v=i+j+a+b-k
                if v>=0: yield [i,j,k-i-j,a,b,k-a-b,k-i-a,k-j-b,v]
def marks(p):
    k=len(p)//3
    return np.array([sum(p[i*k:(i+1)*k]//k==2-i) for i in range(3)])
def poly(x):
    a,b,c=x.T
    return np.column_stack([np.ones_like(a),a,b,c,a*a,b*b,c*c,a*b,b*c,c*a])
def draw(t,k,rng):
    bins=[rng.permutation(k)+k*i for i in range(3)]
    y=[]
    for row in t.reshape(3,3):
        y.extend(rng.permutation(np.concatenate([b[:m] for m,b in zip(row,bins)])))
        bins=[b[m:] for m,b in zip(row,bins)]
    return np.array(y)
def run(n):
    k=n//3
    X=np.loadtxt('order%d.dat'%n)
    # Stored columns after permutation: action, W1, dimension, raw central, log prior matter, log ratio, attenuation
    x=np.array([marks(t) for t in X[:,:n].astype(int)])
    response=-.05*X[:,n]+X[:,n+4]+.5*X[:,n+5]
    theta=np.linalg.lstsq(poly(x),response,rcond=None)[0]
    T=np.array(list(tables(k)))
    x=T[:,[2,4,6]]
    l0=6*gammaln(k+1)-gammaln(3*k+1)-gammaln(T+1).sum(1)
    assert abs(logsumexp(l0))<1e-10
    tilted=.95*softmax(l0+poly(x)@theta)+.05*np.exp(l0)
    rng=np.random.default_rng(321690+n)
    A=[]
    for i in rng.choice(len(T),4096,p=tilted):
        perm=draw(T[i],k,rng)
        assert (marks(perm)==x[i]).all()
        s,w,raw,d=sample(perm,.2);v=quantities(w,n,.2)
        E=np.linalg.eigvalsh(heavy(w,2,1));gap=E[2]-E[0]
        weights=-s*.05+v[0]+l0[i]-np.log(tilted[i])
        A.append([weights,weights+v[1],w[1],*d,*v[2:],gap,*echo(gap,w.sum()*(1+n/9),.2),(np.sqrt(w[1])-1)**2])
    A=np.array(A);p,q=softmax(A[:,:2],axis=0).T
    print('N tables ESS max',n,len(T),fmt([1/(p@p),1/(q@q),max(p),max(q)]))
    for name,col in zip('centralW dim raw links one two length attenuation gap event metric gap2 event2 metric2 flatMSE'.split(),A[:,2:].T):
        print(name,fmt(paired(col,p,q)))
    # exact count marginal before numerical evaluation of the finite spectra
    marginal=defaultdict(float)
    for v,t in zip(x,np.exp(l0)):marginal[tuple(v)]+=t
    vals=[]
    for v,t in marginal.items():
        w=(1+np.array(v))/(1+n/9)
        z=quantities(w,n,.2)
        vals.append([w[1],np.log(t)+z[0],np.log(t)+z[0]+z[1]])
    vol,a,b=np.array(vals).T
    print('unsmeared action off neutral delta',fmt([softmax(a)@vol,(softmax(b)-softmax(a))@vol]))
    # Deterministic seed+proposal reproduce the draws. Save sufficient columns for paired SE.
    save('paired%d.dat'%n,np.column_stack([p,q,A[:,[2,3,4,5,8]]]))
for n in (36,54):run(n)

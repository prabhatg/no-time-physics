import sys,host
from model import *
from scipy.sparse.linalg import expm_multiply
host.rng=np.random.default_rng(319684)
def ring(a,m,q,mode):
    A,B=coeff(a,mode=mode)
    H=matrix(A,B,q,m)
    T,L,M,D,i,j,e=ops(len(a),q,3)
    if mode=='site':
        delta=L-np.roll(L,1,axis=1)
        bias=.5*((L+q)**2-D**2)@a - delta@(a*(-1.)**np.arange(len(a)))/8
        H+=diags(bias)
    return H,L,M
@lru_cache(None)
def op(n):
    T,L,M=graph(n,0,0);i,j=T.nonzero()
    return T,L,M,np.argmax(abs(L[i]-L[j]),axis=1)
def heavy(a,m,R):
    n=len(a)
    T,L,M,loc=op(n)
    j=min(range(1,n-R,2),key=lambda i:abs(i+R/2-(n-1)/2))
    F=np.zeros(n-1);F[j:j+R]=1
    v=(np.r_[0,a[:-1]]+np.r_[a[:-1],0])/2
    T=T.copy();T.data=-.5/np.sqrt(v[loc]*v[loc+1])
    return T+diags(m*M+.5*(L+F)**2@a[:-1]),L,(L+F)[:,j:j+R].mean(1)
def entropy(X):
    p=np.linalg.eigvalsh(X.conj().T@X);p=p[p>1e-14]
    return -p@np.log2(p)
def run(H,L,obs,dt,eta):
    X=ground(H[0])[1];d,phi=ground(H[-1]);P=(L[:,0]%2)[:,None]
    S=[]
    for k,t in enumerate(dt):
        X=expm_multiply(-.5j*t*(H[k]+H[k+1]),X)
        if eta<1:X=np.hstack([X*(1-(1-eta)*P),X*P*np.sqrt(1-eta**2)])
        assert abs(np.linalg.norm(X)-1)<1e-9
        S.append(entropy(X))
    return np.vdot(X,H[-1]@X).real,np.sum(abs(X)**2,axis=1)@obs,d[0],phi[:,0]**2@obs,*S
def lightcase(cuts,dt,mode,eta):
    def get(m,q):
        H,L,M=zip(*(ring(a,m,q,mode) for a in cuts))
        return run(H,L[0],M[0],dt,eta)
    V=sum(cuts[-1]);v=get(0,0);u=get(.02,0);t=get(.02,.25);h=get(.02,.5);z=get(.02,1)
    assert abs(z[0]-u[0])/V<1e-8
    return [(4-v[1])/V,(t[0]-u[0])/V,(h[0]-u[0])/V,(4-v[3])/V,(t[2]-u[2])/V,(h[2]-u[2])/V,(u[0]-u[2])/V,*v[4:]]
def heavycase(cuts,dt,eta):
    out=[]
    for m in [1,2]:
        for R in [1,3,5,7,9]:
            H,L,F=zip(*(heavy(a,m,R) for a in cuts))
            r=run(H,L[0],F[0],dt,eta)
            out.extend([r[1],r[3]])
    return out
def stats(key,A):
    mu=A.mean(0);se=A.std(0,ddof=1)/np.sqrt(len(A))
    for name,u in [('mean',mu),('se',se)]:print(key,name,*('%.8f'%x for x in u))
    return mu,se
rows=[]
for n in (8,12):
    mx=0
    for b in (1,4,16):
        V=[];C=[];counts=[]
        for j in range(8):
            data=[host.sample(n,b) for _ in range(3)]
            counts.extend([d[0][0] for d in data])
            if any(d[1] is None for d in data):continue
            a=np.array([d[1][0] for d in data])
            dt=np.array([d[0][0] for d in data[:2]])/(48*a[:2].sum(1))
            def trial(eta):
                if n==12:return heavycase(a,dt,eta)
                return sum([lightcase(a,dt,mode,eta) for mode in ('site','dual','smooth')],[])
            v=[*dt,*trial(.98)];V.append(v)
            c=trial(1) if b==1 else []
            if c:C.append(c)
            rows.append([n,b,j,*[d[0][0] for d in data],*a.ravel(),*v,*c])
        print('counts',n,b,len(V),min(counts),max(counts))
        mu,se=stats(str(n)+'-'+str(b),np.array(V))
        if b==1:
            ref,err=mu,se;stats('unmarked'+str(n),np.array(C))
        else:mx=max(mx,max(abs(mu-ref)/np.maximum(1e-10,np.hypot(err,se))))
    print('maxz',n,round(mx,5))
if '--write' in sys.argv:open('evolve.dat','w').write(''.join(' '.join('%.11g'%x for x in r)+'\n' for r in rows))
t=open('evolve.dat').read().splitlines();assert len(t)==len(rows)
for r,s in zip(rows,t):assert np.allclose(r,np.fromstring(s,sep=' '),atol=2e-9,rtol=2e-8)

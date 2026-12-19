from search import *
from math import comb, factorial, exp
from scipy.linalg import solve_triangular as solve
from scipy.special import j0
from ensemble import save,fmt
def response(C,m,rho):
    return solve(np.eye(len(C))+m**2/(2*rho)*C,C*.5,lower=False)
def A(n):
    return np.zeros((n,n),int)
def layers(core,l,r):
    n=len(core);F=A(n+l+r)
    F[:l,l:]=1;F[l:n+l,l+n:]=1;F[l:l+n,l:l+n]=core
    return F
def decorate(c,Ds):
    h=len(Ds[0])
    F=np.kron(c,np.ones((h,h),int))
    for i,d in enumerate(Ds): F[i*h:i*h+h,i*h:i*h+h]=d
    return F
def weights(C,labels,eps):
    K=C@C
    U=C*(1-eps)**K
    B=U+U.T+np.eye(len(C))
    return (B/B.sum(1)[:,None]).sum(0)@labels
def action(c,eps):
    k=(c@c)[c>0]
    r=1-eps
    return eps*(len(c)-2*eps*(r**k*(1-2*k*eps/r+k*(k-1)*eps**2/(2*r*r))).sum())
def mirrored(n,r,long):
    def chain(t):return np.triu(np.ones((t,t),int),1)
    k=2*r*n;d=2*r*long
    c=A(2*k);c[:k+d,:k+d]=chain(k+d);c[k+d:,k+d:]=chain(k-d)
    return c
def lane():
    out=[]
    for r in [1,2,4]:
        for n in range(3,8):
            L=mirrored(n,r,1);R=mirrored(n,r,0)
            assert L.sum()-R.sum()==4*r*r
            S=lambda C:len(C)+np.dot(hist(C)[:3],[-2,4,-2])
            assert S(L)==S(R)
            rho=20*r
            x=1-1/(2*rho)
            diff=(response(L,1,rho)-response(R,1,rho)).sum()/rho**2
            exact=.5*x**(2*r*(n-1))*(sum(x**k for k in range(2*r))/rho)**2
            lim=2*exp(-(n-1)/20)*(1-exp(-1/20))**2
            assert abs(diff-exact)<1e-12
            out.append([r,n,diff,lim,diff/lim-1,action(L,.2)-action(R,.2)])
        print('lanes r, max relative error, max action leak',fmt([r,*np.max(abs(np.array(out[-5:])[:,4:]),axis=0)]))
    save('lanes.dat',out)
P=[(1,3,5,0,2,4),(1,3,4,0,5,2)]
def pair():
    M,N=map(adj,P)
    z=[0,1,5,3,2,4]
    H=N[np.ix_(z,z)]
    assert all(np.array_equal(M.sum(i),H.sum(i)) for i in [0,1])
    assert hist(M)==hist(N) and (abs(H-M)).sum()==4
    for c in (M,N):print('base hist chains',*hist(c),*paths(c))
    rng=np.random.default_rng(322684)
    out=[]
    for r in (1,2,4):
        rho=30*r
        for n in range(3,8):
            h=r*n
            for z,D in enumerate((A(h),adj(rng.permutation(h)))):
                U,V=[decorate(c,[D]*6) for c in (M,N)]
                # compute at fixed exterior size: full all-pairs histogram including both boundaries
                l=18*r;q=42*r
                W,X=[layers(c,l,q) for c in (U,V)]
                assert hist(W)==hist(X)
                labels=np.repeat(np.eye(3),[l,len(U),q],axis=0)
                eps=1/(5*6*r)
                leak=(weights(X,labels,eps)-weights(W,labels,eps))/rho
                local=[weights(c,np.ones((len(c),1)),eps)[0]/rho for c in (U,V)]
                assert max(abs(np.array(local)-n/5))<1e-10
                for b in (1,4,16):
                    for p,c in zip(P,(M,N)):
                        u=b*np.arange(6);v=np.array(p)/b
                        assert np.array_equal(c,(u[:,None]<u)&(v[:,None]<v))
                for m in (0,1,2):
                    x=-m**2/(2*rho)
                    T=x*solve(np.eye(h)-x*D,np.ones(h)).sum()
                    # one source / receiver representative per exterior antichain
                    a,b=[response(layers(c,1,1),m,rho)[0,-1] for c in (U,V)]
                    assert abs((b-a)-T**4/2)<1e-12
                    if m:assert b>a
                    if z==0:assert abs(b-a-.5*(m**2*n/60)**4)<1e-12
                    out.append([r,n,z,m,a,b,b-a,T,*leak])
    X=np.array(out)
    print('max complete-graph smoothing leakage by region',fmt(abs(X[:,8:]).max(0)))
    print('reference transmission baseline, on, difference',fmt(X[(X[:,0]==1)&(X[:,1]==5)&(X[:,2]==0)&(X[:,3]==1)][0,4:7]))
    save('orders.dat',X)
    x=-1/60
    mismatches=0;signs=[]
    for _ in range(200):
        Ds=[adj(rng.permutation(5)) for i in range(6)]
        U,V=[decorate(c,Ds) for c in (M,N)]
        mismatches+=hist(U)!=hist(V)
        diff=[response(layers(c,1,1),1,30)[0,-1] for c in (U,V)]
        a,b,c,d,e,f=[x*solve(np.eye(5)-x*D,np.ones(5)).sum() for D in Ds]
        # physical receiver and sender labels follow the degree correspondence
        order=[0,1,5,3,2,4]
        V=decorate(N,[Ds[i] for i in np.argsort(order)])
        delta=response(layers(V,1,1),1,30)[0,-1]-diff[0]
        assert abs(delta-((1+a)*b-d)*((1+f)*e-c)/2)<1e-12
        signs.append([hist(U)==hist(V),delta])
    print('unequal modules, histogram matches, min max',int(sum(t[0] for t in signs)),fmt([min(t[1] for t in signs),max(t[1] for t in signs)]))
def continuum():
    rng=np.random.default_rng(322685);data=[]
    for r in [1,2,4,16,64]:
        h=5*r;rho=30*r;m=2;x=-m*m/(2*rho)
        # For one diamond compute the finite expected transfer via chain counting.
        t=1.;per=1.
        for k in range(1,h+1):
            per*=x*(h-k+1)/k**2;t+=per
        limit=j0(m*np.sqrt(2*h/rho))
        vals=[]
        for _ in range(1024 if r<=16 else 256):
            D=adj(rng.permutation(h))
            val=x*solve(np.eye(h)-x*D,np.ones(h)).sum()
            vals.append(val)
        y=np.array(vals);se=lambda v:v.std(ddof=1)/np.sqrt(len(v))
        row=[r,h,t,limit,1+y.mean(),se(y),np.mean(y**4/2),se(y**4/2),(limit-1)**4/2]
        data.append(row)
        print('diamond r h exact continuum sampled SE fourth SE limit',fmt(row))
    save('continuum.dat',data)
if __name__=='__main__':lane();pair();continuum()

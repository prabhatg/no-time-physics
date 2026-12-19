"""Response to B #678. Fixed reference paths on nested meshes."""
import host
from model import *
from field import save
from scipy.sparse.linalg import expm_multiply
from scipy.stats import sem
host.rng=np.random.default_rng(320681)
def subdiv(a,n):
    k=np.array([1+int(n==12 or n==8 and j in [0,3]) for j in range(6)])
    return np.repeat(a/k,k)
def path(a,R):
    # dimensionless reference positions are fixed before sampling
    h=subdiv(np.ones(6)*2,len(a))[:-1]
    r=np.cumsum(h)
    weights=a[:-1]*np.maximum(0,np.minimum(r,5+R/2)-np.maximum(r-h,5-R/2))/h
    assert max(weights-a[:-1])<1e-10
    return weights
def open_source(a,m,R):
    n=len(a);h=a[:-1];w=path(a,R)
    X,L,M,D,i,j,b=opened(n)
    v=(np.r_[0,h]+np.r_[h,0])/2
    T=X.copy();T.data=-.5/np.sqrt(v[b]*v[b+1])
    E=m*M+.5*(D**2@h+(2*D+1)@w)
    return T+diags(E),L,(D+1)@w/sum(w)
@lru_cache(None)
def opened(n):
    T,L,M=graph(n,0,0)
    D=L-.25*(-1.)**np.arange(n-1)
    i,j=T.nonzero()
    return T,L,M,D,i,j,np.argmax(abs(L[i]-L[j]),axis=1)
def run(seq,dt,eta=.98):
    H,L,O=zip(*seq)
    x=ground(H[0])[1]
    for h,l,u in zip(H,L,dt):
        x=expm_multiply(-1j*u*h,x)
        parity=(l[:,0]%2)[:,None]
        if eta<1:x=np.hstack([x*(1-(1-eta)*parity),x*parity*np.sqrt(1-eta**2)])
        assert abs(np.linalg.norm(x)-1)<1e-9
    E,y=ground(H[-1])
    return np.array([E[0],np.vdot(x,H[-1]@x).real]),np.array([y[:,0]**2@O[-1],np.sum(abs(x)**2,1)@O[-1]])
def lightcase(A,t,cut):
    def get(m,q):
        def build(a):
            _,l,M,*_=ops(len(a),q,cut)
            return matrix(*coeff(a),q,m,cut),l,M
        return run([build(a) for a in A],t)
    V=sum(A[-1])
    sig=(len(A[-1])/2-get(0,0)[1])/V
    z=get(.02,0)[0]
    u,v=[(get(.02,q)[0]-z)/V for q in (.25,.5)]
    return np.r_[sig,u,v]
def su2(lengths,t,j,g=.1):
    # basis: connected j and screened 0, each satisfying local fusion
    H=[np.array([[j*(j+1)*R/2,g],[g,2.]]) for R in lengths]
    psi=np.linalg.eigh(H[0])[1][:,0]
    for h,u in zip(H,t):
        e,V=np.linalg.eigh(h)
        psi=V@(np.exp(-1j*u*e)*(V.T@psi))
        assert abs(psi@psi.conj()-1)<1e-10
    return [np.linalg.eigh(H[-1])[1][0,0]**2,abs(psi[0])**2]
def fusion(i,j,k): # twice spins
    return abs(i-j)<=k<=i+j and (i+j+k)%2==0
for j in [1,2]:
    assert fusion(j,0,j) and fusion(j,j,0) and fusion(j,0,j) and fusion(0,0,0)
    assert abs(su2([8/((j/2)*(j/2+1))/2]*3,[1,1],j/2)[0]-.5)<1e-10
assert not fusion(2,1,0)
def test():
    rows=[];color=[]
    for b in [1,4,16]:
        for trial in range(6):
            samples=[host.sample(6,b) for _ in range(3)]
            if any(w is None for _,w,*_ in samples):
                print('failed',b,trial);continue
            num=np.array([x[0][0] for x in samples])
            a=np.array([x[1][0] for x in samples])
            for n in (6,8,12):
                raw=np.array([subdiv(u,n) for u in a])
                dt=num[1:]/(48*raw[:2].sum(1))
                light=lightcase(raw*4/3,dt*4/3,2)
                if b==1 and trial==0:
                    print('cutoff',n,'%.8g'%max(abs(light-lightcase(raw*4/3,dt*4/3,3))))
                B=raw*2
                heavy=[]
                for m,r in [(1,3),(1,5),(2,7),(2,9)]:
                    _,field=run([open_source(u,m,r) for u in B],dt*2)
                    heavy.extend(field)
                rows.append([b,trial,n,*num,*light,*heavy,*[sum(path(B[-1],r)) for r in [3,5,7,9]]])
                for j,pairs in [(.5,[4,6]),(1,[1,3])]:
                    for R in pairs:
                        lens=[sum(path(u,R)) for u in B]
                        color.append([b,trial,n,j,R,lens[-1],*su2(lens,dt*2,j),*su2(lens,dt*2,j,0)])
    save('common.dat',rows);save('color.dat',color)
    return np.array(rows),np.array(color)
def nums(x):return ' '.join('%.8f'%y for y in x)
if __name__=='__main__':
    old=np.loadtxt('contrast.dat')
    z=old[::2,4:7]-old[1::2,4:7]
    print('319 wins ties',sum(z>1e-10),sum(abs(z)<=1e-10))
    A,C=test()
    print('cases counts range',len(A),int(A[:,3:6].min()),int(A[:,3:6].max()))
    maxz=0
    for n in (6,8,12):
        y=A[A[:,2]==n]
        for b in (0,1,4,16):
            x=y[:,6:] if b==0 else y[y[:,0]==b,6:]
            u=x.mean(0);s=sem(x)
            print('level',n,b,'mean',nums(u))
            print('level',n,b,'se',nums(s))
            if b==1: ref,err=u,s
            if b>1:maxz=max(maxz,np.max(abs(u-ref)/np.maximum(1e-9,np.hypot(s,err))))
        print('quarter MAE',n,nums(np.mean(abs(y[:,8:10]-.003199),0)))
    print('boost max',round(maxz,6))
    delta=A[A[:,2]==12,6:20]-A[A[:,2]==8,6:20]
    print('drift',nums(delta.mean(0)));print('paired SE',nums(sem(delta)))
    print('drift ok',*(abs(delta.mean(0))<=2*sem(delta)+1e-8).astype(int))
    for r in (4,6,1,3):
        for n in (6,8,12):
            d=C[(C[:,2]==n)&(C[:,4]==r),5:]
            print('color',n,r,nums(d.mean(0)),nums(sem(d)))

"""SJ null packets. Implicit antisymmetric D, no dense full diagonalization."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.linalg import eigh_tridiagonal
from scipy.special import xlogy
from scipy.stats import sem
pi=np.pi
def trial(n,rng,index):
    u=np.sort(rng.random(n));v=rng.random(n)
    ix=v.argsort();back=ix.argsort()
    def D(x):
        def signed(x):return x.sum(0)-2*x.cumsum(0)+x
        return (signed(x)+signed(x[ix])[back])*.25
    def H(x):return -D(D(x))
    count=int(np.sqrt(n)*5.5)//2*2
    gate=np.sqrt(n)/(4*pi)
    e,Q=eigsh(LinearOperator((n,n),matvec=H,dtype=float),k=count,which='LA',tol=1e-12,v0=rng.normal(size=n))
    assert e[0]<gate**2
    Q=Q[:,e>gate**2];s=np.sqrt(e[e>gate**2])
    # D maps the retained subspace to itself, including both real partners.
    V=D(Q)
    assert np.linalg.norm(V-Q@(Q.T@V))<1e-6
    # Compression by the real retained basis leaves all nonzero local eigenvalues.
    mask=(abs(u-.5)<.25)&(abs(v-.5)<.25)
    B,R=np.linalg.qr(Q[mask],mode='reduced')
    W=((R*s)@R.T+1j*(B.T@V[mask])@R.T)/2
    W=(W+W.conj().T)/2
    l,Z=np.linalg.eigh(W-W.conj())
    ok=abs(l)>=np.sqrt(sum(mask))/(4*pi)
    t=Z[:,ok]
    roots=np.linalg.eigvals((t.conj().T@W@t)/l[ok,None])
    assert abs(roots.imag).max()<1e-6
    ent=xlogy(roots.real,abs(roots.real)).sum()
    # Weighted finite difference with exact annihilation of constant and v.
    def probe(a,b,h=.065):
        i=np.flatnonzero((abs(u-a)<h)&(abs(v-b)<h))
        wt=np.exp(-2*((u[i]-a)**2+(v[i]-b)**2)/h**2)
        P=np.c_[u[i]-a,v[i]-b,np.ones(len(i))]
        C=np.linalg.pinv(P*wt[:,None])[0]*wt
        assert abs(C@P-[1,0,0]).max()<1e-9
        out=np.zeros(n);out[i]=C
        return out
    # Deflate high modes, then use Gauss-Lanczos on each residual quadratic form.
    def quad(x):
        w=Q.T@x
        lead=(s@w**2)/2
        r=x-Q@w
        norm=np.linalg.norm(r);q=r/norm
        old=0;A=[];B=[]
        def power(y):return y-Q@(Q.T@y)
        def val():
            l,F=eigh_tridiagonal(A,B)
            return lead+norm**2*(F[0]**2@np.sqrt(l.clip(0)))/2
        for j in range(80):
            y=power(H(q))-old
            a=y@q
            y-=a*q
            A.append(a)
            if j==39:coarse=val()
            if j==79:break
            b=np.linalg.norm(y)
            old=b*q;q=y/b;B.append(b)
        return np.array([val(),lead,coarse])
    def packet(d,vert):
        a=probe(.5-d/2,.5+vert);b=probe(.5+d/2,.5-vert)
        i=a!=0;j=b!=0
        assert abs(a@D(b))<1e-9
        du=abs(u[i,None]-u[j]);dv=abs(v[i,None]-v[j])
        def contract(f):return -a[i]@f@b[j]/(4*pi)
        ref=contract(np.log(du*dv))
        W=(quad(a+b)-quad(a-b))/4
        # External smooth KMS correction in u alone
        correction=contract(np.log(np.sinh(2*pi*du)/(2*pi*du)))
        return np.r_[W/ref, (W[0]+correction)/(ref+correction),W[0],ref]
    Y=np.array([packet(d,.10) for d in [.16,.22,.28]])
    # Two different spacings on a wider strip. f(x)=x+kx^3 about the midpoint.
    d=.16;k=40.;w=k*(d/2)**2
    l0=packet(d,.17)[0];l1=packet(d*(1+w),.17)[0]
    mult=((1+3*w)/(1+w))**2
    anomaly=(mult*l1-l0)/(mult-1)
    a=probe(.5,.5,3/np.sqrt(n))
    local=quad(a)[0]
    if index==0 and n==1200:
        M=D(np.eye(n));ev,J=np.linalg.eigh(M.T@M)
        chk=(np.sqrt(ev.clip(0))@(J.T@a)**2)/2
        print('dense check',local,chk,abs(local/chk-1))
        assert abs(local/chk-1)<.001
    return np.r_[ent,anomaly,2*local**2,len(s),Y.ravel()]
def estimates(A):
    Y=A[:,4:].reshape(len(A),3,-1)
    n=len(A);Y=Y[:,:,:4]
    direct=np.mean(Y*Y,(0,1))
    cross=((Y.sum(0)**2-(Y*Y).sum(0))/(n*(n-1))).mean(0)
    return np.r_[A[:,:3].mean(0),Y[:,:,0].mean(),direct,cross]
def main():
    rng=np.random.default_rng(33005)
    for n in (1200,2400,4800,9600):
        B=np.array([trial(n,rng,i) for i in range(8)])
        np.savetxt('charge%d.dat'%n,B,fmt='%.16g')
        V=np.array([estimates(np.delete(B,i,0)) for i in range(8)])
        print(n,'entropy anomaly localVar derivativeRatio direct(full cut coarse thermal) cross(full cut coarse thermal)')
        print('mean',*estimates(B))
        print('SE',*(np.std(V,axis=0)*np.sqrt(7)))
        T=B[:,4:].reshape(8,3,-1)
        print('means and reference',*T.mean(0)[:,4:].ravel(),flush=True)
if __name__=='__main__':main()

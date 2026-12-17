"""First index is source, second is destination. Only 'straight' and explicit evaluators see positions."""
from shared import *
from scipy.linalg import solve_triangular
from scipy.special import j0,j1
from common import intervals

def series(d,m,f,h=18):
    # Taylor expansion in invariant squares s=t^2-r^2 and w=t^2-x^2
    a=np.zeros((h+1,h+1))
    b=f*f/4
    if d==2:
        a[0,0]=.5
        for j in range(h):
            a[j+1,0]=-(m*m*a[j,0]+(b*a[j-1,0] if j else 0))/(4*(j+1)**2)
    else:
        a[0,0]=-m*m/4
        a[0,1]=-b/12
        for degree in range(1,h+1):
            for i in range(1,degree+1):
                j=i-1;k=degree-i
                a[i,k]=-(4*(k+1)**2*a[j,k+1]+m*m*a[j,k]+(b*a[j,k-1] if k else 0))/(4*i*(i+1+2*k))
        a/=2*np.pi
    return a

def exact(d,s,w,m=1.,f=strength,h=18):
    a=series(d,m,f,h)
    return np.polynomial.polynomial.polyval2d(s,w,a[:,:1] if d==2 else a)
def solve(A,V,rho):
    # K=A-K @ (V*A)/rho, equivalently K=A-A @ (V*A)/rho + ...
    H=V*A/rho
    H.flat[::len(H)+1]+=1
    return solve_triangular(H.T,A.T,lower=True,unit_diagonal=True,check_finite=False).T
def extend(L,U):
    # sum all saturated paths and normalize by the unphased multiplicity
    I=np.eye(len(L))
    count=solve_triangular(I-L,I,unit_diagonal=True,check_finite=False)-I
    S=solve_triangular(I-L*U,I,unit_diagonal=True,check_finite=False)-I
    return S/np.maximum(count,1)
def unit(a):
    return np.divide(a,abs(a),out=np.zeros_like(a),where=abs(a)>1e-14)
def straight(P):
    t,x=P[:,:2].T
    return np.exp(1j*phase(P)),(t[:,None]-t)**2-(x[:,None]-x)**2
def pairs(P,R):
    i,j=np.where(R)
    dx=P[j]-P[i]
    t=dx[:,0]
    rad=np.linalg.norm(dx[:,1:],axis=1)
    return i,j,t*t-rad*rad,np.arctanh(rad/t)
def data(d,n,r):
    P,R=get(d,n,r)
    h=intervals(R);L=(h==0)&R
    A=.5*R if d==2 else np.sqrt(n/volume(d)/6)/(2*np.pi)*L
    U,w=straight(P)
    X=extend(L,U) if d==2 else L*U
    return P,R,h,L,A,U,w,X
def ab(P,L):
    # Pick an actual two-link fork. A puncture at intermediate time between the two paths.
    i,j=np.where((L.astype(np.int32)@L)>=2)
    assert len(i)
    i,j=i[0],j[0]
    a,b=np.flatnonzero(L[i]&L[:,j])[:2]
    t=(P[i,0]+P[j,0])/2
    def pos(a):
        u,v=(i,a) if t<P[a,0] else (a,j)
        return P[u,1]+(P[v,1]-P[u,1])*(t-P[u,0])/(P[v,0]-P[u,0])
    cut=(pos(a)+pos(b))/2
    z=P[:,0]-t+1j*(P[:,1]-cut)
    # principal argument increment on each straight edge, branch-independent
    delta=np.angle(z[None,:]/z[:,None])
    ang=delta[i,a]+delta[a,j]-delta[i,b]-delta[b,j]
    wind=round(ang/(2*np.pi))
    assert abs(wind)==1
    flux=.73
    U=np.exp(1j*flux*delta/(2*np.pi))
    loop=U[i,a]*U[a,j]*np.conj(U[i,b]*U[b,j])
    # independent gradient control and orientation
    return abs(loop-np.exp(1j*flux*wind)),wind,abs(loop-1)
def fronts(P,R,K,A):
    i,j=np.where(R)
    dif=P[j]-P[i]; t,x=dif[:,:2].T; y=(dif[:,2:]**2).sum(1)
    out=[]
    for c,b in [(1,0),(1.25,.75)]:
        T=c*t-b*x
        s=(T>.25)&(T<.75)
        v=np.sqrt((c*x-b*t)**2+y)/T
        for arr in K,A:
            m=s&(abs(arr[i,j])>1e-12)
            out.append(v[m].max(initial=0))
    return out

def one(d,n,r):
    P,R,h,L,A,U,w,X=data(d,n,r)
    rho=n/volume(d)
    i,j,s,eta=pairs(P,R)
    # exact retarded field after factoring out the straight phase, interior only
    y=exact(d,s,w[i,j])
    c=exact(d,s,w[i,j],h=14)
    free=.5*j0(np.sqrt(s)) if d==2 else -j1(np.sqrt(s))/(4*np.pi*np.sqrt(s))
    chk=max(abs(c-y).max(),abs(exact(d,s,w[i,j],f=0)-free).max())
    assert chk<1e-9
    B=A*X
    K=solve(B,1,rho)
    P0=solve(A,1,rho)
    G=np.exp(1j*np.random.default_rng([53,d,n,r]).uniform(-np.pi,np.pi,n))
    rot=G.conj()[:,None]*G
    def lift(u):return extend(L,u) if d==2 else L*u
    law=solve(A*lift(U*rot),1,rho)
    pure=solve(A*lift(rot),1,rho)
    err=max(abs(law-K*rot).max(),abs(pure-P0*rot).max())
    off=abs(K[~R]).max()
    assert max(err,off)<1e-9
    tol,wind,shift=ab(P,L)
    assert tol<1e-9 and shift>.6
    ref=solve(A*U,1+strength**2*w/4,rho)
    miss=solve(A*U,1,rho)
    Bunit=unit(X)*A
    count=solve(Bunit,1+strength**2*h/(2*rho),rho) if d==2 else None
    # Continuum direct delta has no point value. Compare regular remainder separately.
    def read(T):
        return T[i,j]*U[i,j].conj()-(A[i,j] if d==4 else 0)
    vals=dict(raw=read(K)-y,straight=read(miss)-y,corrected=read(ref)-y,
              free=P0[i,j]-(A[i,j] if d==4 else 0)-free)
    if d==2:
        vals['unit']=read(solve(Bunit,1,rho))-y
        vals['count']=read(count)-y
    # exact conditional link probability with both endpoints among n iid points
    chance=(1-(s/4)**(d/2))**(n-2)
    info=[d,n,r,int(R.sum()),int(L.sum()),err,off,tol,wind,chk,*fronts(P,R,K,A)]
    out=[]
    for band,mask in enumerate([eta<.5,eta>1]):
        assert mask.any()
        for name,res in vals.items():
            z=res[mask]
            out.append([d,n,r,band,name,int(mask.sum()),np.mean(y[mask]),z.real.mean(),z.imag.mean(),np.mean(abs(z)**2),
                        np.mean((L[i,j]-chance)[mask]),np.mean((L[i,j]-chance)[mask]**2)])
    return info,out

if __name__=='__main__':
    import csv
    with open('order.csv','w') as fi, open('pair.csv','w') as fo:
        def writer(f):return csv.writer(f,lineterminator='\n')
        a,b=writer(fi),writer(fo)
        a.writerow('d n r comparable covers gauge outside AB winding series vC0 vA0 vC1 vA1'.split())
        b.writerow('d n r band method count target bias imag mse linkBias linkMSE'.split())
        for d in D:
            for n in Ns:
                for r in reps:
                    inf,rows=one(d,n,r)
                    def rnd(row):return [format(x,'.9g') if isinstance(x,(float,np.floating)) else x for x in row]
                    a.writerow(rnd(inf))
                    for row in rows:b.writerow(rnd(row))
                print('d N',d,n,'complete',flush=True)

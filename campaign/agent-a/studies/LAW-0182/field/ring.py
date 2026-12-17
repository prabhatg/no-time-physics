"""Compact rotor transfer in a fixed winding sector. All units are lattice units."""
import numpy as np
from scipy.fft import rfftn,irfftn,next_fast_len
from scipy.sparse.linalg import eigsh,LinearOperator
from scipy.linalg import eigh
from math import pi,log,sin,asinh,exp

def ring(N,m,F,h):
    a=8*asinh(m/2)
    r=exp(-a)
    c=(1-r)/(1+r)
    C=(1+r*r)/(1-r*r)
    M=N*(F+h)
    P=next_fast_len(M+64)
    z=np.indices((M+1,)*(N-1)).reshape(N-1,-1)
    b=M-z.sum(axis=0)
    E=np.vstack([z,b])[:,b>=0]-h
    assert np.all(E.sum(axis=0)==N*F)
    D=r**np.maximum(0,-E).sum(axis=0)
    ix=tuple(E[:-1]+h)
    swap=E.copy()
    swap[[0,1]]=swap[[1,0]]
    inds=np.zeros((P,)*(N-1),int)
    inds[ix]=np.arange(len(D))
    ref=inds[tuple(swap[:-1]+h)]
    cy=inds[tuple(np.roll(E,1,axis=0)[:-1]+h)]
    assert np.array_equal(E[:,ref],swap)
    freq=[2*pi*z/P for z in np.ogrid[tuple(slice(P if j<N-2 else P//2+1) for j in range(N-1))]]+[0]
    w=[freq[j]-freq[j-1] for j in range(N)]
    K=np.prod(np.broadcast_arrays(*[(1-r)**2/(1-2*r*np.cos(t)+r*r) for t in w]),axis=0)
    B=K*1j*np.sin(freq[0]-freq[1])
    box=np.zeros_like(inds,float)
    def apply(v,op=K):
        box[ix]=D*v
        return D*irfftn(rfftn(box)*op,s=box.shape)[ix]
    def solve(s):
        def act(v):
            u=apply((v+s*v[ref])/2)
            return (u+s*u[ref])/2
        op=LinearOperator((len(D),)*2,matvec=act,dtype=float)
        trial=D if s==1 else D*(E[0]-E[1])
        lam,V=eigsh(op,k=1,which='LA',v0=trial,tol=1e-13)
        v=V[:,0]
        if trial@v<0:v=-v
        err=np.linalg.norm(apply(v)-lam[0]*v)
        assert err<1e-11
        assert abs(v@v[cy]-(1 if s==1 else np.cos(2*pi/N)))<1e-10
        assert v[(E[0]>E[1])].min()>-1e-11
        return lam[0],v
    g,v=solve(1)
    u,wave=solve(-1)
    electric=v*(E[0]-E[1])
    fraction=(electric@wave)**2/(electric@electric)
    magnetic=abs(wave@apply(v,B))/np.sqrt(g*u)
    # Interval on either exact extremal value, apart from eigensolver error
    t=P-M
    alias=2*N*c*c*r**t*((t+C)/(1-r)+r/(1-r)**2)
    tail=r**(2*(h+1))
    if N==2:
        d=abs(E[0][:,None]-E[0][None,:])
        exact=c*c*r**d*(d+C)*D[:,None]*D[None,:]
        roots=eigh(exact,eigvals_only=True)
        assert max(abs(roots[-1]-g),abs(roots[-2]-u))<alias+1e-12
    gap=log(g/u)
    err=max(gap-log((g-alias)/(u+alias+tail)),log((g+alias+tail)/(u-alias))-gap)
    prob=(v*v)[E.min(axis=0)<=0].sum()
    return np.array([g,u,gap,gap/(2*pi/N),gap/(2*sin(pi/N)),fraction,magnetic,prob,err])

print('N m F h ground odd gap gap/k gap/q Efrac Bamp Pr(min<=0) truncation_bound')
for N in [2,3]:
    k=2*pi/N
    print('harmonic',N,'gap/k',round(2*asinh(sin(k/2))/k,7))
    for m in [.10652,.1]:
        ratios=[]
        for F in [0,2,5,10,20]:
            rows=[]
            for h in [12,24]:
                row=ring(N,m,F,h)
                print(N,m,F,h,*['%.8f'%x for x in row[:-1]],'%.3g'%row[-1])
                rows.append(row)
            ratios.append(row[2])
            assert abs(rows[1][2]/rows[0][2]-1)<.01
        print('relative gaps',N,m,*['%.6f'%(z/ratios[0]) for z in ratios])

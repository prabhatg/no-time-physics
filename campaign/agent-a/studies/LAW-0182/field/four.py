"""Compact rotor transfer in a fixed winding sector. All units are lattice units."""
import numpy as np
from scipy.fft import rfftn,irfftn,next_fast_len
from scipy.sparse.linalg import eigsh,LinearOperator
from math import pi,log,sin,asinh,exp

def ring(N,m,F,h):
    a=8*asinh(m/2)
    r=exp(-a)
    c=(1-r)/(1+r)
    C=(1+r*r)/(1-r*r)
    M=N*(F+h)
    P=next_fast_len(M+(24 if h==8 else 36))
    z=np.indices((M+1,)*(N-1),dtype=np.int16).reshape(N-1,-1)
    b=M-z.sum(axis=0)
    E=np.vstack([z,b])[:,b>=0]-h
    assert np.all(E.sum(axis=0)==N*F)
    D=r**np.maximum(0,-E).sum(axis=0)
    ix=tuple(E[:-1]+h)
    swap=E.copy()
    swap[[0,2]]=swap[[2,0]]
    inds=np.zeros((P,)*(N-1),np.int32)
    inds[ix]=np.arange(len(D))
    ref=inds[tuple(swap[:-1]+h)]
    cy=inds[tuple(np.roll(E,1,axis=0)[:-1]+h)]
    assert np.array_equal(E[:,ref],swap)
    aux=cy[cy]
    del z, b, swap
    freq=[2*pi*z/P for z in np.ogrid[tuple(slice(P if j<N-2 else P//2+1) for j in range(N-1))]]+[0]
    w=[freq[j]-freq[j-1] for j in range(N)]
    K=np.prod(np.broadcast_arrays(*[(1-r)**2/(1-2*r*np.cos(t)+r*r) for t in w]),axis=0)
    B=K*1j*np.sin(freq[0]-freq[1])
    box=np.zeros_like(inds,float)
    def apply(v,op=K):
        box[ix]=D*v
        return D*irfftn(rfftn(box)*op,s=box.shape)[ix]
    def solve(s):
        def project(v):
            if s==2:
                x=(v+v[aux])/2
                y=(x+x[ref])/2
                return (y-y[cy])/2
            y=(v+s*v[aux])/2
            return (y+s*y[ref])/2
        def act(v):
            u=apply(project(v))
            return project(u)
        op=LinearOperator((len(D),)*2,matvec=act,dtype=float)
        trial=D if s==1 else D*(E[0]-E[2])
        if s==2:trial=D*(E[0]-E[1]+E[2]-E[3])
        lam,V=eigsh(op,k=1,which='LA',v0=trial,tol=1e-10,ncv=10)
        v=V[:,0]
        if trial@v<0:v=-v
        err=np.linalg.norm(apply(v)-lam[0]*v)
        assert err<2e-9
        assert abs(v@v[cy]-{1:1,-1:0,2:-1}[s])<1e-10
        if s!=2:assert v[(E[0]>E[2])].min()>-1e-8
        return lam[0],v
    g,v=solve(1)
    u,wave=solve(-1)
    electric=v*(E[0]-E[2])
    fraction=(electric@wave)**2/(electric@electric)
    magnetic=abs(wave@apply(v,B))/np.sqrt(g*u)
    # Interval on either exact extremal value, apart from eigensolver error
    t=P-M
    alias=2*N*c*c*r**t*((t+C)/(1-r)+r/(1-r)**2)
    tail=r**(2*(h+1))
    gap=log(g/u)
    err=max(gap-log((g-alias)/(u+alias+tail)),log((g+alias+tail)/(u-alias))-gap)
    prob=(v*v)[E.min(axis=0)<=0].sum()
    alt,mode=solve(2)
    diag=v*(E[0]-E[1]+E[2]-E[3])
    weight=(diag@mode)**2/(diag@diag)
    angle=abs(mode@apply(v,B))/np.sqrt(g*alt)
    delta=log(g/alt)
    delta_err=max(delta-log((g-alias)/(alt+alias+tail)),log((g+alias+tail)/(alt-alias))-delta)
    return (np.array([g,u,gap,gap/(2*pi/N),gap/(2*sin(pi/N)),fraction,magnetic,prob,err]),
        np.array([alt,delta,weight,angle,(delta-gap)/(pi/2),delta_err]))

print('N m F h ground odd gap gap/k gap/q Efrac Bamp Pr(min<=0) truncation_bound')
print('additional π mode, eigenvalue gap Efrac Bamp secant truncation_bound')
for F in [0,2,5,10,20]:
    for h in [8,13]:
        row,diagnostic=ring(4,.10652,F,h)
        print(4,.10652,F,h,*['%.7f'%x for x in row[:-1]],'%.2g'%row[-1],flush=True)
        print("π",F,h,*['%.7f'%x for x in diagnostic[:-1]],'%.2g'%diagnostic[-1],flush=True)
        pair=[row[2],diagnostic[1]]
        if h==8:base=pair
        else:assert max(abs(x/y-1) for x,y in zip(pair,base))<.01

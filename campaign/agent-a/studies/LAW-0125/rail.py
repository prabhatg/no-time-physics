"""Independent finite rail, spectral controls and observation-window bounds."""
from bounds import *
import numpy as np
from scipy.linalg import eigh_tridiagonal,expm
times=[0,2,12,24,48,96]
def path(L,name):
    n=2*L
    v=np.zeros(n);h=np.ones(n-1)
    if name=='mirror':
        # Static, exactly reflected pattern.
        h=1-.08*(np.minimum(np.arange(n-1),np.arange(n-2,-1,-1))%3)
        v=.05*(np.minimum(np.arange(n),np.arange(n-1,-1,-1))%4)
    if name=='weak':h[L-1]=.125
    if name=='break':h[L-1]=0
    if name=='emitter':h[20]=.6
    if name in ('gap+','gap-'):v[L:]=.5 if name=='gap+' else -.5
    if name=='end':v[0]=1/3
    if name.startswith('dimer'):h[::2]=.25
    if name=='dimerShift':v[-1]=1e-7
    return v,h

def spectrum(v,h):
    return eigh_tridiagonal(v,-h,lapack_driver='stev')

def uniform(n):
    k=np.arange(1,n+1)
    q=np.pi*k/(n+1)
    return -2*np.cos(q),np.sqrt(2/(n+1))*np.sin(np.outer(k,q))

def interval(E,X,t0,T):
    B=X[len(E)//2:]*X[0]
    diff=E[None,:]-E[:,None]
    return np.sum((B.T@B)*np.cos((t0+T/2)*diff)*np.sinc(T*diff/(2*np.pi)))
def norm(v):return np.vdot(v,v).real
def run():
    grid=[];out=[];windows=[];exceptions=[]
    for d in (0,3,19,67):
        L=22+d;n=2*L
        for name in ('uniform','mirror','weak','break','gap+','gap-','end','emitter','dimer','dimerShift'):
            v,h=path(L,name)
            E,X=spectrum(v,h)
            gap=min(np.diff(E))
            # Center doublets below numerical resolution must not be split by the solver.
            right=(X[L:]**2).sum(axis=0)
            raw=right@(X[0]**2)
            if name in ('uniform','mirror','weak','dimer'):
                target=.5
                if gap>1e-9:
                    check(max(abs(right-.5)),0,1e-7)
                    check(raw,.5,1e-7)
                else:exceptions.append((d,name,gap,raw))
            elif name=='break':target=0
            else:
                assert gap>1e-10,(d,name,gap)
                target=raw
            if name=='uniform':
                e,y=uniform(n);check(max(abs(E-e)))
                check(max(abs((X**2-y**2).ravel())))
                for T,t0 in product((4*(n+1),11*(n+1),44*(n+1)),(0,9,113.4)):
                    mean=interval(E,X,t0,T)
                    bound=np.pi*np.sqrt(n*(n+1)/6)/T
                    assert abs(mean-.5)<=bound+1e-10
                    windows.append(dict(d=d,T=T,start=t0,occupancy=mean,errorCap=bound))
            if name=='gap+':positive=target
            if name=='gap-':check(positive,target,1e-7)
            out.append(dict(d=d,L=L,rail=name,minGap=gap,raw=raw,adopted=target,
                method='mirror' if name in ('uniform','mirror','weak','dimer') else ('cut' if name=='break' else 'resolved'),
                motor=float(tail(4,P))*target))
            H=np.diag(v)-np.diag(h,1)-np.diag(h,-1)
            for t in times:
                psi=X@(np.exp(-1j*E*t)*X[0])
                R=norm(psi[L:])
                if name=='break':check(R)
                err=max(check(norm(psi),1),check(np.vdot(psi,H@psi),v[0]))
                echo=X@(np.exp(-1j*E*t)*(X.T@psi.conj()))
                err=max(err,check(max(abs(echo-np.eye(n)[0]))))
                rate=2*np.vdot(psi[L:],-1j*(H@psi)[L:]).real
                current=2*h[L-1]*(psi[L-1].conjugate()*psi[L]).imag
                err=max(err,check(rate,current))
                if d==3:
                    U=expm(-1j*t*H)
                    err=max(err,check(max(abs(U[:,0]-psi))),check(max(abs(U[:,0]-U[0,:]))))
                causal=float((mp.mpf(t)**L/mp.factorial(L)*np.prod(h[:L]))**2)
                assert R<=causal+1e-10
                grid.append(dict(d=d,rail=name,t=t,right=R,current=current,err=err,causalCap=min(1.,causal)))
    table('rail',out);table('motion',grid);table('windows',windows)
    print('maximum dynamic check error',max(q['err'] for q in grid))
    print('unresolved doublets, adopt mirror theorem',exceptions)
    # Independent small-detuning bound via bulk Schur complement.
    for L in [22,25,41,89]:
        a=.25;delta=1e-7
        inv=1/(1-a)+(1+(a/(1-a))**2)/delta
        assert inv*a**L<1
        bound=(a+a**((L+1)//2)+2*inv*a**L)**2
        M=next(r['raw'] for r in out if r['L']==L and r['rail']=='dimerShift')
        assert M<=bound
        print('shifted dimer',L,'all-parameter upper bound',bound,'numerical dephased',M)
if __name__=='__main__':run()

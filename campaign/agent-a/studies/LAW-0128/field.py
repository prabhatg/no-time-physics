"""Reflection-reduced spectra and a priori bounds. All energies in J."""
from math import sqrt,cos,pi
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh
import csv
def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def check(x,y,eps=1e-9):
    err=np.max(abs(np.asarray(x)-y))
    assert err<eps,(err,eps)
    return err
def dims(L):
    p=L+5;b=p+2;a=b+L;h=2*(a+1)
    return p,b,a,h,2*h
def potential(L):
    p,b,a,h,N=dims(L);i=np.arange(N)
    return np.maximum(0,np.minimum(np.minimum(i-b,N-1-i-b),L))
def cheb(n,R):
    x,y=1,R
    for j in range(n):x,y=y,R*y-x
    return x
def bound(L,k):
    # Fractions give upward enclosures via separate ceiling, no spectral fit.
    p,b,a,h,N=dims(L)
    if not k:return Q(1),0
    alpha=4*Q(k)
    best=min(Q(1),9/(alpha*L)**2);which=0
    for i in range(9,4*int(alpha*L)+1):
        R=Q(i,4)
        v=Q(1)
        for j in range(1,L+1):
            gap=j*alpha-2-R
            if gap>1:v/=gap
        u=(1/cheb(b+1,R)+v)**2
        if u<best:best=u;which=i
    return best,which
def upward(u):
    if u==1:return '1'
    e=0
    while u<1:u*=10;e+=1
    return str(-((-100000*u.numerator)//u.denominator))+'e-'+str(e+5)
def folded(L,k):
    p,b,a,h,N=dims(L)
    x=potential(L)
    out=[]
    for parity in (1,-1):
        d=4.*k*x[:h];d[-1]-=parity
        e,V=eigh_tridiagonal(d,-np.ones(h-1),lapack_driver='stev')
        assert min(np.diff(e))>1e-9
        check((e**2)@(V[0]**2),1)
        out.append((e,V))
    return out
def run():
    rows=[];grid=[]
    for L in (1,2,4,8,16,32,64):
        p,b,a,h,N=dims(L)
        for k in (0,1/64,1/16,1/4):
            fs=folded(L,k)
            avg=0;mean=0
            for e,V in fs:
                Y=V[a+1:]*V[0]
                avg+=np.sum(Y**2)/2
                diff=e[:,None]-e[None,:]
                mean+=np.sum((Y.T@Y)*np.sinc(4*N*diff/np.pi))/2
            u,R=bound(L,k)
            assert max(avg,mean)<float(u)+1e-9
            if k==0:check(avg,h/(N+1))
            for tau in [0,24,48,96,192]:
                vec=[V@(V[0]*np.exp(-1j*tau*e)) for e,V in fs]
                y=np.r_[(vec[0]+vec[1])/2,(vec[0]-vec[1])[::-1]/2]
                P=abs(y)**2
                check(P.sum(),1)
                val=P[a+1:a+h+1].sum()
                assert val<=float(u)+1e-9
                energy=4*k*(potential(L)@P)
                check(energy,2*np.vdot(y[:-1],y[1:]).real)
                grid.append(dict(L=L,k=k,tau=tau,valid=val,field=energy,
                   outbound=P[:a+1].sum(),after=P[a+h+1:].sum()))
            gap=min(min(np.diff(e)) for e,V in fs)
            opp=np.min(abs(fs[0][0][:,None]-fs[1][0][None,:]))
            rows.append(dict(L=L,k=k,N=N,foldGap=gap,crossGap=opp,rawF=avg,rawWindow=mean,
                 ceiling=upward(u),R=R/4,flag='tiny' if min(avg,mean)<1e-7 else 'resolved'))
    save('spectra',rows);save('motion',grid)
    print('spectra',len(rows),'diagnostics',len(grid),'min folded gap',min(r['foldGap'] for r in rows))
if __name__=='__main__':run()

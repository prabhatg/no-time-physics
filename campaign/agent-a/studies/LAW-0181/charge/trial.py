import numpy as np
from scipy.linalg import cholesky,svd
from math import pi,acosh,exp,log
m=.1
r=exp(-4*acosh(1+m*m/2))
def spiral(M):
    a=np.arange(-4*M,4*M+1)
    x=a%4
    E=-(a//4)[:,None]-(np.arange(4)[None,:]<x[:,None])
    assert abs(E).max()==M
    assert (abs(E).sum(axis=1)==abs(a)).all()
    assert (E-np.roll(E,1,axis=1)==np.eye(4)[x]-np.eye(4)[0]).all()
    assert (E[1:]-E[:-1]==-np.eye(4)[x[:-1]]).all()
    return a,x
def calc(M,mag=True,hopping=.25,sharp=False,phase=0):
    j,x=spiral(M)
    D=r**(abs(j)/2)
    diff=j[:,None]-j[None,:]
    def F(k):
        return np.where(k%4==0,r**(abs(k)/4),0.) if mag else (k==0).astype(float)
    F0=F(diff)
    I=np.where(x==0)[0]
    T0=(D[:,None]*F0*D)[np.ix_(I,I)]
    w,B=np.linalg.eigh(T0)
    psi=np.zeros(len(j),complex)
    if sharp:psi[j==0]=1
    else:psi[I]=B[:,-1]
    # log of the positive transfer. Singular values avoid squaring the condition number.
    def decompose(K,L):
        b=cholesky(K,lower=True)
        V,s,_=svd(L[:,None]*b,lapack_driver='gesvd')
        assert s.min()>0
        return V,-2*np.log(s)
    L,h=decompose(F0[np.ix_(I,I)],D[I])
    prep=(abs(L.T@psi[I])**2)@h
    K=F0+hopping*(np.exp(1j*phase/4)*F(diff-1)+np.exp(-1j*phase/4)*F(diff+1))
    T=D[:,None]*K*D
    V,H=decompose(K,D)
    assert np.max(abs(T-(V*np.exp(-H))@V.conj().T))<1e-11
    b=V.conj().T@psi
    work=(abs(b)**2)@H-prep
    result=[]
    for t in [0,.25,1,2,4]:
        a=V@(np.exp(-1j*H*t)*b)
        assert abs(np.vdot(a,a)-1)<1e-10
        p=np.bincount(x,weights=abs(a)**2)
        W=np.vdot(a[4:],a[:-4]).real
        vals=[*p,W,work]
        if t==0 or hopping==0:assert abs(p[0]-1)<1e-10
        result.append(vals)
        print(M,int(mag),hopping,int(sharp),phase/pi,t,*('%.10f'%(0 if abs(v)<1e-12 else v) for v in vals))
    return np.array(result)
print('r',r,'Gauss lowers flux by one on forward hop')
print('M spatial g sharp twist/pi t P0 P1 P2 P3 ReW launch_work')
for mag,g in [(True,.25),(True,0),(False,.25)]:
    for sharp in (False,True):
        for M in (2,4,8,12,16,20):
            runs=np.stack([calc(M,mag,g,sharp,phase) for phase in (0,pi/2,pi)])
            if M>2:
                err=np.max(abs(runs-previous),axis=(0,1))
                print('drift to',M,*('%.3g'%v if v>1e-11 else '<1e-11' for v in err))
            previous=runs
            delta=runs[0,:,2]-runs[-1,:,2]
            if M==20:
                print('delta',mag,g,sharp,*('%.10f'%(0 if abs(v)<1e-12 else v) for v in delta))
                assert max(err)<1e-7
                if g>0:assert runs[0,:,2].max()>.001
                if g>0 and mag and not sharp:assert delta.max()>.001
                if not mag or not g:assert abs(delta).max()<1e-10

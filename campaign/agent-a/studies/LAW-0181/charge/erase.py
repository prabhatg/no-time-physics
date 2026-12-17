import numpy as np
from scipy.linalg import cholesky,svd
from math import pi,exp,acosh
r=exp(-4*acosh(1+.1**2/2))
def evals(s,spin,g,phi,mag=True):
    j=np.arange(-4*s,4*s+1)
    k=j[:,None]-j[None,:]
    def f(d):return np.where(d%4==0,r**(abs(d)/4),0.) if mag else (d==0).astype(float)
    K=f(k)+g*(np.exp(1j*phi/4)*f(k-1)+np.exp(-1j*phi/4)*f(k+1))
    E=-(j[:-1]//4)
    w=np.sqrt(1-(E*(E-1))/(s*(s+1))) if spin else np.ones(len(E))
    assert np.min(w)>0 and max(w)==1 and min(w[4*s-2:4*s+2])==1
    # Monotone path correlation via cumulative log products
    z=np.r_[0,np.cumsum(np.log(w))]
    corr=np.exp(-abs(z[:,None]-z[None,:]))
    assert np.max(abs(np.diag(corr,1)-w))<1e-12
    K*=corr
    if not g:
        ix=j%4==2
        K=K[ix,:][:,ix]; j=j[ix]
    C=cholesky(K,lower=True)
    V,D,_=svd((r**(abs(j)/2))[:,None]*C,lapack_driver='gesvd')
    assert min(D)>0
    def run(t,start):
        psi=V@(np.exp(2j*np.log(D)*t)*V[j==start][0].conj())
        assert abs(np.vdot(psi,psi)-1)<1e-10
        return psi
    def energy(v):
        return -2*np.dot(abs(V.conj().T@v)**2,np.log(D))
    return j,run,energy
def erase(s,spin,mag=True):
    j,run,energy=evals(s,spin,0,0,mag)
    for t in [0,.25,1,2,4]:
        p,q=run(t,2),run(t,-2)
        assert abs(np.vdot(p,q))<1e-10
        a=p[j==2][0]; b=q[j==2][0]
        accept=(abs(a)**2+abs(b)**2)/2
        vis=abs(a*b)/accept
        vals=[]
        for sign in (1,-1):
            out=(p+sign*q)/2
            assert abs(np.vdot(out,out)-.5)<1e-10
            vals.append(abs(a+sign*b)**2/4)
        phase=np.exp(1j*(np.angle(p)-np.angle(q)))
        adjusted=q*phase
        restored=np.sum(abs(p*q))
        assert abs(np.vdot(p,adjusted)-restored)<1e-10
        assert abs(np.vdot((p+adjusted)/2,(p+adjusted)/2)-(1+restored)/2)<1e-10
        print('restore',s,spin,mag,t,'%.9f %.9f'%(restored,(energy(adjusted)-energy(q))/2))
        if not mag:assert vis<1e-9
        if t==1 and mag:assert vis>.2
        print('erase',s,spin,mag,t,*('%.9f'%v for v in [accept,1-accept,vis,*vals]))
    # exact controlled four-edge lowering, central pair only
    p=(j==2).astype(float);q=(j==-2).astype(float)
    assert abs(energy(p)-energy(q))<1e-9
    amp=np.sqrt(1-np.array([0,0,1,1])*np.array([-1,-1,0,0])/(s*(s+1))).prod()
    assert amp==1
    rewind=q.copy()
    rewind[j==2]=q[j==-2]*amp;rewind[j==-2]=q[j==2]*amp
    assert np.array_equal(rewind,p)
    assert np.linalg.norm((p+rewind)/2)**2==1 and np.linalg.norm((p-rewind)/2)**2==0
def released(s,spin):
    prob=[]
    for phi in (0,pi):
        j,run,energy=evals(s,spin,.25,phi)
        prob.append((abs(run(4,0)[j%4==2])**2).sum())
    print('mobile',s,spin,'%.10f %.10f'%tuple(prob))
    return np.array(prob)
print('erase spinSize spinWeights spatial t accepted rejected conditionalVisibility jointPositive0 jointPositivePi')
print('mobile spinSize spinWeights P2(0) P2(pi)')
for s in [1,2,4,8,16,32]:
    for spin in (False,True):erase(s,spin)
    if s==16:erase(s,False,False)
    err=max(abs(released(s,False)-released(s,True)))
    if s==1:assert err<1e-10
    if s==2:assert err>.001
    if s>=16:assert err<last
    last=err

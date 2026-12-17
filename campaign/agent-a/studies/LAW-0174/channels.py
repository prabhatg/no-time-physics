"""Weyl displacements with real coefficient pairs [x,p], [x,p]=i."""
from itertools import product
import numpy as np
from flint import arb as A,ctx
ctx.prec=180
p=A.pi()
def vals(*args):print(*(x.str(13) for x in args))
r=(p/(2*(1+A(2).sqrt()).log())).log()/2
vac=(-p/2).exp()
slack=(1-2*vac-vac*vac)/4-(1+A(2).sqrt())/20
print("v0, v0^2, rcrit, ncrit, critical slope, minimum PPT slack")
vals(vac,vac**2,r,r.sinh()**2,1+2*r.sinh()**2,slack)
assert slack>0
print("G illustration rad/s, t_pi/2 seconds, t_pi seconds")
rate=2*A('6.67430e-11')*A('1e-28')*(1-1/A(2).sqrt())/A('2e-4')/A('1.054571817e-34')
vals(rate,p/(2*rate),p/rate)
qs=np.array(list(product([0,1],repeat=2)),float)
def run(tag,theta,events,S):
    m=len(S)
    J=np.kron(np.eye(m//2),np.array([[0,1],[-1,0]]))
    C=np.array([v for a,v in events])*np.sqrt(theta)
    X=qs[:,[a for a,v in events]]
    Z=X@C
    assert np.linalg.eigvalsh(S+1j*J/2).min()>-1e-12
    # chronological BCH for U_j=e^(i v_j.R), later on the left
    g=-np.tril(C@J@C.T,-1)
    H=X@g@X.T
    L=np.diag(H)/2
    F=np.zeros((4,4),complex)
    for i,j in product(range(4),repeat=2):
        d=Z[i]-Z[j]
        phi=L[i]-L[j]+Z[j]@J@Z[i]/2
        F[i,j]=np.exp(1j*phi-d@S@d/2)
        assert abs(phi-(X[i]-X[j])@g@(X[i]+X[j])/2)<1e-12
    assert np.max(abs(np.diag(F)-1))<1e-12
    assert np.linalg.eigvalsh(F).min()>-1e-10
    pt=np.linalg.eigvalsh(F.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)/4)
    print(tag,'%.6f'%theta,*('%.10f'%v if abs(v)>1.e-12 else '0' for v in
          [H[2,1],H[1,2],abs(F[0,2]),abs(F[0,1]),pt[0],sum(-pt[pt<0]),max(np.sum(Z**2,axis=1))/2]))
    return pt
print("tag theta gain_AB gain_BA V_A V_B minPT negativity maxResidualQuanta")
for t in (0,np.pi/2,np.pi):
    for a in (0,np.arcsinh(np.sqrt(.005)),1.):
        # Two independent transports, with EPR initial state when a != 0
        S=(np.cosh(2*a)*np.eye(4)-np.sinh(2*a)*np.eye(4)[::-1])/2
        pt=run('two_r%.5f'%a,t,[(0,[1,0,0,0]),(1,[0,0,1,0]),(1,[0,1,0,0]),(0,[0,0,0,1])],S)
        if t==np.pi:
            v=np.exp(-t*np.exp(-2*a)/2)
            assert abs(pt[0]-(1-2*v-v*v)/4)<1e-10
    for e in [0,-.01,.01]:
        pt=run('loop_err%+.2f'%e,t,[(0,[1,0]),(1,[0,1]),(0,[-1-e,0]),(1,[0,-1-e])],np.eye(2)/2)
        if e==0:assert abs(pt.min()+np.sin(t/2)/2)<1.e-12

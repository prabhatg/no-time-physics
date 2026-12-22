"""Exploratory inverse solution. It uses the oscillations as inputs, gives no evidence."""
from gate import interp,root_scales,ckm
import numpy as np
# physical small branch. Illustrative theta23 maximal, CP-conserving, m1=2 meV.
p=(1-np.sqrt(1-.0851))/2
U=ckm(np.r_[np.zeros(6),np.arcsin(np.sqrt(.3036)),np.pi/4,np.arcsin(np.sqrt(p)),0.]).real
m=np.sqrt(.002**2+np.array([0,.00007388,.00007388+.002466]))
L=(U*m)@U.T
print('masses eV',*(f'{x:.8g}' for x in m))
print('beta beta_beta sum eV',*(f'{x:.8g}' for x in [np.linalg.norm(L[0]),L[0,0],sum(m)]))
for name,M in [('common',root_scales(False,1)[0]),('ref',root_scales(True,None,True)[0])]:
    e,u,t=interp(M)[0][-3:]
    d=174.1*np.array([u,e,e*u/t])
    D=np.diag(d)
    B=-1e9*D@np.linalg.inv(L)@D
    masses=np.linalg.svd(B,compute_uv=False)[::-1]
    delta=np.max(abs(-1e9*D@np.linalg.inv(B)@D-L))
    assert delta<1e-12
    print(name,'M GeV',*(f'{x:.7g}' for x in masses),'Mmax/MI %.5g'%(masses[-1]/M))
    print('sqrt(M1 M2) GeV %.6g, mixing norm %.6g'%(np.sqrt(np.prod(masses[:2])),np.linalg.norm(D@np.linalg.inv(B),2)))
    # perturbativity, potential thresholds and abundance deliberately not assumed
    O=np.array([[1.,-1.,0.],[1.,1.,0.],[0.,0.,np.sqrt(2)]])/np.sqrt(2)
    for V in [np.eye(3),O]:
        W=V@D@V.T
        z=W@W.T*(1e9/M)
        w,A=np.linalg.eigh(z)
        x=A[0,2]**2
        print('same spectrum e3=%.6f X=%.8g'%(x,x*(1-x)*(w[2]**2-w[1]**2)))
    print('v^2/Mpl eV %.5g vR^2/Mpl GeV at g=.6 %.5g'%(174.1**2/2.435e9,(M/.6)**2/2.435e18))

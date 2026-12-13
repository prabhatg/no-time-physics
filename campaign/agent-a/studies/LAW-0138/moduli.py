"""Exploratory light modulus attack. The extra mode is normalized like the matter field."""
import csv, numpy as np
from scipy.linalg import expm
from itertools import product
def trace_run(word,lam,r,gap):
    U=np.eye(3)
    for sign in word:
        g=(.8 if sign=='P' else -.8)
        W=np.array([[5j*g*g,g,lam*g],[-g,0,0],[-lam*g,0,1j*(r*g*g-gap)]])
        U=expm(W/len(word))@U
    target=(5+r)*.64-gap
    err=abs(np.linalg.det(U)-np.exp(1j*target))
    assert err<1e-12 and np.max(abs(U.conj().T@U-np.eye(3)))<1e-12
    small=np.linalg.det(U[:2,:2])
    assert abs(small-np.linalg.det(U)*U[2,2].conj())<1e-12
    if r==0 and gap==0:
        # Visible 2x2 transfer and one diagonal amplitude suffice for fixed bright direction.
        recovered=(1+lam**2)*small-lam**2*U[0,0]
        print('bright reconstruction',word,lam,abs(recovered-np.linalg.det(U)))
        assert abs(recovered-np.linalg.det(U))<1e-12
        assert abs(abs(U[0,0])**2+(1+lam**2)*abs(U[1,0])**2-1)<1e-12
    return [abs(small),np.angle(small*np.exp(-3.2j)),abs(U[2,0])**2,err]
with open('moduli.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['word','mix','modulus_shift','gap','two_channel_visibility','phase_error','photon_leak','full_error'])
    for test in product(('PPPP','PPMM','PMPM'),(0,.5,1.,3.),(0.,1.),(0.,2.)):
        vals=trace_run(*test)
        out.writerow([*test,*vals])
        if test[1:]==(1.,0.,0.):print(*test,*vals)
        if test[1]==0:assert abs(vals[1])<1e-12
print('gapped control',trace_run('PPMM',1.,1.,2.))
for lam in (1,3):
    vis,dph,_,_=trace_run('PPMM',lam,0.,0.)
    cross=2*vis*np.sin(1.92+dph-1.065)
    high=(1+vis**2+cross)/4
    low=(1+vis**2-cross)/4
    lost=(1-vis**2)/2
    print('coupling, high, low, missing',lam,high,low,lost)
    assert abs(1-high-low-lost)<1e-12
    assert (high>low)==(lam==1)
# Two tensor and two axiodilaton modes, rotating pump, no diagonal modulus contact.
for lam in [0.,1.,3.]:
    U=np.eye(6)
    for x,y in ((.8,0),(0,.8),(-.8,0),(0,-.8)):
        G=np.array([[x,y],[-y,x]])
        D=lam*np.array([[x,-y],[y,x]])
        T=np.column_stack((G,D))
        W=np.block([[5j*(x*x+y*y)*np.eye(2),T],[-T.T,np.zeros((4,4))]])
        U=expm(W/4)@U
    expected=np.exp(3.84j)
    full=np.linalg.det(U)*np.exp(-4j*.64)
    block=np.linalg.det(U[:4,:4])*np.exp(-4j*.64)
    assert abs(full-expected)<1e-12
    print('six modes lambda, missing amplitude, projection phase bias, full residual',
          lam,1-abs(block),np.angle(block/expected),abs(full-expected))

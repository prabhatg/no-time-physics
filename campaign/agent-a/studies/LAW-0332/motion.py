"""Full semiclassical mediator dynamics, with the committed release log as input."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from pathlib import Path
rows=[list(map(float,L.split()[-6:])) for L in Path('release.log').read_text().splitlines() if L.startswith('forecast')]
assert len(rows)==4
for j,dark,rate,t,X,Y in rows:
    n=3+int(dark); k=.4
    H=np.zeros((n,n))
    H[0,1]=H[1,0]=H[1,2]=H[2,1]=j
    A=np.diag([1.,0.,-1.]+[0.]*int(dark))
    rho=expm(-H);rho/=np.trace(rho)
    x0=1e-6
    def f(t,y):
        x,u=y[:2].real
        R=y[2:].reshape(n,n)
        B=H+x*A
        return np.r_[u,-k*x-np.trace(R@A).real,(-1j*(B@R-R@B)).ravel()]
    ans=solve_ivp(f,(0,t),np.r_[x0,0,rho.ravel()].astype(complex),method='DOP853',rtol=1.e-12,atol=1.e-17,t_eval=np.linspace(0,t,501))
    assert ans.success
    x,u=ans.y[:2].real
    D=ans.y[2:].T.reshape(-1,n,n)
    imb=np.trace(D@A,axis1=1,axis2=2).real
    energy=.5*(u*u+k*x*x)+x*imb+np.trace(D@H,axis1=1,axis2=2).real
    err=max(abs(x[-1]/(x0*X)-1),abs(imb[-1]/(x0*Y)-1))
    print('J dark measured X Y max fractional error energy drift',j,dark,x[-1]/x0,imb[-1]/x0,err,np.ptp(energy))
    assert err<.01 and np.ptp(energy)<1e-9

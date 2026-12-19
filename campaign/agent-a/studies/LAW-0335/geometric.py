"""Mean BD layer count. Shear and trace shape responses per spatial volume."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import sympy as sp
from scipy.special import roots_legendre

def angular_check():
    # Angular mean V_2 divided by pi, finite interval time T, displacement r<T.
    A,r,T=sp.symbols('A r T',positive=True)
    B=T-A
    # Sphere A inside the other ball, partial caps, or empty.
    C=2*A*A-A*(r*r+A*A-B*B)/r
    dC=4*A-(r*r+3*A*A-B*B)/r  # derivative at fixed B
    g=2*A**3/45-A*B**2/15
    z=(r*r-A*A-B*B)/(2*A*B)
    cross=-2*A**3*B**3/(15*r)*(3*z*z-1)/2
    partial=sp.cancel(2*(g*C+A*A*B*B*dC/30)+cross)
    full=2*sp.integrate(8*A**5/45,(A,0,(T-r)/2))
    H=sp.factor(full+sp.integrate(partial,(A,(T-r)/2,(T+r)/2)))
    target=(r*r-T*T)*(7*T**4-28*T*T*r*r+5*r**4)/2160
    assert sp.simplify(H-target)==0
    # Independent full-space convolution integral via product of reach volumes.
    tested=4*sp.integrate(r*r*H,(r,0,T))
    predicted=2*sp.integrate(8*A**5/45*4*B**3/3,(A,0,T))
    assert sp.simplify(tested-predicted)==0
    print('mean V2 / pi',H)
    print('integral V2 / pi^2',sp.factor(tested))

def scores(N):
    a,w=roots_legendre(N)
    v=(a+1)/2
    T=v[:,None]
    r=T*v[None,:]
    weight=(w[:,None]*w[None,:]/4)*(1-T)
    dv=4*np.pi*T*r**2
    shear=(np.pi/2160)*(r*r-T*T)*(7*T**4-28*T*T*r*r+5*r**4)
    trace=(1-T)**2/12
    var=(T*T+2*r*r)/60
    ans=[]
    for rho in (1/16,1,16,256,4096,65536):
        z=rho*np.pi/24*(T*T-r*r)**2
        e=np.exp(-z)
        F=e*(1-9*z+8*z*z-4*z**3/3)
        d=e*(-10+25*z-12*z*z+4*z**3/3)
        dd=e*(35-49*z+16*z*z-4*z**3/3)
        C=4/np.sqrt(6*rho)
        s2=-C*rho**2*np.sum(weight*(8*np.pi/45*T**5+dv*d*rho*shear))
        tr=32*trace*F+(40*trace+8*var)*z*d+8*trace*z*z*dd
        t2=C*(2*rho/3-rho**2*np.sum(weight*dv*tr))
        ans.append([rho,s2,t2])
    return np.array(ans)

if __name__=='__main__':
    angular_check()
    a,b=scores(256),scores(512)
    print('rho, shear epsilon^2, conformal epsilon^2')
    for r in b:print(*[f'{z:.9g}' for z in r])
    print('node doubling below 1e-6 absolute',np.max(abs(a-b))<1e-6)
    print('shear dilute negative',b[0,1]<0,'last within 5 percent',abs(b[-1,1]-1)<.05)

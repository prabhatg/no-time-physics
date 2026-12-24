"""Dimensionless SU(2) hedgehog, no fitted core profile."""
import numpy as np
from math import sqrt,pi
from scipy.integrate import simpson,solve_bvp
from scipy.special import spherical_jn as j
from scipy.optimize import brentq
MN=.93827209
gap=1.232-MN
M0=MN-gap/4
I0=1.5/gap
hc=.1973269804
def solve(m,fine):
    l=8e-4 if fine else 1.5e-3
    L=(600 if fine else 300) if m==0 else (30 if fine else 22)/m
    t=np.geomspace(l,L,900 if fine else 550)
    def ode(r,y):
        f,d=y
        s=np.sin(f)
        return [d,(-2*r*d+np.sin(2*f)*(1+s*s/r**2-d*d)+m*m*r*r*s)/(r*r+2*s*s)]
    def bc(a,b):
        return [a[0]-pi-l*a[1],b[1]+(2/L+m*m*L/(1+m*L))*b[0]]
    y=4*np.arctan(np.exp(-t))
    z=solve_bvp(ode,bc,t,np.array([y,-2/np.cosh(t)]),tol=1e-7 if fine else 3e-7,max_nodes=60000)
    assert z.success,z.message
    r=np.linspace(l,L,int(np.ceil(L*(160 if fine else 100)))+1)
    f,d=z.sol(r)
    assert min(f)>-1e-7 and max(d)<1e-7
    a=d*d
    b=(np.sin(f)/r)**2
    e2=.5*a+b
    e4=a*b+.5*b*b
    pot=2*m*m*np.sin(f/2)**2
    E=e2+e4+pot
    pr=a*(1+2*b)-E
    pt=b*(1+a+b)-E
    p=(pr+2*pt)/3
    S=pr-pt
    W=E+pt
    def vol(y):
        return 4*pi*simpson(y*r*r,x=r)
    B=vol(-d*b/(2*pi**2))
    ztail=(L**2*f[-1])**2 if m==0 else 0.
    corr=4*pi*ztail/L
    M=vol(E)+corr/L**2
    I=2/3*(vol(r*r*W)+corr)
    RE2=(vol(r*r*E)+3*corr)/M
    D=M*(vol(r*r*p)-corr)
    Ds=-4*M/15*(vol(r*r*S)+3*corr)
    node=np.where((p[:-1]>0)&(p[1:]<=0))[0]
    assert len(node)==1,node
    def press(x):
        y,v=z.sol(x)
        u=(np.sin(y)/x)**2
        return (-.5*v*v-u+v*v*u+.5*u*u)/3-2*m*m*np.sin(y/2)**2
    root=brentq(press,r[node[0]],r[node[0]+1])
    assert abs(B-1)<1e-5 and abs(vol(p)/M)<1e-6 and abs(vol(e2-e4+3*pot)/M)<3e-6
    assert abs(6*M*I-4*M*M*RE2-9*D)/abs(D)<3e-6
    assert abs(D/Ds-1)<1e-6
    length=sqrt(I0*M/(M0*I))
    scale=M0/M
    Dphys=D*(scale*length)**2
    if fine:
        print('pion M I D B zero at dimless r',m,M,I,D,B,root)
        print('calibrated length_fm pion_GeV D RE_fm node_fm',length*hc,m/length,Dphys,sqrt(RE2)*length*hc,root*length*hc)
        print('density r p shear w')
        for x in [.01,.25,.5,.75,1,1.25,1.5,2,3,4]:
            print('row',m,x,*[round(float(np.interp(x,r,y)),7) for y in [p,S,W]])
        # Finite transfer by independently integrated index-free identity.
        def obs(q):
            u=q*r
            Dq=-4*M/q**2*vol(S*j(2,u))
            Jq=vol(W*r*j(1,u))/(q*I)
            return Dq,Jq
        for q in [.25,.5,1.,2.]:
            Dq,Jq=obs(q)
            dD=(obs(q+1e-4)[0]-obs(q-1e-4)[0])/2e-4
            dr=vol(E*r*j(1,q*r))/q
            rhs=dr+(3*Dq+q*dD)/(4*M)
            assert abs(I*Jq-rhs)/I<2e-5
            print('q D J',q,Dq,Jq)
        if m==0:
            print('tail C squared',ztail)
            for q in [.10,.05,.025,.0125]:
                dq,jq=obs(q)
                print('soft q D slope ratio J slope ratio',q,(dq-D)/(q*pi**2*M*ztail/2),(.5-jq)/(q*pi**2*ztail/(4*I)))
    return np.array([M,I,D,B,root,Dphys,RE2])
if __name__=='__main__':
    for m in [0,.25,.5,1.]:
        low=solve(m,False)
        high=solve(m,True)
        diff=max(abs(low/high-1))
        assert diff<.002,diff
        print('domain check below 0.002',diff)

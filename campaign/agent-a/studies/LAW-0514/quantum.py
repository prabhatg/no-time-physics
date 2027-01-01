"""Single-occupation limit, frozen number rule and two polarization completions."""
from math import log,sqrt,exp,cos,sin
from statistics import NormalDist
from fractions import Fraction as F
from scipy.integrate import solve_ivp
import numpy as np
def show(name,*x): print(name,*('%.8g'%v for v in x))
# Explicit single-collision blocks. Label pairs |n,1> and |n+1,0> by their conserved count.
for n in range(100):
    a=sqrt(.001*n)
    U=np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
    assert np.max(abs(U.T@U-np.eye(2)))<1.e-14
    assert abs(U[1,0]**2-.001*n)<=.001**2*n*n/3+1.e-15
# Covariant rule. For initial polarization up and N=n let j be up count.
law=[F(0),F(1)]
for n in range(1,50):
    assert sum(law)==1
    assert sum((2*j-n)*v for j,v in enumerate(law))==F(n+2,3)
    dest=[F(0)]*(n+2)
    for j,v in enumerate(law):
        dest[j+1]+=v*F(j+1,n+2)
        dest[j]+=v*F(n-j+1,n+2)
    law=dest
print("100 collision blocks, 49 exact polarization sectors verified")
N=np.arange(120)
for z in [.06,.35,1.839]:
    g=1+z
    p=1/g
    X=log(g)
    start=np.zeros(len(N)); start[1]=1
    def change(t,r):
        f=N*r
        return np.r_[0,f[:-1]]-f
    run=solve_ivp(change,[0,X],start,rtol=1.e-11,atol=1.e-14,max_step=.01,method='DOP853')
    assert run.success
    r=run.y[:,-1]
    assert np.max(abs(r[1:]-p*(1-p)**(N[1:]-1)))<1.e-10
    assert abs(N@r-g)<1.e-10 and abs(((N-g)**2)@r-g*(g-1))<1.e-9
    assert abs((N+2)@r/(3*g)-(g+2)/(3*g))<1.e-10
    show('z-G-P1-var-X-fixed-covariant',z,g,p,g*(g-1),X,p*p,(g+2)/(3*g))
# Smith 2017 ATel 11047. Fractional polarization, not percent.
g=2.839
pol=.474
cap=1/g**2
assert 400/g>91.2 and 755<820.8
show('PKS-rest-nm',400/g,755/g)
show('min-escaping-flux-required-pol-covariant',(pol-cap)/(1-cap),pol*3*g/(g+2))
norm=NormalDist()
q=norm.inv_cdf(1-.025/128)
for s in [.001,.05,.10]:
    t=(pol-cap)/s
    show('error-residual-logLR-power',s,t,-t*t/2,norm.cdf(t-q)+norm.cdf(-q-t))
# Postman et al. 2024 LORRI pivot, nu I_nu in nW m^-2 sr^-1
h,c=6.62607015e-34,299792458.
unit=2*h*c*c/(608.e-9)**4*1.e9
show('sky-one-occupation-measurement-3sigma-limit',unit,11.16/unit,(11.16+3*1.65)/unit)
show('sky-min-added-nW-ratio-to-central',unit*.06,unit*.06/11.16)

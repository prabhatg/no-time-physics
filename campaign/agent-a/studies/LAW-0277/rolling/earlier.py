import numpy as np
from scipy.integrate import solve_ivp

D, B, r, m, rad = .25, .70, .125, 1e6, .30/3400
alpha = 4*B*r/D
a0 = 1/1091

def launch(seed):
    h = np.sqrt((B*(1-seed**2)**2 + (.05+rad/a0+D*(1+alpha*seed**2/2))/a0**3)
                /(1-1.125*D/(a0**3*m*m)))
    return [seed,0,a0**(-1.5),0,-1.5*h*a0**1.5/m,a0**1.5]

def energy(a,y):
    x,p,u,v,c,d = y
    rho = (B*((1-x*x)**2+2*(p/a**3)**2)
           + .5*D*((c*c+d*d)/a**6+(1+alpha*x*x)*(u*u+v*v)))
    return rho, np.sqrt(rho+(.05+rad/a)/a**3)

def rhs(N,y):
    a = np.exp(N)
    _,H = energy(a,y)
    x,p,u,v,c,d = y
    q = -m*a**3*(1+alpha*x*x)
    return np.array([mu*p/a**3,mu*a**3*x*(1-x*x-r*(u*u+v*v)),
                     m*c/a**3,m*d/a**3,q*u,q*v])/H

print('mu seed tol a dark/radiation max_charge_error')
for mu,seed in [(2,0),(2,.0001),(20,.0001),(60,.0001),(20,.01)]:
    for tol in (1e-9,1e-11):
        sol=solve_ivp(rhs,(np.log(a0),np.log(1e-9)),launch(seed),
                      rtol=tol,atol=tol*1e-10,method='DOP853',dense_output=True)
        assert sol.success
        x,p,u,v,c,d = sol.y
        err = max(abs(u*d-v*c-1))
        for a in (1e-5,1e-7,1e-9):
            rho,_=energy(a,sol.sol(np.log(a)))
            print(mu,seed,tol,a,'%.9g'%(rho*a**4/rad),'%.3g'%err)

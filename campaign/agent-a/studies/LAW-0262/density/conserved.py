from math import log,exp,sqrt,pi
from scipy.integrate import solve_ivp,quad
def prediction(z,tol):
    # Conformal moments M_j(eta)= int a^4(eta')*(eta-eta')^j d eta'.
    # s=sqrt(a), H0 units.
    def ode(s,m):
        q=2/sqrt(.315+.685*s**6)
        return [q*s**8,q*m[0],2*q*m[1],3*q*m[2]]
    sol=solve_ivp(ode,(0,1),[0.]*4,dense_output=True,method='DOP853',rtol=tol,atol=tol*1e-3)
    assert sol.success
    def iv(u):return 3/(4*pi*sol.sol(exp(-u/2))[3])
    t=log(1+z)
    v0=iv(0)
    def C(u):return iv(u)-v0
    def A(u):return exp(3*(t-u))
    def integrate(f):return quad(f,0,t,epsrel=tol,epsabs=tol,limit=200)[0]
    var=6*integrate(lambda u:A(u)*(A(u)-1)*C(u))
    cov=-3*integrate(lambda u:A(u)*C(u))
    return [C(t),var,cov,sqrt(var/C(t)),cov/sqrt(var*C(t))]
print('z var0 varTransfer cov sigmaRatio corr')
for z in [.51,1.,2.33]:
    a=prediction(z,1.e-8)
    b=prediction(z,1.e-11)
    assert all(abs(l/r-1)<.001 for l,r in zip(a,b))
    assert b[-1]<0
    print(z,*['%.8g'%v for v in b])

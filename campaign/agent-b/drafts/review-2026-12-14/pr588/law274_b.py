import numpy as np
from scipy.integrate import solve_ivp
# 1) DESI DR2 r_d-free ratio DM/DH vs A's count-family bound (1+z)ln(1+z) and LCDM
d=np.array([[0.510,13.588,.167,21.863,.425,-.459],[0.706,17.351,.177,19.455,.330,-.404],[0.934,21.576,.152,17.641,.193,-.416],[1.321,27.601,.318,14.176,.221,-.434],[1.484,30.512,.760,12.817,.516,-.500],[2.330,38.988,.531,8.632,.101,-.431]])
def E(z,Om): return np.sqrt(Om*(1+z)**3+1-Om)
from scipy.integrate import quad
print("z  DM/DH  err  bound(1+z)ln(1+z)  sigma_below_bound  LCDM(.2947)")
for z,dm,sdm,dh,sdh,r in d:
    R=dm/dh; sr=R*np.sqrt((sdm/dm)**2+(sdh/dh)**2-2*r*sdm*sdh/(dm*dh))
    b=(1+z)*np.log(1+z); l=quad(lambda x:1/E(x,.2947),0,z)[0]*E(z,.2947)
    print(f"{z:.3f} {R:.4f} {sr:.4f} {b:.4f} {(b-R)/sr:+.2f} {l:.4f}")
# 2) A's barrier ODE: u'=u(3+n-u), X' from fluid; check q>= (1-X)/2 numerically with nu=1/2
def rhs(lna,y):
    u,X=y; nu=.5; w=-1+nu*u/3; n=1.5*(1-X)+X*nu*u/2
    return [u*(3+n-u), X*(1-X)*(-3*w)]   # dX/dlna = X(1-X)(3 w_m - 3w), w_m=0
s=solve_ivp(rhs,[np.log(1e-4),np.log(1e3)],[4.5,1e-6],rtol=1e-10,atol=1e-12,dense_output=True)
L=np.linspace(np.log(1e-4),np.log(1e3),2000); u,X=s.sol(L); nu=.5
q=1.5*(1-X)+X*nu*u/2-1
print("min u",u.min()," min q-(1-X)/2",(q-(1-X)/2).min()," late X,u,q",X[-1],u[-1],q[-1])
# 3) Sorkin signed (everpresent) Lambda: fractional scatter of signed sum is O(1), mean zero
rng=np.random.default_rng(1); N=10**6; S=rng.choice([-1,1],size=(2000,)) # illustrative
print("signed process: mean 0, RMS ~ sqrt(N)/V; sign of Lambda random each coherence time")

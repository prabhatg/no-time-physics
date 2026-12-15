from math import pi,sqrt,log,exp
from scipy.integrate import solve_ivp
import numpy as np
import z3
from flint import arb as A,ctx
ctx.prec=160
M=2.435e18
F=74.1405854865
mS=3.17269660190e13
H=1.56495181088e13
mu0=173.34
R=3*mS*mS*(F-1)
v=246.647
mh=125.09
loop=16*pi**2
def rhs(t,y):
    a,b,c,d,l,j=y
    B=12*l+6*d*d-1.5*a*a-4.5*b*b
    L=24*l*l+l*(12*d*d-3*a*a-9*b*b)-6*d**4+3/8*(2*b**4+(a*a+b*b)**2)
    Y=d*(4.5*d*d-17*a*a/12-9*b*b/4-8*c*c)
    return np.array([41*a**3/6,-19*b**3/6,-7*c**3,Y,L,B])/loop

def zero(t,y):return y[4]
def T(mu):return log(mu/mu0)
def run(top,fac,w):
    start=np.array([.358521,.647550,1.1666,.93690*top,.12597,0.])
    end=T(fac*M)
    sol=solve_ivp(rhs,(0,end),start,rtol=1e-12,atol=1e-14,dense_output=True,method='DOP853',events=zero)
    assert sol.success
    root=sol.t_events[0]
    xi0=(w-24*pi)/24
    def xi(mu):return 1/6+(xi0-1/6)*exp(sol.sol(T(mu))[5]-sol.sol(end)[5])
    # Independent propagation of xi itself, from high scale down
    k0=sol.sol(end)
    def rev(t,y):
        ans=rhs(t,y)
        ans[5]*=y[5]-1/6
        return ans
    iv=k0.copy()
    iv[5]=xi0
    q=solve_ivp(rev,(end,0),iv,method='RK45',rtol=1e-11,atol=1e-13)
    assert q.success
    err=max(abs(q.y[:-1,-1]-start[:-1]).max(),abs(q.y[-1,-1]-xi(mu0)))
    assert err<1e-7
    beta=np.array([41/6,-19/6,-7])
    assert np.max(abs(k0[:3]**(-2)-(start[:3]**(-2)-2*end*beta/loop)))<1e-8
    ew=xi(mu0)
    f=1-1/F
    m2=12*xi(sqrt(R))/f
    friction=3-4/(3*(F-1)**2)+4/(3*(F-1))
    growth=(sqrt(friction**2-4*m2)-friction)/2
    print('%.2f %.5f %d %.7f %s %.7f %.7f %.7f %.7f %.7f %.7f %.7f %.5f %.5f'%(
        top,fac,w,exp(k0[5]),('%.4e'%(mu0*exp(root[0]))) if len(root) else 'none',k0[4],
        sol.sol(T(sqrt(R)))[4],xi0,xi(sqrt(R)),xi(H),ew,xi(1e10),m2,growth))
    return ew
print('yt_factor Λ/M W0 exp(I) λzero[GeV] λUV λR ξUV ξR ξH ξEW ξ1e10 m2/H2 growth')
for top in (1,.99,1.01):
    for fac in (sqrt(4*pi),1):
        for w in (1,4):
            ew=run(top,fac,w)
            if top==1 and w==1 and fac>1:x=ew
print('EW ΔF/M², mixing-only force/tensor at short range, Compton wavelength m, sqrt(R) GeV')
print('%.8g %.8g %.8g %.8g'%(-x*v*v/M**2,2*x*x*v*v/(M**2-x*v*v+6*x*x*v*v),1.973269804e-16/mh,sqrt(R)))
print('Arb UV fits')
for w in (1,4):print(((w-24*A.pi())/24).str(16))
x,h,a,b,k,j,r,t=z3.Reals('x h a b k j r t')
def check(label,*conds):
    s=z3.SolverFor('QF_NRA')
    s.add(*conds)
    ans=s.check()
    print(label,ans)
    assert ans==z3.unsat
check('Planck coefficient',a>0,x<0,a-x*h*h<=0)
check('negative curvature mass',x<0,r>0,x*r>=0)
check('running sign at bounded factor',x< -2,k>=1/10,6*j-1==k*(6*x-1),j>=0)
check('no nonzero radial extremum',a>0,x<0,b<=0,t>0,x*a+b*t==0)
check('positive growth root',a>0,b<0,k>=0,k*k+a*k+b==0,k==0)
check('threshold offset',b<0,a>=0,a< -b,k>=0,t>0,k*k+t*k+b+a==0,k==0)
check('mixing bound',a>0,x<0,6*x*x*h*h>=a-x*h*h+6*x*x*h*h)

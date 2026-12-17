import numpy as np
from cold import normal,f,m,run,show
from math import sin,cos,sqrt,log,pi
from scipy.integrate import solve_ivp
from scipy.special import ellipe,ellipk,gamma
from scipy.interpolate import CubicSpline
from multiprocessing import Pool
# Condition on the LAW-0265 central seed angle and its assumed transfer through reheating.
theta=1.56411945
sigma=2.15639646e-6
As=2.10195812e-9
def gas(t):
    a,b,c,d=np.polynomial.polynomial.polyval(t,np.loadtxt('gstar.csv',delimiter=',',skiprows=1))
    return a/b,a/b*d/(c+d)
def integrate(args):
    n,X=args
    T1,c0=normal(n)
    mesh=np.linspace(log(.16),log(80),4096)
    rho,entropy=gas(mesh)
    table=CubicSpline(mesh,np.column_stack((np.sqrt(75/rho),np.log(entropy))))
    ds=table.derivative()
    def fun(t,y):
        z=log(T1)-log(t)/(n+2)
        q=1+ds(z)[1]/3
        C=q*table(z)[0]
        mu=(3*q+n)/(n+2)
        th,v,h,u=y
        return C*v,-C*sin(th)-mu*v/t,C*u,-C*cos(th)*h-mu*u/t
    t=1.e-5
    assert T1*t**(-1/(n+2))<80 and T1*X**(-1/(n+2))>.16
    grid=np.linspace(.8*X,X,2001)
    sol=solve_ivp(fun,[t,X],[theta,0.,1.,0.],method='DOP853',rtol=2.e-10,atol=1.e-13,t_eval=grid)
    assert sol.success
    th,v,h,u=sol.y
    amplitude=np.sin(th/2)**2+v*v/4
    action=8/pi*(ellipe(amplitude)-(1-amplitude)*ellipk(amplitude))
    deriv=2*ellipk(amplitude)/pi*(np.sin(th)*h+v*u)
    factor=c0*grid**((n+3)/(n+2))*75/np.exp(table(log(T1)-np.log(grid)/(n+2))[:,1])
    def avg(x):return np.trapezoid(x*factor,x=grid)/(.2*X)
    F=avg(action)
    dF=avg(deriv)
    V=(sigma*dF)**2
    return n,X,F,dF,sigma*dF/F,sigma*dF,V/(V+As)
if __name__=='__main__':
    print('g rho entropy',*gas(log(2.54)))
    nu=1/12
    harmonic=theta**2*normal(4)[1]*4**nu*gamma(1+nu)**2/pi
    fixed=run(-log(pi-theta))[0]
    show('constant g75 harmonic nonlinear ratio',harmonic,fixed,fixed/harmonic)
    print('n X F dF Sigma_ax Sigma_cdm beta_iso')
    with Pool(3) as pool:
        a,b,c,d=pool.map(integrate,[(3.5,400),(4,400),(4,800),(4.5,400)])
    for t in (a,b,c,d):show(*t)
    assert abs(b[2]/c[2]-1)<.0001 and abs(b[3]/c[3]-1)<.001
    # competing hot-action scenario using inherited numbers at 15 TeV
    gap=theta-pi/2
    k=cos(gap/2)**2
    J=8/pi*(ellipe(k)-(1-k)*ellipk(k))
    DJ=4/pi*ellipk(k)*(-sin(gap)/2)
    T=15000
    eps=f/(sqrt(6)*2.435e18)
    C=m*f*sqrt(eps*(1.976484+.0057315091))/(4.4e-10*(2*pi**2/45*126.39824)*T)
    show('instant action at 15TeV, F dF SigmaAx SigmaCDM beta_iso',C*J,C*DJ,sigma*DJ/J,sigma*C*DJ,(sigma*C*DJ)**2/((sigma*C*DJ)**2+As))

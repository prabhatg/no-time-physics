"""Tree-level weak rates and an instantaneous capture proxy. MeV and seconds."""
from plasma import *
from scipy.special import expit
from scipy.interpolate import CubicSpline
me=.510999
Q=1.29333
def evolve(row,n):
    z,w=leggauss(n)
    y=(z+1)/2
    def nodes(lo,hi):
        E=lo+(hi-lo)*y*y
        return E,w*y*(hi-lo)*E*np.sqrt(E*E-me**2)
    e,d=nodes(me,Q)
    norm=879.4*(d@(Q-e)**2)
    def rates(t,nu):
        def kernel(E,measure,v,a,b):
            return ((measure*v*v)@np.array([a*(1-b),b*(1-a)]).T)/norm
        # n beta decay and reverse
        R=kernel(e,d,Q-e,expit(e/t),expit((e-Q)/nu))
        # neutrino capture and reverse
        E,D=nodes(Q,Q+45*t)
        R+=kernel(E,D,E-Q,expit((Q-E)/nu),expit(-E/t))
        # positron capture and reverse
        E,D=nodes(me,me+45*t)
        return R+kernel(E,D,E+Q,expit(-E/t),expit((-E-Q)/nu))
    test=max(abs(b/a/np.exp(-Q/t)-1) for t in np.geomspace(.07,10,80) for a,b in [rates(t,t)])
    assert test<1e-8
    def bath_em(t):
        E,D=nodes(me,me+45*t)
        f=expit(-E/t)
        rho=pi*pi*t**4/15+2/pi**2*(D@(E*f))
        press=pi*pi*t**4/45+2/(3*pi**2)*(D@((E*E-me**2)/E*f))
        c=4*pi*pi*t**4/15+2/pi**2*(D@(E**2*f*(1-f)/t))
        return rho,(rho+press)/t,c/(3*(rho+press))
    s2=bath_em(2)[1]
    x,t,_,A,frac,hub,du,S,delta,J=population(float(row['visible']))
    dt=CubicSpline(x,du/hub*6.58212e-25)
    q,dec,c=np.loadtxt('distribution.csv',delimiter=',',skiprows=1).T
    w0=(dec+c)*(float(row['lambda'])/L)**2/float(row['D'])
    p0=q*2*A[0]
    mass=float(row['mass_GeV'])
    def rhs(x,y):
        t=10*exp(-x)
        if t>2:
            nu=t
            age=float(dt(np.log(2000/t)))
        else:
            rho,s,gamma=bath_em(t)
            nu=2*(s/s2)**(1/3)
            a=aend*2/nu
            rho=(rho+(3+delta)*7*pi*pi*nu**4/120)*1e-12
            rho+=entropy(T0,3.91)/a**3*(.0224/fac+w0@np.hypot(p0/a,mass))
            age=gamma*6.58212e-25/H(rho)
        a,b=rates(t,nu)
        return [age*(b-(a+b)*y[0]),age]
    def table(t):
        _,s,_=bath_em(t)
        nu=2*(s/s2)**(1/3)
        age=rhs(np.log(10/t),[0,0])[1]
        return [age,nu,*rates(t,nu)]
    z=solve_ivp(rhs,(0,np.log(10/.16)),[expit(-Q/10),0],method="Radau",rtol=2e-9,atol=2e-11)
    assert z.success
    return table,z.y[0,-1]

from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    import fit
from math import pi,sin,cos,sqrt,log
from scipy.integrate import quad
from scipy.integrate import solve_ivp
import numpy as np
def fmt(*a):return ' '.join('%.10g'%x for x in a)
s,t,a,b,g=map(float,[fit.s,fit.t,fit.a,fit.b,fit.g])
z=np.array([0.,s,t]); w=np.sqrt(z+.25)
u=np.sqrt([1,a,b])
F=3*pi**4*np.sin(w)/(w*(w*w-pi*pi)*(w*w-4*pi*pi))
def f(t):return sin(pi*t/2)**4 if 0<t<2 else 0.
def D(t):return (.25*f(t)+pi*pi/2*(cos(pi*t)-cos(2*pi*t)))/g if 0<t<2 else 0.
print('direct input, odd parity, delay, polarity, work1 work2 total, E0 Eodd Eeven')
for direct in [1,0]:
    c=np.ones(3) if direct else -z/g
    f1=f if direct else D
    for sign in [1,-1]:
        r=np.array([1,sign,1])
        for delay in [0,.25]:
            e1=.5*np.sum((u*c*F)**2); e2=.5*np.sum((u*F)**2)
            for j in [1,-1]:
                def ode(tau,Y):
                    u1=u*f1(tau);u2=u*r*j*f(tau-delay)
                    return np.r_[Y[3:6],u1+u2-w*w*Y[:3],u1@Y[3:6],u2@Y[3:6]]
                res=solve_ivp(ode,[0,2+delay],np.zeros(8),rtol=1e-11,atol=2e-12,method='DOP853',max_step=.025)
                assert res.success
                Y=res.y[:,-1]
                E=.5*abs(u*F*(c+j*r*np.exp(1j*w*delay)))**2
                assert np.max(abs(E-.5*((w*Y[:3])**2+Y[3:6]**2)))<1e-7
                assert abs(E.sum()-Y[6:].sum())<1e-7
                print(direct,sign,delay,j,fmt(*Y[6:],E.sum(),*E))
                if j==1:hi=E.sum()
                else:
                    assert abs(hi+E.sum()-2*(e1+e2))<1e-8
                    print('contrast',fmt((hi-E.sum())/(hi+E.sum())))
# Conservative finite reservoir bound: integral of each absolute force times
# integral of all absolute forces; |velocity| <= integrated force norm
u1=np.linalg.norm(u)
B1=u1*2*(.25+pi*pi)/g
B2=u1*2
print('available energy sufficient per reservoir, direct and derivative',fmt(B2*(B2+B1),B1*(B2+B1)))
# Unknown gain-free phase visibility modeled by independent signs per random phase.
print('n at split .5, eta=.8, visibility .85',int(2*log(40)/(.8*.85*.45)**2)+1)

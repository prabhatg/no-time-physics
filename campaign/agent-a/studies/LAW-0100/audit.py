"""Separate integration of physical decay densities in log temperature."""
from production import *
from scipy.integrate import solve_ivp
for R in B['reheat_GeV']:
    def source(z,y):
        T=R*np.exp(-z)
        H=np.sqrt((pi**2/30*g*T**4)/(3*M*M))
        low=np.arcsinh(40*T/h)
        def integrand(t):
            E=h*np.cosh(t);p=h*np.sinh(t)
            return p*p*h*np.exp(-E/T)
        dens=quad(integrand,0,low,epsabs=1.e-18)[0]/(2*pi*pi)
        return [2*width(L)*dens/(entropy(T,g)*H)]
    y=solve_ivp(source,(0,np.log(R)),[0.],method='DOP853',rtol=1e-10,atol=1e-22,max_step=.05)
    q,dY=distribution(R,L,384)
    print('R physical integral shells relative',R,y.y[0,-1],dY.sum(),y.y[0,-1]/dY.sum()-1)
    assert y.success and abs(y.y[0,-1]/dY.sum()-1)<1.e-7

"""Exploratory. Is the hot signal already free at peak temperature?"""
from waves import r0,f0,slope,hub,mfit,eos_model,np,solve_ivp
from scipy.optimize import brentq

def split(g,step,width):
    unit=1.e36/(3*(2.435e27*mfit*.001)**2)
    bath,temp,vac,_=eos_model(512,width)
    floor=vac*unit
    def hot(b):
        return float(bath(b/unit)*unit)-f0*unit-slope*(b-unit*r0)
    def ode(x,z):
        L,d,b,Y,V,P,U=z
        h=hub(L+d+b,Y,V)
        c=.05*(1+np.tanh((x*.1-8)/2))
        f=float(bath(b/unit)*unit)
        return -c*L,c*L-(3*h+.1*g)*d,.1*g*d-h*(4*b-f),V,4*L+d+f-Y-3*h*V,U,(hot(b) if b>unit*r0 else 0.)-P-3*h*U
    sol=solve_ivp(ode,[0.,200.],[.01,0.,floor,4*(.01+floor),0.,0.,0.],dense_output=True,
                  method='DOP853',max_step=step,rtol=1e-12,atol=1e-18)
    assert sol.success
    p=brentq(lambda t:ode(t,sol.sol(t))[2],15.,150.)
    end=brentq(lambda t:sol.sol(t)[2]-unit*r0,p,200.)
    L,d,b,Y,V,P,U=sol.sol(p)
    # Residual in two conventions. At the peak F'=0 but F'' is nonzero.
    def hom(t,z):
        L,d,b,Y,V,_,_=sol.sol(t)
        h=hub(L+d+b,Y,V)
        return z[1],-z[0]-3*h*z[1],z[3],-z[2]-3*h*z[3]
    q=P-hot(b)
    h=hub(L+d+b,Y,V)
    def check(dt):
        l=np.arange(-6,7)
        f=np.array([hot(e) for e in sol.sol(p+dt*l)[2]])
        poly=np.polynomial.Polynomial.fit(l*dt,f,6)
        a,j=poly.deriv(2)(0.),poly.deriv(3)(0.)
        # y_part=F-F''-3hF', v_part=-F'''-3hF'' when F'=0.
        s=solve_ivp(hom,[p,end],[q,U,q+a,U+j+3*h*a],method='DOP853',max_step=.3,rtol=1e-12,atol=1e-19)
        assert s.success
        z=s.y[:,-1].reshape(2,2)
        return np.linalg.norm(z,axis=1)/np.linalg.norm(sol.sol(end)[5:])
    print(' '.join('%.8g'%v for v in (g,width,step,p,float(temp(b/unit)),end,*check(.07),*check(.035))),flush=True)
print('g width step xpeak Tpeak x170 A0/Atot A2/Atot repeat_dt_halved')
for width in [.12,.24]:
    for g in [1.,4.]:
        for step in [.25,.125]:split(g,step,width)

"""Linear fixed-initial-expansion test and nonlinear free-phase fit."""
from history import *

def drive(model):
    def rhs(n,X):
        u,v,s,t=X
        h=exp(-2*n)
        tau=model.p.maps(model.lnC-4*n)[1]
        f=4/((4-tau)*h)
        return v*f,(-3*h*v-u+h*h*tau)*f,t*f,(-3*h*t-s)*f
    ans=solve_ivp(rhs,(-.5*log(100),.5*log(800)),(0,0,1,-100),rtol=2e-10,atol=1e-19,method='DOP853')
    assert ans.success
    return ans.y[:,-1].reshape(2,2)

for m in [.0063,.0134,.02]:
    model=Model(m,Plasma())
    C=model.C
    rf=800.**-2
    T,tau=model.p.trace(C*rf)
    t1=model.p.maps(log(C*rf),1)[1]
    gs=C*rf/(pi**2/30*T**4)*(1-tau/4)
    E=tau*rf
    U=-(4-tau)/800*rf*(tau+t1)
    tnorm=C/4*(T0/T)**3*gs0/gs
    offset=np.array([E,U])
    u,d=drive(model)
    c=u-offset
    Y=-d@c/(d@d)
    min2=(c@c-(d@c)**2/(d@d))
    det=c[0]*d[1]-d[0]*c[1]
    assert abs(det**2/(d@d)/min2-1)<1e-8
    X=Y,Y*Y/400-100*Y
    approx=tnorm*min2/baryon
    exact=model.cold(model.solve(100,1/800,X)[0],800)
    print('m_meV linear baseline optimumY minRatio nonlinearRatio',vals(1.e3*m,tnorm*(c@c)/baryon,Y,approx,exact))
    # Known targets achieved by choosing two incoming components.
    for direction in [1.,-1.]:
        target=offset+np.array([direction*sqrt(cdm/tnorm),0.])
        sol,peak,top=model.solve(1/800,100,target,tol=1.e-11)
        initial=sol(-.5*log(100))
        h=root(*initial,1.e4)
        predicted=model.cold(model.solve(100,1/800,initial,tol=1.e-11)[0],800)
        print('fit initial Y V shifted_h ratio peak absY',vals(*initial,h-100,predicted,peak,top))
        assert abs(predicted*baryon/cdm-1)<1.e-4

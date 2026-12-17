import numpy as np
from scipy.integrate import solve_ivp
M=2.435e18
f=np.sqrt(M*.938272)
eps=f/(M*np.sqrt(6))
C=3*M/(f*np.sqrt(6))
p=np.pi/2-1.5641040270572002
v0=1.2519215655331959e-9
g=106.75
Fstar=g/(g+1)
def run(xi,t0,width,depth,tol):
    # y=(delta,delta',F,ln rho, integral [4-(4-xi F)(1-K)-6K]).
    def integrate(ini,n,dt,gamma):
        def rhs(t,y):
            d,v,F,w,L=y
            k=(eps*v)**2
            tp=-eps*xi*np.sin(d)*v
            red=(4-xi*F)*(1-k)+6*k
            return (v, C*xi*(1-k)*F*np.sin(d)-(3-red/2)*v,
                    gamma*(Fstar-F)+(xi+tp)*F*(1-F),-red,4-red)
        def event(t,y):return y[0]-1
        event.terminal=True
        s=solve_ivp(rhs,(n,n+dt),ini,method='DOP853',rtol=tol,atol=tol/100,max_step=dt/100,events=event)
        assert s.success
        assert np.max(abs(s.y[3]+4*s.t-s.y[4]))<1e-9
        return s.t[-1],s.y[:,-1]
    y=[p,v0,0.,0.,0.]
    if t0:
        t,y=integrate(y,0,t0,0)
        assert abs(t-t0)<1e-8
    end,y=integrate(y,t0,width,depth/width)
    return np.array([end,*y[:3],(eps*y[1])**2,y[-1]])
print('xi start duration depth | end_or_hit delta velocity visible kinetic traceWork')
for row in [(.01,0,1.,4.),(.01,.9999,.0001,4.),(0.,0.,1.,4.),(.03,.9999,.0001,4.),(.03,.99999,.00001,4.)]:
    result=run(*row,1e-10)
    ref=run(*row,1e-12)
    assert np.allclose(result,ref,rtol=1e-8,atol=1e-10)
    print(*row,*['%.10g'%v for v in ref])
    if row[1]>0:
        assert (ref[1]<.007) == (row[2]<.0001)
        assert ref[1]<.01 and ref[3]>.97
    elif row[0]:
        assert ref[0]<.5 and ref[1]>.99
    else:
        assert ref[1]<.01 and ref[3]>.97

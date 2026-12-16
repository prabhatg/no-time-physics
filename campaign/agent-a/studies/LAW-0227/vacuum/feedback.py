import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt,pi
y=.7210138631
C=y/.685
def evolve(q,tol,step):
    # Integrate the old causal cone using x=sqrt(a).
    # d(H0 t) = x²g dx, so the birth weight for the zeroth moment is x^8 g dx.
    def old(x,p):
        g=2/sqrt(.315+.685*x**6)
        return [x**8*g]+[j*g*p[j-1] for j in (1,2,3)]
    def run(fun,initial,event=None):
        ans=solve_ivp(fun,(0.,1.),initial,method='DOP853',rtol=tol,atol=tol*1.e-3,
                      max_step=step,events=event)
        assert ans.success
        return ans
    init=run(old,[0.]*4).y[:,-1]
    assert abs(4*pi/3*init[-1]-.1230803430709)<1.e-10
    def rec(p):
        f=p[3]/init[-1]
        x=(y+q*(f-1))/f
        return f,x
    def future(t,p):
        _,x=rec(p)
        a,h=p[-2:]
        m=C*h*h-x
        return [a**3]+[j*p[j-1]/a for j in (1,2,3)]+[h*a,-1.5*m/C]
    def stop(t,p):
        f,x=rec(p)
        h=p[-1]
        return min(2-f,h,C*h*h-x)
    stop.terminal=True
    r=run(future,[*init,1.,1.],stop)
    assert r.status==1
    p=r.y[:,-1]; a,h=p[-2:]
    f,x=rec(p); m=C*h*h-x
    outcome=['doubling','turn','depleted'][np.argmin([2-f,h,m])]
    if q==y:
        assert np.max(abs(r.y[-1]**2-.685-.315/r.y[-2]**3))<1.e-8
    return outcome,np.array([r.t[-1],f,a,h,x,m])
print('q, event, H0 elapsed, f, a, h, X, M, refinement discrepancy')
for q in [0,y,1,2,-1]:
    tag,v=evolve(q,1.e-9,.04)
    t,w=evolve(q,1.e-12,.01)
    err=np.max(abs(v-w))
    assert err<1.e-6 and tag==t
    print(q,t,*('%.9f'%x if abs(x)>1.e-10 else '0' for x in w),'below 1e-7' if err<1.e-7 else 'below 1e-6')

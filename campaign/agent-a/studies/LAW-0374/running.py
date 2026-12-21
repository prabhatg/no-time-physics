"""Threshold audit. Run python -B running.py with SciPy 1.17.0."""
from math import pi, log
from scipy.integrate import solve_ivp, quad

top = log(1000.)
cross = tuple(map(log, [163.,4.18,1.27]))
eps = 1e-4

def run(a0, order, finite=False):
    def beta(n,a):
        return (11-2*n/3)*a*a/(2*pi)+(order>1)*(102-38*n/3)*a**3/(8*pi**2)
    def gamma(n,a):
        return (order>0)*2*a/pi+(order>1)*(404/3-40*n/9)*(a/(4*pi))**2
    def match(a):
        x = (a/pi)**2 * finite
        return (a*(1+11*x/72), 1+33*x/72, 1+89*x/432)
    def flow(n,t0,t1,a,h,goal=None):
        def hit(t,y):
            return t-y[1]-goal
        hit.terminal = True
        sol = solve_ivp(lambda t,y: (-beta(n,y[0]),-gamma(n,y[0])),
                        (t0,t1),(a,h),events=None if goal is None else hit,
                        method="DOP853",rtol=1e-12,atol=1e-14)
        assert sol.success and sol.status == int(goal is not None)
        return sol.t[-1],*sol.y[:,-1]
    def transfer(n,a,L,s):
        b,f,z = match(a)
        tau = (s+gamma(n,a)*L)/(1+gamma(n,a))
        newL = tau-f*beta(n,a)/beta(n-1,b)*(tau-L)
        news = tau+gamma(n-1,b)*(tau-newL)+2*(z-1)/(z*a)*beta(n,a)*(L-tau)
        return tau,newL,news
    t,a,h = top,a0,0.
    L,s = 0.,1.
    inputs,taus = [],[]
    for n,target in zip((6,5,4),cross):
        t,a,h = flow(n,t,target,a,h)
        inputs.append(t-h)
        tau,L,s = transfer(n,a,L,s)
        taus.append(tau)
        assert all(abs(v-1)<1e-13 for v in transfer(n,a,1.,1.))
        a,_,z = match(a)
        h += log(z)
    def solve(delta):
        t,a,h = top,a0,delta
        times = []
        for n,initial in zip((6,5,4),inputs):
            t,a,h = flow(n,t,0.,a,h,initial)
            times.append(t)
            a,_,z = match(a)
            h += log(z)
        _,a,h = flow(3,t,0.,a,h)
        return a,h,times
    am,hm,tm = solve(-eps)
    ap,hp,tp = solve(eps)
    dL = quad(lambda x:1/beta(3,x),am,ap)[0]/(2*eps)
    ds = (hp-hm-quad(lambda x:gamma(3,x)/beta(3,x),am,ap)[0])/(2*eps)
    assert max(abs(L-dL),abs(s-ds),*(abs(q-(j-i)/(2*eps))
              for i,j,q in zip(tm,tp,taus)))<1e-6
    if order==0:
        assert abs(L-2/9)<1e-12
    if order==2 and a0==.089:
        print("plan band",.17<L<.32,"plan separation",abs(L-2/9)>.001)
    assert s>L
    print(f"{a0:.3f} {order} {int(finite)}",*(f"{x:.7f}" for x in [*taus,L,s,s-L]))

print("alpha6 order finite tau_t tau_b tau_c L3 s3 s3-L3")
for a0 in [.087,.089,.091]:
    for k,finite in [(0,False),(1,False),(2,False),(2,True)]:
        run(a0,k,finite)
print("All finite differences agree to 1e-6 and dilation controls pass.")
alpha = 1/137.036
def charge(W,L,s,chiral=False,scale=0):
    b = 4+4+8*L/3+(s-L)/3*chiral-7*W-11*scale/3
    return b*alpha/(2*pi)
assert abs(charge(1.,1.,1.,True,1.))<1e-15
for ch,expected in [(False,43/27),(True,50/27)]:
    assert abs(charge(1,2/9,1.,ch)*2*pi/alpha-expected)<1e-13
print("Electromagnetic dilation and 43/27, 50/27 checks pass.")
for w in [0,1]:
    for ch in [False,True]:
        print(f"W={w} chiral={ch} Dlnalpha0={charge(w,2/9,1.,ch):.8f}")

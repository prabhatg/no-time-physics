"""Primary equations 1,3 of Eichhorn-Held 1803.04027, SM charges.
No mass conversion, no observational top input. Python 3.12, SciPy, NumPy.
"""
from math import pi,log,sqrt,exp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import z3 as z
h=1/(16*pi*pi)
fg,fy=.0097,.0001188
L=log(1e19/173.)
b2,b3,by=-19/6,-7,41/6
X=fg/(h*by)
B=(fy/h-X/12)/6
T=B+X/3
J=h*np.array([[9*T,3*T],[3*B,9*B]])
g20,g30=.64779,1.1666
def emit(key,*vals):
    print(key,*('%.9g'%v for v in vals))
def gauge(mu,g,b,uv):
    # squared coupling from crossover towards the UV or IR.
    inv=1/g**2-2*h*b*L
    if uv:
        e=exp(-2*fg*mu)
        return e/(inv-h*b/fg*(1-e))
    return 1/(inv-2*h*b*mu)
def integrate(top_shift=0.,bottom_shift=0.,start=1450.,direct=False,target=173.):
    # Rival terms above crossover are -h * shift * g3^2 * yi.
    # Both vanish at the UV fixed point with zero Jacobian in g3.
    def rhs(uv):
        def f(mu,y):
            Xrun=X if uv else 1/(1/X-2*h*by*mu)
            U=gauge(mu,g20,b2,uv)
            V=gauge(mu,g30,b3,uv)
            t,b=exp(2*y[0]),exp(2*y[1])
            c=9*U/4+8*V
            return [h*(4.5*t+1.5*b-c-17*Xrun/12) - (fy+h*top_shift*V if uv else 0),
                    h*(4.5*b+1.5*t-c-5*Xrun/12) - (fy+h*bottom_shift*V if uv else 0)]
        return f
    def step(y,start,stop,uv):
        v=solve_ivp(rhs(uv),(start,stop),y,method='DOP853',rtol=1e-12,atol=1e-14)
        assert v.success
        return v.y[:,-1]
    z0=np.log([sqrt(T),sqrt(B)])
    zc=z0 if direct else step(z0,start,0.,True)
    ti,bi=np.exp(step(zc,0.,-L+log(target/173),False))
    tc,bc=np.exp(zc)
    return tc,bc,3*(tc**2-bc**2)/X,ti,bi
def checks():
    x,t,b,p,r,u,v,d,c,H=z.Reals('x t b p r u v d c H')
    # p is f_g, r is f_y in these checks. H is h.
    def impossible(name,*conditions):
        s=z.Solver()
        s.add(*conditions)
        res=s.check()
        print(name,res)
        assert res==z.unsat
    impossible('positive branch threshold',H>0,p>0,41*H*x==6*p,3*(t-b)==x,
               12*r==H*(18*t+54*b-5*x),z.Xor(b>0,82*r>p))
    det=(2*p+9*H*t)*(2*p+9*H*b)-9*H*H*b*t
    impossible('critical surface curvature', (2*p+9*H*t)*u+3*H*t*v==2*H*c*t,
               3*H*b*u+(2*p+9*H*b)*v==2*H*c*b,det*(u-v)!=4*p*H*c*(t-b))
    # On R_t <= r < 1 and R_b <= 1, each log-ratio derivative
    # has an upper bound that is strictly negative when t>0.
    a,y=z.Reals('r_t r_b')
    impossible('comparison branch bounds', t>0,b>0,H>0,r>0,r<1,a>0,a<=r,y>0,y<=1,
               z.Or(9*t*(a*a-1)+3*b*(y*y-1)>9*t*(r*r-1),
                    3*t*(a*a-1)+9*b*(y*y-1)>3*t*(r*r-1),3*H*t*(r*r-1)>=0))
    impossible('upper branch inequality', t>0,b>0,a>1,y>=1,
               z.Or(9*t*(a*a-1)+3*b*(y*y-1)<9*t*(a*a-1),
                    3*t*(a*a-1)+9*b*(y*y-1)<=0, (a**2-1)/a**2<=0))
    # Nonlinear relevant trajectory and ratio crossing. At D=X/3,
    # common gauge contributions move the splitting for g2,g3≠0.
    impossible('split derivative at fixed Y values',c>0,H>0,t>b,d==-2*H*c*(t-b),d>=0)
    # UV analytic rival changes T to T(1+q V) leaving B unchanged.
    # s=d(log(1+qV))/d(log k), qV=u. f_t correction =4.5 h T u-s/2,
    # f_b correction=1.5 h T u. Identity in log Yukawas.
    s=z.Real('s')
    impossible('exact analytic rival',z.Or(H*(9*t*(1+u)+3*b)/2-(9*H*t*u-s)/2 != H*(9*t+3*b)/2+s/2,
                            H*(3*t*(1+u)+9*b)/2-3*H*t*u/2 != H*(3*t+9*b)/2))
if __name__=='__main__':
    checks()
    emit('gY* yt* yb*',sqrt(X),sqrt(T),sqrt(B))
    emit('fy edge, excess',fg/82,fy-fg/82)
    emit('theta in unsquared chart',fg,fg,-2*fg,*sorted(-np.linalg.eigvals(J)))
    for c in [2.25,8.]:
        u,v=np.linalg.solve(2*fg*np.eye(2)+J,2*h*c*np.array([T,B]))
        emit('critical curvature c, uT, uB, uT-uB',c,u,v,u-v)
    emit('gY at 173',sqrt(1/(1/X+2*by*h*L)))
    print('start tc bc ratio3D/X t173 b173')
    for length in [600.,1000.,1450.,1700.]:
        emit(str(length),*integrate(start=length))
    emit('naive',*integrate(direct=True))
    ref=integrate()
    print('at fixed b173 and fixed FP including exponents')
    print('top_shift bottom_shift tc bc ratio3D/X t173 b173 delta_t173_pct')
    for k in [-2.,-1.,-.01,0.,.01,1.,2.]:
        j=brentq(lambda j:integrate(k,j)[-1]-ref[-1],-3.,3.,xtol=1e-12) if k else 0.
        out=integrate(k,j)
        assert abs(out[-1]-ref[-1])<1e-13
        emit('split',k,j,*out,100*(out[-2]/ref[-2]-1))
    # EH diagnostic. Continue the printed beta system unchanged below 173.
    # This is not heavy-particle matching.
    low=integrate(target=4.2)[-1]
    print('control. Keep the printed equations to 4.2 GeV. top_shift bottom_shift t173 b4.2 delta_t173_pct')
    for k in [-1.,0.,1.]:
        j=brentq(lambda j:integrate(k,j,target=4.2)[-1]-low,-3.,3.,xtol=1e-12) if k else 0.
        t=integrate(k,j)[-2]
        b=integrate(k,j,target=4.2)[-1]
        assert abs(b-low)<1e-13
        emit('at 4.2',k,j,t,b,100*(t/ref[-2]-1))

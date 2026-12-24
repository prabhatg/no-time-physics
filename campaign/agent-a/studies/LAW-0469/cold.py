from base import *
from scipy.optimize import minimize
def relax(Q,L=36,N=480):
    dx=L/N
    x=dx*np.arange(1,N)
    m=4*pi*dx
    a=(3+sqrt(33))/4
    z=sqrt(3*(a-1))
    R=(3*Q/(4*pi*a*.859135))**(1/3)
    seed=1/(1+np.exp((x-R)*1.6))
    def obj(y):
        u,v=y.reshape(2,-1)
        f,s=u/x,v/x
        q=f*f
        w=Q/(u@u*m)
        G=(2*(y@y)-2*(u[1:]@u[:-1]+v[1:]@v[:-1]))/(2*dx*dx)
        V=.5*np.sum(u*u*(1+.5*(1-q)**2)+v*v*(1-q+s*s/6))
        lap=(2*y.reshape(2,-1)-np.pad(y.reshape(2,-1),((0,0),(1,1)))[:,:-2]-np.pad(y.reshape(2,-1),((0,0),(1,1)))[:,2:])/dx**2
        grad=lap+np.array([u*(1.5-2*q+1.5*q*q-s*s-w*w),v*(1-q+s*s/3)])
        return G+V+w*Q/(2*m),grad.ravel()
    start=np.r_[sqrt(a)*seed*x,z*seed*x]
    res=minimize(obj,start,method='L-BFGS-B',jac=True,options={'ftol':1e-14,'maxiter':5000})
    u,v=res.x.reshape(2,-1)
    return x,u,v
from scipy.linalg import eigh_tridiagonal
from functools import lru_cache
def spectrum(sol,L,n):
    dx=L/n
    v=sol.sol(dx*np.arange(1,n))[0]
    return eigh_tridiagonal(2/dx**2+1-v*v,-np.ones(n-2)/dx**2,
       select='i',select_range=(0,0),eigvals_only=True)[0]
def cost(w,x,f,p,s,t):
    def I(z):return 4*pi*simpson(x*x*z,x=x)
    G=I(.5*(p**2+t**2))
    V=I(.5*f**2*(1+.5*(1-f**2)**2)+.5*(1-f**2)*s*s+s**4/12)
    Q=w*I(f*f)
    T=w*Q/2
    assert abs(G+3*(V-T))<2.e-6*Q
    return Q,(T+G+V)/Q
@lru_cache(None)
def base(e):
    w,sol=lump(e,1e-8,801)
    x=np.linspace(0,sol.x[-1],16001)
    Q,E=cost(w,x,*sol.sol(x),0,0)
    return Q,E,w,sol
def old(Q):
    e=brentq(lambda t:base(t)[0]-Q,.075,.52,xtol=1e-11)
    return base(e)
def ordered(Q,L=35,tol=2e-7):
    x,u,v=relax(Q,L,560)
    h=.001
    r=np.linspace(h,L,661)
    f=np.interp(r,x,u/x)
    s=np.interp(r,x,v/x)
    assert s[0]>1,(Q,s[0])
    q=np.cumsum(r*r*f*f)
    w=Q/(4*pi*simpson(r*r*f*f,x=r))
    seed=[f,np.gradient(f,r),s,np.gradient(s,r),Q*q/q[-1]]
    def forces(f,s,w):
        return f*(1.5-2*f*f+1.5*f**4-s*s-w*w),s*(1-f*f+s*s/3)
    def ode(r,y,p):
        f,a,s,b,c=y
        g,j=forces(f,s,p[0])
        return np.array([a,g-2*a/r,b,j-2*b/r,4*pi*p[0]*r*r*f*f])
    def bc(l,r,p):
        g,j=forces(l[0],l[2],p[0])
        return [l[1]-h*g/3,l[3]-h*j/3,l[4]-4*pi*h**3*p[0]*l[0]**2/3,r[0],r[2],r[4]-Q]
    sol=solve_bvp(ode,bc,r,seed,p=[w],tol=tol,max_nodes=40000)
    assert sol.success,(Q,sol.message)
    w=sol.p[0]
    r=np.linspace(0,L,16001)
    f,a,s,b,_=sol.sol(r)
    num,E=cost(w,r,f,a,s,b)
    assert abs(num/Q-1)<1e-6 and s[0]>1
    return num,E,w,sol

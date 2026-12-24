"""Dynamical-prefactor control, and a finite-deadline laboratory discriminator."""
from cool import *
from scipy.integrate import cumulative_trapezoid
def experiments(X,N):
    y=np.linspace(0,sqrt(2),N+1)
    V=X*(2*y**2-y**4)
    tau=4*X*simpson(np.exp(V)*cumulative_trapezoid(np.exp(-V),y,initial=0),x=y)
    # Reversible birth-death discretization. Reflect 0, absorb sqrt(2).
    k=1/(4*X*y[1]**2)
    forward=k*np.exp(-np.diff(V)/2)
    backward=k*np.exp(np.diff(V)/2)
    forward[0]*=2
    diag=forward+np.r_[0,backward[:-1]]
    lam,U=eigh_tridiagonal(diag,-np.sqrt(forward[:-1]*backward[:-1]))
    prob=lambda t:1-U[0,:]@(np.exp(-lam*t)*(U.T@(np.exp(-V[:-1]/2)*np.r_[1.,np.full(N-1,sqrt(2))])))
    return tau,prob
def lab(N):
    deadline=experiments(5,N)[0]
    p=[]
    for x in [.55,1.,1.8]:
        X=5*(3+x*x)**2/(16*x)
        tau,F=experiments(X,N)
        p.append(F(deadline))
        out(N,'control X deadline mean switch',x,X,deadline,tau,p[-1])
    diff=min(p[1]-p[0],p[1]-p[2])
    eps=.03
    cut=.2
    trials=320
    out('N per group, min gap, size and miss bounds',trials,diff,exp(-trials*(cut-eps)**2),2*exp(-trials*(diff-eps-cut)**2))
    assert diff>cut+eps
def rate(q):
    t,a,b,l=curves(q,.08,32,40,back=False)[:4]
    dx=log(80)/2048
    T=4*np.exp(-(np.arange(2048)+.5)*dx)
    L=CubicSpline(t,l)(T)
    E=CubicSpline(t,a)(T)*unit/T
    base=dx*mu/(pi*H1*T**2)*np.exp(-E)
    out(q,'unit and overdamped',-np.expm1(-sum(base)),-np.expm1(-sum(base*sqrt(2)*L)))
if __name__=='__main__':
    for n in [250,500,1000]:lab(n)
    for q in [12375,12400,12500,12600,12700]:rate(q)

"""Adversarial shape fit, conditional on direct pointwise errors only."""
from thermal import *
from scipy.interpolate import BSpline
from scipy.optimize import linprog
R=Response(model,mfit)
r,F,p,v,k,s=R.i
def fit(N,mesh):
    edges=np.linspace(.25,4.2,N)
    knots=np.r_[[edges[0]]*3,edges,[edges[-1]]*3]
    n=len(knots)-4
    def basis(x):return BSpline(knots,np.eye(n),3)(np.maximum(x,.25))*smooth((x[:,None]-.25)/.32)
    def shape(x,c,width):
        u,sig,e=eos(x).T
        return samples(x,np.zeros((len(c),2)),width)+sig*e*(c@basis(x).T)
    def hist(c):return History(c,n=mesh,fun=shape)
    def residual(c,step=.019):
        c=np.atleast_2d(c)
        return move(R,hist(c),np.tile([[F+p],[v]],(1,len(c))),True,step=step).T/[.001,.03]
    c=np.zeros(n)
    x=np.linspace(0,xmax,1101)
    u,sig,e=eos(x).T
    for i in range(5):
        z=residual(np.vstack([c,c+.00005*np.eye(n)]))
        J=(z[1:]-z[0]).T/.00005
        # bound coefficient infinity norm, keep >= 3% of the central trace
        M=np.r_[np.eye(n),-np.eye(n)]
        a=np.r_[np.c_[M,-np.ones(2*n)],np.c_[-basis(x),np.zeros(len(x))]]
        b=np.r_[np.zeros(2*n),.97*u/sig]
        ans=linprog(np.r_[np.zeros(n),1],A_ub=a,b_ub=b,A_eq=np.c_[J,np.zeros(2)],b_eq=J@c-z[0],bounds=(None,None),options={'primal_feasibility_tolerance':1.e-10})
        assert ans.success
        c=ans.x[:-1]
    if __name__=="__main__" and __import__("sys").argv[1:]==["--export"]:
        np.savetxt("curve.csv",np.c_[hist(c).f.x,*[g.f(g.f.x,j) for g in [History(),hist(c)] for j in [0,1]]],delimiter=",",fmt="%.16g",header="x,f,df,rival,drival",comments="")
    out('N mesh coefficients',N,mesh,*c)
    x=np.linspace(0,xmax,30001)
    e,f,d=[a.ravel() for a in hist(c).at(x)]
    u,sig,et=eos(x).T
    X=xdata[(xdata>=0)&(xdata<=xmax)]
    sel=(xdata>=0)&(xdata<=xmax)
    E,A,D=[a.ravel() for a in hist(c).at(X)]
    checks=[max(abs(f/e-u)/sig),max(abs(E*30/np.pi**2-gr[sel])/dgr[sel]),max(abs((4*E-A)*7.5/np.pi**2-gs[sel])/dgs[sel])]
    out('w rho s max_error_fractions min_trace min_cs2 max_cs2 residual',*checks,min(f/e),min(1/(3*d)),max(1/(3*d)),*residual(c,.006)[0])
    ratios=np.array([1,.999,1.001])
    scores=screen(R,hist(ratios[:,None]*c),step=.006)
    for ratio,col in zip(ratios,scores.T):out('scale A cold',ratio,*col[2:4])
    return min(f/e)>0 and max(checks)<1 and scores[2,0]<.01
if __name__=='__main__':assert fit(24,32)

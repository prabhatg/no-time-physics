from cool import *
def soft(q,h=.05,L=32):
    r,u,z,w,E=state(q,'A',h,L)
    d=4*pi*h
    lam,psi=eigh_tridiagonal(2/h**2+1-(u/r)**2,-np.ones(len(r)-1)/h**2,select='i',select_range=(0,0))
    P=psi[:,0]/sqrt(d)
    J=u*(P/r)**2
    bare=d*sum(P**4/r**2)/12
    D=lap(len(u),h)+sp.diags(1.5-6*(u/r)**2+7.5*(u/r)**4-w*w)
    U=spsolve(D,u)
    B=spsolve(D,J)
    y=B-U*(4*w*w*(u@B)/(u@u+4*w*w*(u@U)))
    return lam[0],bare,.5*d*(J@y)-bare

def predict(q,tab,h=.08,L=32):
    t,a,_,l=tab[:4]
    l0,_,b=soft(q,h,L)
    assert abs(l0-l[0])<1e-9
    alpha=np.polyfit(t[:4]**2*1./(12*v*v),l[:4],2)[1]
    T=2*v*sqrt(l0/alpha)
    X=rho*sqrt(alpha)*l0**1.5/(18*b)
    cold=rho*rho*l0**1.5/(3*b)
    return alpha,T,X,cold
def locate(h,L,N):
    # bracket by grid, then interpolate logarithm of cumulative hazard
    qs=np.arange(12100,12701,50)
    vals=np.array([sweep(curves(int(q),h,L,N,back=False)) for q in qs])
    assert np.all(np.diff(vals)>0)
    inv=CubicSpline(vals,qs)
    for rate in [.01,1.,100.]:
        thresholds=inv(np.log(-np.log1p(-np.array([.1,.5,.9]))/rate))
        out('h L N rate q10 q50 q90',h,L,N,rate,*thresholds)
        if rate==1.:
            for q in thresholds:
                lf=sweep(curves(float(q),h,L,N,back=False))
                out('direct inversion check',q,-np.expm1(-np.exp(lf)))
if __name__=='__main__':
    for q in [10000,12000,12375,13000,14000]:
        tab=curves(q,back=False)
        alpha,T,X,Q=predict(q,tab)
        t,x,r=optimum(tab)
        out(q,'alpha Tpred Xpred Xcold Tactual/Tpred Xactual/Xpred',alpha,T,X,Q,t/T,x/X)
        if q==12375:assert max(abs(t/T-1),abs(x/X-1))<.15
    for h,L,N in [(.16,32,40),(.08,32,40),(.04,34,80)]:locate(h,L,N)
    for model in ['common','neutral','massive','cold']:
        for q in [10000,12375,12400]:
            tab=curves(q,.04,34,80,model)
            out(model,q,'T X ratio lnF lnR PBA PAB memory',*optimum(tab),*sweep(tab))
            if q==12375 and model=='common':
                for lo,hi in [(.05,4),(.05,2),(.05,1),(.05,.75),(.05,.5),(.8,4)]:
                    out('range',lo,hi,*sweep(tab,8192,lo,hi))

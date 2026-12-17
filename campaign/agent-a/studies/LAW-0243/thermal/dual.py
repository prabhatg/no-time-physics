# Backward homogeneous adjoint quadrature for the prescribed-background control
from heat import *
def dual(model,m,start=170.,end=140.,step=.01):
    C=3*M**2*(m*.001)**2
    k=1.e36/C
    def exterior(T):
        r,F,A,U,s=model(T)
        h=np.sqrt(r*k)
        # Independent symmetric estimates of acceleration and velocity corrections
        def p0(t):
            r,F,A,U,s=model(t)
            du=(model(t+.15)[3]-model(t-.15)[3])/.3
            return -k*k*(r*(U+A*du)+U*F/2)
        v=(p0(T+.15)-p0(T-.15))/.3
        return np.array([p0(T),h*(U*k+A*v)])
    def rhs(T,X):
        a,b,u,v=X
        r,F,A,U,s=model(T)
        h=sqrt(r*k)
        return np.array([b,3*h*b-a,v,3*h*v-u])/(A*h)
    z=solve_ivp(rhs,(end,start),[1,0,0,1],rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True)
    assert z.success
    samples=int(round((start-end)/step))
    T=np.linspace(end,start,samples+1)
    a,b,u,v=z.sol(T)
    r,F,A,U,s=model(T).T
    init=exterior(start)
    q,w=np.array([[a[-1],b[-1]],[u[-1],v[-1]]])@init
    dp,dv=np.array([q,w])-exterior(end)+np.trapezoid(np.asarray([a,u])*U*k/A,T,axis=-1)
    full=exterior(end)[0]+dp+F[0]*k
    return C/4*(dp**2+dv**2/(1+full))/sqrt(1+full)*s0/(s[0]*1e27*baryon)
if __name__=='__main__':
    model=family('base')
    out('m linear adjoint coarse adjoint fine')
    for m in [*masses,5.43157422]:
        r=run(model,m,linear=True)(140.)
        a,b=dual(model,m),dual(model,m,step=.002)
        out(m,r,a,b)
        assert abs(b-r)<.001*r

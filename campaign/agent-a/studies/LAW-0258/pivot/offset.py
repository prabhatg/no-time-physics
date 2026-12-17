from modes import *
def go(w0,ds):
    def init(s,y):
        lp,N,R,W,r,hv=y
        p=exp(lp);z=exp(s)-1;w=exp(s)*r
        rho=z*z+w*w
        f=1-a*a/(2*M*M)*(z+b*rho/2+C*rho*rho/4)
        return p,z,w,rho,f
    def event(s,y):return init(s,y)[-1]
    event.terminal=True
    def rhs(s,y):
        lp,N,R,W,r,hv=y
        p,z,w,rho,f=init(s,y)
        K=(a*p/M)**2*(1+hv*hv)/6
        h=(sqrt(W*W+(1+R)*(4*(f*f+K)+R**2/u**2))-W)/(2*(1+R))
        d=exp(s)/p
        gx=1+z*(b+C*rho);gy=w*(b+C*rho)
        return [3*d*(f*gx/p-h),h*d,d*W,d*(4*f*f-2*K-R/u**2-3*h*W),hv-r,3*d*f*(gy-hv*gx)/p]
    sol=solve_ivp(rhs,[0,sm+.1],[log(.994219137579),0,4*u*u,0,w0,0],rtol=2e-11,atol=2e-13,method='DOP853',max_step=ds,events=event)
    assert sol.status==1
    return np.array([sol.y[1,-1],np.arctan(sol.y[4,-1]/(1-exp(-sol.t[-1])))])
print('step w N angle Nprime angleprime parityError')
for ds in [.15,.075]:
    for w in [0,.01,.1,1,5,10]:
        x=go(w,ds)
        e=go(-w,ds)-x*[1,-1]
        der=(go(w+.0001,ds)-go(w-.0001,ds))/.0002
        emit(ds,w,*x,*der,max(abs(e)))
        assert max(abs(e))<1e-9

"""Exploratory Higgs trace launch. Match in Cartesian coordinates, then integrate fall in log radius."""
from cone import *
def env(r,cut):
    if r<edge or not cut:return r,1.,0.
    w=r/edge-1
    return edge*(1+sqrt(pi)/2*erf(w)),exp(-w*w),-2*w*exp(-w*w)/edge
def ch(t):
    p=t/4.9
    for j in range(5):
        v=sqrt(1-(.30*sin(p))**2)
        m=4+.9*cos(p)/v
        p-=(4*p+3*asin(.30*sin(p))-t)/m
    g,gp=align(t)
    return g,gp,-30*cos(p)/420/m
def calc(row,ks,grid=.0025):
    seed,d,cut,tilt,K,scale=row
    coeff=scale*(9*100000**4+12*30000**4+2*1100**4)/(16*pi**2)
    # b is retuned once for reference tilt. Keep bare b fixed in the stresses.
    uH=125**2/2; DH=uH*246**2/4
    def z(t):return sqrt(1+t*S*sqrt(6)*M/(4*DH))-1
    def cur(t):return 4*DH*z(t)*(1+z(t))/(f*f*H*H)
    B=b+(cur(1)-cur(tilt))/3
    T=coeff-2*DH*z(tilt)
    factor=1+T/(2*G**4)
    # U=(G^4+T/2)F²+T(zf²−1)/2
    Bp=(b+cur(1)/3)/factor
    def force(x,y,hess=False):
        r=hypot(x,y); t=atan2(y,x)
        s=y/r;c=x/r
        g,gp,gpp=ch(t)
        W,Wp,Wpp=env(r,cut)
        # d[−C z² ln z]/dz=−C z(2ln z+1)
        # gradient divided by 3H²a. Conformal corrections negligible in early patch.
        logr=log((r/R)**2)
        alpha=2*a*a/(.938272**2*G**4)
        extra=alpha*(coeff*(2*logr+1)-T)
        cubic=C*factor+extra
        if not hess:
            return ((B+cubic*r*r)*x+d*(Wp*g*c-W*gp/r*s),
                (B+cubic*r*r)*y+tilt+d*(Wp*g*s+W*gp/r*c))
        rr=B+(3*cubic+4*alpha*coeff)*r*r+d*Wpp*g
        rt=d*gp*(Wp-W/r)/r
        tt=B+cubic*r*r+d*(Wp*g+W*gpp/r)/r
        return rr*c*c+tt*s*s-2*rt*c*s,(rr-tt)*s*c+rt*(c*c-s*s),rr*s*s+tt*c*c+2*rt*s*c
    for xt,yt in [(.1,-.7),(.9,1.4),(3.,-.8),(6.,4.)]:
        aa,ab,bb=force(xt,yt,True)
        step=1.e-5
        fp=np.array([np.subtract(force(xt+i,yt+j),force(xt-i,yt-j))/(2*step)
                      for i,j in [(step,0),(0,step)]])
        assert np.max(abs(fp-[[aa,ab],[ab,bb]]))<1.e-7
    def dynamics(T,Y):
        x,y,h,k=Y
        j,l=force(x,y)
        return h,k,3*(j-h),3*(l-k)
    def event(T,Y):return Y[1]
    event.terminal=True
    def solve(fun,span,Y,**kwargs):
        sol=solve_ivp(fun,span,Y,method='DOP853',rtol=2e-11,atol=2e-14,**kwargs)
        assert sol.success
        return sol
    init=[seed,-14,*force(seed,-14)]
    pre=solve(dynamics,[0,100],init,events=event,dense_output=True,max_step=.1)
    P=pre.y[:,-1]
    assert abs(P[1])<1.e-10 and pre.t[-1]>12
    post=solve(dynamics,[0,11],P,dense_output=True,max_step=.1)
    from scipy.interpolate import CubicSpline
    L=np.linspace(-9,10,int(19/grid)+1)
    assert ks.min()-log(K)>-9 and ks.max()+6<10
    X,Y=np.hstack([pre.sol(L[L<0]+pre.t[-1]),post.sol(L[L>=0])])[:2]
    hessian=CubicSpline(L,np.array([force(float(x),float(y),True) for x,y in zip(X,Y)]))
    def wave(x,state):
        aa,ab,bb=hessian(ks-log(x)).T
        l,lp,m,mp,o,op,p,pp=state.reshape(8,-1)
        A=3*aa/x**2-1;B1=3*ab/x**2;E=3*bb/x**2-1
        return np.stack([lp,2*lp/x+A*l+B1*m,mp,2*mp/x+E*m+B1*l,op,2*op/x+A*o+B1*p,pp,2*pp/x+E*p+B1*o]).ravel()
    start=np.repeat([1-1j*K,K,0,0,0,0,1-1j*K,K],len(ks))
    mode=solve(wave,[K,exp(-6)],start).y[:,-1].reshape(8,-1)
    mode[1::2]*=-exp(-6)
    dt=4-ks
    def local(t,state):
        n=ks+6+t*dt
        xx=np.exp(2*(ks-n))
        aa,ab,bb=hessian(n).T
        l,lp,m,mp,o,op,p,pp=state.reshape(8,-1)
        A=3*aa-xx;B1=3*ab;E=3*bb-xx
        return (dt*np.stack([lp,-3*lp+A*l+B1*m,mp,-3*mp+E*m+B1*l,op,-3*op+A*o+B1*p,pp,-3*pp+E*p+B1*o])).ravel()
    data=solve(local,[0,1],mode.ravel()).y[:,-1].reshape(8,-1)
    Tm=np.transpose(data.reshape(2,4,-1)[:,[0,2,1,3]],(2,1,0))
    x,y,v,w=post.sol(10)
    r0=hypot(x,y)
    # Restore exact Higgs term and radial action on the fall, keeping the same effective b at zero.
    bp=Bp
    qp=bp*f*f/(4*M*M)
    def late(s,state):
        t,P,w,N=state
        r=exp(s);u=P*r*r
        zf=(r/R)**2
        F=1-qp*zf-(1-qp)*zf**2
        V,gr,gt=terms(r,t,d,cut,0.)
        F0=1-q*zf-(1-q)*zf**2
        gr+=factor*F*r*(bp+8*(1-qp)*(M*a/f**2)**2*r*r)-F0*r*(b+C*r*r)
        Z=z(tilt)*(1-zf)
        A4=exp(4*a*r*sin(t)/(sqrt(6)*M))
        VH=-A4*DH*Z*(2+Z)
        gy=-4*VH/(sqrt(6)*M*S)
        gr+=gy*sin(t)-4*DH*A4*z(tilt)*(1+Z)*a*r/(f*f*S)
        gt+=gy*cos(t)
        W=-coeff*zf*zf*log(zf)
        gy=-4*A4*W/(sqrt(6)*M*S)
        gr+=gy*sin(t)+2*r*zf*a*a/f**2*(A4*coeff*(2*log(zf)+1)-T)/(a*S)
        gt+=gy*cos(t)
        h=sqrt(V+(factor*F*F-F0*F0)+(VH+A4*W+T*(zf*zf-1)/2)/G**4+rel*(u*u+w*w)/6)
        return w/u,(3*(gr-h*u)+w*w/r)/(r*u)-2*P,3*r*(gt-h*w)/u-w,h*r/u
    zero=atan2(y,x),(x*v+y*w)/r0**3,(x*w-y*v)/r0,10.
    arrival=solve(late,[log(r0),log(R)],zero,max_step=.12)
    theta,_,ang,N=arrival.y[:,-1]
    # On the spatially flat slice, match k/(aH)=exp(-10).
    s10=post.sol(10)
    def endpoint(xy):
        x,y,v,w=xy
        rr=hypot(x,y)
        st=atan2(y,x),(x*v+y*w)/rr**3,(x*w-y*v)/rr,0.
        zf=solve(late,[log(rr),log(R)],st,max_step=.09)
        theta1,P,W,E=zf.y[:,-1]
        density=D*(1-cos(theta1))*rel+rel*((P*R**2)**2+W**2)/6
        return np.array([E,theta1,log(density)])
    def diff(step):
        Jac=np.array([(endpoint(s10+e)-endpoint(s10-e))/(2*step) for e in np.eye(4)*step]).T
        check=Jac@np.array(dynamics(10,s10))
        assert np.max(abs(check-[-1.,0.,0.]))<2e-5
        V=Jac@Tm*H/(2*pi*a)
        aa,bb,ld=np.sum(abs(V)**2,axis=-1).T
        return np.array([aa*1e9,np.sqrt(bb),(V[:,0].conj()*V[:,1]).sum(axis=1).real/np.sqrt(aa*bb),np.sqrt(ld)])
    v1=diff(.0001);v2=diff(.000025)
    assert np.max(abs(v1-v2))<1e-5
    assert np.max(v2[-1])<1e-7
    return N,theta,v2

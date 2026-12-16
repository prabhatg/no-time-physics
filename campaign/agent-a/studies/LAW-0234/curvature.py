from score import *
def start(scale,k):
    B,H,Ht,y,n,rho=bg(-span,scale)
    R=rho/p
    q=k/B
    F=H/y
    w=n/y
    Y=y*y
    K=np.diag(Y*(6*y-3+2*y*R))+3*c*np.outer(Y,Y)
    l=np.diag(R/(6*F))
    X=np.linalg.solve(K,np.diag(2*y**3*(3-2*q*q/y))@l)
    bc=-3*c*(y**3@l)
    d=bc+np.diag(q*q/y)@X-2*q*q*np.diag(1+w)@l
    return -d/(y*H)[:,None]
def test(scale,k):
    initrate=start(scale,k)
    report('scale k initial directional Ricci d/dN from L and R seeds',scale,k,*initrate[0])
    assert err(initrate,-geometry(-span,scale,k)[:2,4:6]/bg(-span,scale)[3][:,None])<1.e-8
    # Measure curvature from ADM geometry, reconstruct physical lapse by differentiating xi.
    def sample(t):
        _,_,Z,g,*_=flow(t,scale,k,True)
        return np.vstack([Z[4:6],g])
    mx=0
    for t in np.linspace(-span,span,11):
        B,H,Ht,y,n,rho=bg(t,scale)
        A,o,Z,g,*_=flow(t,scale,k,True)
        h=2.e-4
        d=H*((sample(t-2*h)-8*sample(t-h)+8*sample(t+h)-sample(t+2*h))/(12*h)+sample(t)@A)
        Xdot,gdot=d[:2],d[2:]
        F=H/y
        R=gdot/n[:,None]+3*F[:,None]*g+((k/(B*y))**2)[:,None]*(F[:,None]*Z[4:6]+Z[6:8]+Xdot/n[:,None])
        mx=max(mx,err(R,o[2:4]))
    report('max direct geometric residual',mx)
    if k<20:assert mx<1e-5
for scale,k in cases():test(scale,k)
for scale in [1000,100000,50]:
    # additional discriminator. Hidden contribution to the initial focusing derivative has one blind scale
    root=brentq(lambda k:start(scale,k)[0,1],.001,100)
    report('hidden cancellation scale k, local gain',scale,root,start(scale,root)[0,0])
    obs=physical(span,scale)@directsolve(scale,root,1.e-11)(span)
    report('end directional Ricci from hidden seed',obs[2,5])

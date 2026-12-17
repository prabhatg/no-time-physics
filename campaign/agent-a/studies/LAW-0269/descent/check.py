from descent import *
from flint import arb as A,ctx
ctx.prec=168
def moments():
    # Constant coefficients derived after examining the soft sequence.
    q=A(1)/4;rt=A(2)**q
    def B(a,b):return a.gamma()*b.gamma()/(a+b).gamma()
    norm1=rt*B(q,2*q)/(4*A(2).sqrt())
    norm2=rt**3*A(2).sqrt()*B(3*q,6*q)/64
    print('exact IR coeffs radial angular',*((z**2).str(13) for z in [9*norm2/2,norm1/2]))
    r=A(8).sqrt()/A('.03')
    R=r-11/r**3
    alpha=A('.039')
    amp=1+3/(alpha*R)+3/(alpha*R)**2
    cost=amp*amp*1100/(5*alpha*R**5)
    print('tail error exponent',cost.str(9))
    assert cost<A('.000004')
    print('variation of delay proxy in inverse power regime')
    for change in [.5,1,2,4]:show('deficitRatio period',change,dwell(drag*change))
def center(k,x,tol):
    # Equal halves of a time-even background.
    y,p=tail(k,x)
    H,err=transfer(k,x,tol)
    (a,b),(c,d)=H
    Q=a*y+b*p;P=c*y+d*p
    return np.real(Q*np.conj(P))**2
def controls():
    k=np.array([.05,.1,2*pi/56,2*pi/40,.35,.70,.90])
    n=center(k,.03,2e-10)
    n2=center(k,.015,5e-12)
    n3=center(k,.03,5e-12)
    n4=soft(k,.03,5e-12)[0]
    show('half x tail numerical roundtrip',np.max(abs(n3/n2-1)),np.max(abs(n/n3-1)),np.max(abs(n4/n3-1)))
    for q in [.05,.025,.0125,.00625,.003125,.0015625]:
        k=np.array([q])
        n=center(k,q/2,5e-13)
        show('center k scaled rad ang',q,q**6*n[0,0],q**2*n[1,0])
def homogeneous(tol):
    def rhs(s,y):
        x,v,N,w=y
        rate=h*sqrt((1-x**4)**2+16*v*v)
        return v,x**3*(1-x**4)/4-3*rate*v,rate,96*rate*v*v
    def turn(s,y):return y[1]
    turn.direction=1
    turn.terminal=True
    x=.03
    r=solve_ivp(rhs,(0,1300),[x,x*x*sqrt(2-x**4)/4,0.,0.],events=turn,method="DOP853",rtol=tol,atol=tol*1e-3)
    assert r.success and r.status==1
    x,v,N,W=r.y[:,-1]
    show('homogeneous tol, s, predicted s, N, work/drag, drift/drag',tol,r.t[-1],dt+dwell(drag)/2,N,W/drag,(W-2*x**4+x**8)/drag)
def through(L,N,delta,tol):
    # Initial .03 Gaussian on the first outgoing hill descent, reflect the
    # first half of the separatrix, then use a conservative near-top period.
    k0=2*pi/L
    k=2*N*sin(pi/N)/L if N else k0
    k=np.array([k])
    w=np.sqrt(omega2(np.array([k0]),.03))[:,0]
    q=1/np.sqrt(w);p=-1j*np.sqrt(w)
    (a,b),(c,d)=transfer(k,.03,tol)[0][:,:,:,0]
    Q=a*q+b*p;P=c*q+d*p
    z=sqrt(1-delta)
    def rhs(angle,v):
        t=delta/(1+z)+2*z*cos(angle/2)**2
        h1=t**(-.75)
        om=k*k+sqrt(t)*(np.array([7,1])*t-np.array([3,1]))/4
        return np.r_[h1*v[2:],-om*h1*v[:2]]
    r=solve_ivp(rhs,[0,2*pi],np.r_[Q,P],method='DOP853',rtol=tol,atol=tol*.01)
    assert r.success
    q,p=r.y[:2,-1],r.y[2:,-1]
    om=np.sqrt(omega2(k,(1+z)**.25))[:,0]
    n=(abs(p)**2/om+om*abs(q)**2)/4-.5
    return np.r_[n,np.max(abs(np.imag(q*np.conj(p))-1))]
def timing():
    obs=np.loadtxt('turns.txt',usecols=[2]).reshape(5,3)
    for i,(L,N) in enumerate([(40,24),(40,32),(40,48),(56,32)]):
        delta=box(L,N)
        a,b,c=obs[[0,2,3,4][i]]
        aim=768+4*(a-c)/(a+c-2*b)
        time=dt+dwell(delta)/2
        show('turn L N time sampledEstimate diff',L,N,time,aim,time-aim)
        assert abs(time/aim-1)<.1
        u=through(L,N,delta,1e-10);v=through(L,N,delta,3e-12)
        show('L N phaseSlip vRad vAng Werr relTol max',L,N,(2*N*sin(pi/N)-2*pi)/L*dwell(delta),*v,np.max(abs(u[:2]/v[:2]-1)))
        for n,dl in [(0,delta),(N,drag)]:
            show('alternative N deficit κ phase rad ang Werr',n,dl,(2*n*sin(pi/n) if n else 2*pi)/L*dwell(dl),*through(L,n,dl,3e-12))
if __name__=='__main__':
    moments();controls()
    for tol in [1e-11,1e-12,1e-13]: homogeneous(tol)
    timing()

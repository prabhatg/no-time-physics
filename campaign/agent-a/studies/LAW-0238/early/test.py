from mpmath import mp as m
m.dps=110
p=m.mpf('.0086543123993')
c=p/(1-2*p)
def check(A,B,chi,Y):
    C=1-2*A+B
    L=A-B
    y=m.mpf(Y)
    def f(y):return C*(y**3-1)+3*L*(y*y-1)+3*B*(y-1)
    def g(y):return 3*C*(1-1/y)+3*L*(1-1/y**2)+B*(1-1/y**3)
    def h(y):return C+2*L/y+B/(y*y)
    def eq(u):
        X=c*(f(y)+f(u))
        return (X*u*u+g(u)*u**4-chi*(X*y*y+g(y)*y**4))/(y**5 if chi else u)
    guess=y*m.sqrt(chi) if chi else B/(c*f(y))
    u=guess*m.findroot(lambda t:eq(t*guess),m.mpf(1))
    assert abs(eq(u))<1e-50
    X=c*(f(y)+f(u))
    Y=[y,u]
    R=[t*h(t)/X for t in Y]
    F=[t*t*g(t)/X for t in Y]
    q=[m.sqrt(c*t**3*h(t)/X) for t in Y]
    def r(i,d):
        return (2*d+3*R[i])/(2+4*F[i]+3*R[i])
    d=m.findroot(lambda d:d+1-sum(3*q[i]**2*(1-r(i,d))/2 for i in (0,1)),m.mpf('.2'))
    v=[r(i,d) for i in (0,1)]
    W=[(v[i]*C+(1+v[i])*L/t+B/t**2)/h(t) for i,t in enumerate(Y)]
    assert min(*v,*W,*R,*q)>0
    K,G=m.matrix(2,2),m.matrix(2,2)
    for i in range(2):
        for j in range(2):
            K[i,j]=3*q[i]*q[j]+int(i==j)*(3*R[i]+2*d)/v[i]
            G[i,j]=q[i]*q[j]*(2*W[i]+2*W[j]-1)+int(i==j)*(R[i]*(4*W[i]-v[i])-4*W[i]/3+2*d/3)
    speed=sorted(m.re(z) for z in m.eig(K**-1*G,left=False,right=False))
    print(A,B,chi,m.nstr(y,6),'u/y d r1 r2 speeds2',*(m.nstr(t,9) for t in [u/y,d,*v,*speed]))
    if y<2:assert min(speed)>0
    if y>=1e8:
        z=m.matrix([1,chi**.75])/m.sqrt(1+chi**1.5)
        K0=3*z*z.T+m.diag([2,2 if chi else 1])
        G0=-K0/15
        if not chi:G0[1,1]=m.mpf(-3)/5
        err=max(m.norm(K-K0,m.inf),m.norm(G-G0,m.inf))
        print('max error',m.nstr(err,8))
        assert err<.003
        if chi:assert max(max(R),max(map(abs,F)),abs(sum(t*t for t in q)-1),max(abs(a-b) for a,b in zip(W,v)))<.01
check(0,0,1,'1.01')
for A,B,chi in [(0,0,1),(0,0,4),(0,4,0)]:
    for y in [10**5,10**8]:check(A,B,chi,y)

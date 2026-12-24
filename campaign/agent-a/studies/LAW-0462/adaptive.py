"""Extended action. Solve on the positive branch connected to the free cycle."""
from stage import init,forces,K,L,D,out,pi,np
from scipy.optimize import brentq
def run(alpha,g,I,A=0,N=6):
    q=np.r_[init(alpha),np.zeros(4)]
    p=np.zeros(8)
    M=np.diag([1.]*4+[I/4]*4)
    H=np.stack([np.r_[K(u[:4]),.5*L(u[4:])] for u in np.eye(8)])
    def W(q):return forces(q[:4],q[4:])[2]
    def grad(q):
        b,f,_=forces(q[:4],q[4:])
        return H@q+g*np.r_[b,-f]
    def step(h):
        f=(h-.5)+A*(h-.5)**2
        v=np.linalg.solve(M+h*f*H/2,p-h*grad(q)/2)
        z=q+h*v
        E=v@M@v/2+q@H@z/2+g*(W(q)+W(z))/2-2*A*(h-.5)*h*h*(v@H@v)/4
        P=p-h*(grad(q)+grad(z))/2
        return E,z,P
    E0=step(.5)[0]
    times=[]
    for i in range(N):
        h=brentq(lambda x:step(x)[0]-E0,.4,.6,xtol=2e-15)
        E,q,p=step(h)
        times.append(h)
        assert abs(E-E0)<2e-12
        assert abs(sum(p[4:])-p[:4]@D(q[:4]))<2e-12
    return sum(p[4:]),np.array(times),np.linalg.norm(q[:4]-init(alpha))
for I in [1,4]:
    for A in [0,.5]:
        for a in [pi/8,-pi/8,pi/16,0]:
            for g in [0.,.01,.001,1e-5]:
                P,t,r=run(a,g,I,A)
                if g==0:
                    assert r<1e-12 and max(abs(t-.5))<1e-13
                elif g==1e-5:
                    assert abs(P/g-9/16*np.sin(4*a))<.0001
                if g and a==pi/8:out('I A lambda impulse/lambda duration steps',I,A,g,P/g,t.sum(),*t)
out('64 six-step runs. step energy and canonical charge discrepancies below 2e-12')

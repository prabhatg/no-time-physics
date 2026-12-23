"""Compare a driven first-order system against independent curvature and exchange."""
import numpy as np
rng=np.random.default_rng(44711)
I=np.eye(3)
def tf(a):return a-np.trace(a)*I/3
def sym(a):return (a+a.T)/2
def outer(a,b):return np.outer(a,b)
def colon(a,b):return np.sum(a*b)
# choose 4 pi G = 1; g=-1
for i in range(256):
    k=rng.normal(size=3)
    k*=rng.uniform(.5,2)/np.linalg.norm(k)
    w=np.linalg.norm(k)*rng.choice([.3,.8,1.2,1.7])
    den=k@k-w*w
    H=1j*np.cross(k,I).T
    def C(X):return sym(H@X)
    def D(j):return tf(sym(1j*outer(k,j)))
    def stress():
        S=sym(rng.normal(size=(3,3)))
        j=S@k/w
        return S,j,k@j/w
    S,j,r=stress()
    Q,l,t=stress()
    # Solve in redundant 9+9 Cartesian components, equations impose STF.
    def dyn(q):
        E,B=q.reshape(2,3,3)
        return np.stack([-1j*w*E-C(B),-1j*w*B+C(E)]).flatten()
    A=np.column_stack([dyn(z) for z in np.eye(18)])
    E,B=np.linalg.solve(A,np.stack([-D(j),2*C(S)]).flatten()).reshape(2,3,3)
    R=E-2*tf(S)+I*(r+np.trace(S))/3
    direct=((r+np.trace(S))*outer(k,k)-2*w*(outer(k,j)+outer(j,k))+w*w*(2*S+I*(r-np.trace(S))))/den
    kernel=2*(r*t-2*j@l+colon(S,Q))-(np.trace(S)-r)*(np.trace(Q)-t)
    # R=omega² h_spatial / 2 in temporal gauge.
    checks=[E@k-2*k*r/3,1j*B@k+H@j,R-direct,colon(R,Q)*den/w**2-kernel]
    assert max(np.max(np.abs(x)) for x in checks)<1e-9
print('256 conserved source pairs, constraints, tides and exchange pass at 1e-9')
# Quadratic store with canonical matter oscillator. Center a single shear mode.
from scipy.integrate import solve_ivp
for k in [1.,2.]:
    for local in [False,True]:
        c=.2*(k if local else 1.)
        def ode(t,v):
            x,y,p,q=v
            return p,q,-k*k*x+c*y,-k*k*y+c*x
        sol=solve_ivp(ode,[0,100],[0,1,0,0],method='DOP853',rtol=1e-12,atol=1e-13)
        x,y,p,q=sol.y
        energy=(p*p+q*q+k*k*(x*x+y*y))/2-c*x*y
        a,b=[np.cos(np.sqrt(k*k+g)*sol.t) for g in [-c,c]]
        assert sol.success and np.ptp(energy)<1e-9 and np.max(abs(x-(a-b)/2))<1e-9
print('four coupled traces agree with normal modes and conserve energy below 1e-9')

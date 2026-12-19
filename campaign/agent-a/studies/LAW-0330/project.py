"""Exploratory group projection, independent physical scale, and thermal check."""
from sprinkle import *
from scipy.constants import hbar,G,c
from field import Field,B,P,F,links,shape,results

def project(A):
    # bring every oriented edge to the frame of edge 0
    def rot(i):
        z=2*pi*i/3
        return np.array([[1,0,0],[0,np.cos(z),-np.sin(z)],[0,np.sin(z),np.cos(z)]])
    # reflection about radial axis at angle pi/3 interchanges 0 and 1
    H=rot(.5)@np.diag([1.,1.,-1.])@rot(-.5)
    b=sum(rot(-i)@a@rot(i) for i,a in enumerate(A))/3
    b=(b+H@eta@b.T@eta@H)/2
    b=(b+eta@b@eta)/2
    return np.stack([rot(i)@b@rot(-i) for i in range(3)])
def heat():
    # 4D flat thermal continuum. Evaluate the two-point energy by
    # differentiating the thermal image sum at equal times.
    # rho = (pi^2+grad^2)/2 - xi laplacian(:phi^2:).
    import sympy as sp
    r,t,T=sp.symbols('r t T',positive=True)
    w=T/(4*sp.pi*r)*sp.sinh(2*sp.pi*T*r)/(sp.cosh(2*sp.pi*T*r)-sp.cosh(2*sp.pi*T*t))
    def lap(x):return x.diff(r,2)+2*x.diff(r)/r
    def single(W):
        v=W.subs(t,0)
        e0=(W.diff(t,2).subs(t,0)**2+v.diff(r,2)**2+2*(v.diff(r)/r)**2)/2
        e1=-2*lap(v.diff(r)**2);e2=2*lap(lap(v*v))
        return sp.lambdify((T,r),[e0,e1,e2],'numpy')
    vac=single(1/(4*sp.pi**2*(r*r-t*t)));thermal=single(w)
    for b in (0,.1,.3,1.):
        a,d,e=(vac if b==0 else thermal)(b,1)
        y=a+d/3+e/9
        if b==0:assert abs(a-y)<1e-12
        print('Tr energy pair minimal reflected difference',b,a,y,y-a)
    for beta in [None,10.,4.]:
        f=Field(128,beta=beta)
        pts=shape(8,'eq')
        assert abs(results(f,pts,0)[1][0]-results(f,pts,1/3)[1][0])<1e-18
        W=f.cov(pts[1]);lapF=sum(np.outer(q,q) for q in np.eye(8)[1:7])-6*F
        # one specified lattice representative for energy
        def energy(xi):
            A=(P+B)/2-xi*lapF
            return 2*np.trace(A@W@A@W.T)
        print('lattice beta and energy',beta,energy(0),energy(1/3))
if __name__=='__main__':
    for n in (1500,3000):
        z=np.loadtxt('sprinkle%d.dat'%n)[:,3:].reshape(8,2,3,3,3)
        for label,raw in zip(['ref','SJ'],z.transpose(1,0,2,3,4)):
            print('project',n,label)
            Y=np.stack([project(a) for a in raw]);report(Y)
            # two independent species commute. Treat source-free Maxwell via dual scalar.
            q=np.mean([2*np.trace(a[0]@eta@a[0].T@eta) for a in raw])
            print('first pair before and after Maxwell copy, equal fields',q,2*q)
    l2=hbar*G/c**3
    L=1e-6
    v=8*pi*l2*.5/(4*pi*pi)
    print('SI minimal connected C2 C3 at one micron',384*v**2/L**8,6144*v**3/L**12)
    heat()

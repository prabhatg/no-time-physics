"""Direct eight-complex-field test of a spectral repair. No eigenvalue formulas in V."""
import numpy as np
from breaking import lam,diff

def V(q,w,mu,k=.75,lift=0.):
    z=(q[:6]+1j*q[6:12])/np.sqrt(2)
    t,x=z[:3],z[3:]
    U=complex(*q[12:14])/np.sqrt(6)
    A=complex(*q[14:])/np.sqrt(2)
    y=1+2*U.real
    r=np.vdot(z,z).real
    K=-3*np.log(y)-k*abs(U)**4+r/y+(1+lift*abs(U)**2)*abs(A)**2
    W=w+sum(lam*x*np.sinh(t))+.5*mu*w*A*A
    G=np.eye(8,dtype=complex)/y
    G[6,6]=(3+2*r/y)/y**2-4*k*abs(U)**2+lift*abs(A)**2
    G[:6,6]=-z/y**2
    G[7,6]=lift*U.conjugate()*A
    G[7,7]=1+lift*abs(U)**2
    G[6,:]=G[:,6].conj()
    d=np.r_[x*lam*np.cosh(t),lam*np.sinh(t),0,mu*w*A]+W*np.r_[z.conj()/y,
        -(3+r/y)/y-2*k*abs(U)**2*U.conjugate()+lift*U.conjugate()*abs(A)**2,
        (1+lift*abs(U)**2)*A.conjugate()]
    return np.exp(K)*((d@np.linalg.solve(G,d.conj())).real-3*abs(W)**2)
for w in (1,10):
    for mu,l in ((0,0),(.01,0),(.1,0),(1,0),(0,.001),(0,-.001)):
        f=lambda q:V(q,w,mu,.75,l)
        r,t=[diff(f,h,16) for h in (.002,.001)]
        ev=((4*t-r)/3)[17:]
        scalar=np.r_[np.repeat(lam**2,4),w*w*np.array([1.,1.,(1-mu)**2-l,(1+mu)**2-l])]
        fermion=np.r_[np.repeat(lam**2,4),w*w*np.array([1.,1.,1.,1.,mu**2,mu**2])]
        s=[sum((scalar/w**2)**n)-sum((fermion/w**2)**n) for n in [1,2]]
        num=[sum((ev/w**2)**n)-sum((fermion/w**2)**n) for n in [1,2]]
        err=max(abs(ev-np.sort(scalar)))
        print('w mu Kmix eigenvalue_error exact_sums numerical_sums',w,mu,l,err,s,num)
        assert err<.001
        if not mu and not l:
            assert max(abs(np.array(s)))<1.e-9
            assert np.array_equal(np.sort(scalar),np.sort(fermion)[2:])

# Use the Schur complement directly at the protected point for a precision check.
# No matrix diagonalization needed. tr(H^2) is the Frobenius norm squared.
import mpmath as mp
mp.mp.dps=80
masses=[mp.mpf(str(x)) for x in lam]
def mpV(q,w):
    z=[(q[i]+mp.j*q[i+6])/mp.sqrt(2) for i in range(6)]
    U=(q[12]+mp.j*q[13])/mp.sqrt(6)
    A=(q[14]+mp.j*q[15])/mp.sqrt(2)
    y=1+2*U.real
    r=sum(abs(x)**2 for x in z)
    K=-3*mp.log(y)-mp.mpf('.75')*abs(U)**4+r/y+abs(A)**2
    W=w+sum(l*z[i+3]*mp.sinh(z[i]) for i,l in enumerate(masses))
    f=[l*z[i+3]*mp.cosh(z[i]) for i,l in enumerate(masses)]+[l*mp.sinh(z[i]) for i,l in enumerate(masses)]
    f=[a+W*b.conjugate()/y for a,b in zip(f,z)]
    d=W*(-(3+r/y)/y-mp.mpf('1.5')*abs(U)**2*U.conjugate())+sum(a*b for a,b in zip(f,z))/y
    return mp.exp(K)*(y*sum(abs(x)**2 for x in f)+abs(d)**2/((3+r/y)/y**2-3*abs(U)**2)+(abs(A)**2-3)*abs(W)**2)
for w in (1,10,2435000000):
    h=mp.mpf('1e-17')
    M=mp.matrix(16)
    for i in range(16):
        for j in range(i+1):
            def f(s,t):
                q=[mp.mpf(0)]*16
                q[i]+=s*h;q[j]+=t*h
                return mpV(q,w)
            M[i,j]=M[j,i]=(f(1,1)+f(-1,-1)-f(-1,1)-f(1,-1))/(4*h*h*w*w)
    res=[sum((M**n)[i,i] for i in range(16))-4*sum((x/w)**(2*n) for x in masses)-4 for n in (1,2)]
    print('80-digit Schur test',w,[mp.nstr(x,10) for x in res])
    assert max(abs(x) for x in res)<mp.mpf('1e-9')

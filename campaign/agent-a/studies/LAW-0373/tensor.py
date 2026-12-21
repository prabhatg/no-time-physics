"""Independent polarization sum for a Yukawa decay in M=1 units."""
import numpy as np
from numpy.polynomial.legendre import leggauss
I=np.eye(4)
T=np.diag([1.,1.,-1.,-1.])
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
gamma=np.array([np.kron([[0,1],[-1,0]],s) for s in pauli])
def sl(x):return T*x[0]-np.einsum('i,iab->ab',x[1:],gamma)
def sq(x):return x[0]**2-x[1:]@x[1:]
def trace(p,q,A,m):
    return np.trace((sl(p)+m*I)@A@(sl(q)-m*I)@T@A.conj().T@T).real/2
def vertex(e,a,b):
    return np.einsum('ij,j,iab->ab',e,(a[1:]+b[1:])/2,gamma)
def physical(w,f,m,angle):
    s=w*f
    t=w-s
    E=(1-t)/2
    Z=E-s/w
    p=np.array([E,np.sqrt(E*E-m*m-Z*Z),0.,Z])
    k=np.array([w/2,0.,0.,w/2])
    P=np.array([1.,0.,0.,0.])
    q=P-p-k
    r,h=p+k,q+k
    assert abs(sq(p)-m*m)+abs(sq(q)-m*m)<1e-13
    assert abs(sq(r)-m*m-s)+abs(sq(h)-m*m-t)<1e-13
    a=np.array([np.cos(angle),np.sin(angle),0])
    b=np.array([-a[1],a[0],0])
    total=0.
    for e in [(np.outer(a,a)-np.outer(b,b))/np.sqrt(2),
              (np.outer(a,b)+np.outer(b,a))/np.sqrt(2)]:
        assert abs(np.trace(e))+abs(np.sum(e*e)-1)<1e-13
        assert np.linalg.norm(e@k[1:])<1e-13
        assert abs(P[1:]@e@(p[1:]+q[1:]))<1e-13
        A=vertex(e,p,r)@(sl(r)+m*I)/(sq(r)-m*m)
        A+=(-sl(h)+m*I)@vertex(e,-h,-q)/(sq(h)-m*m)
        total+=trace(p,q,A,m)
    return total

def barman(w,f,m):
    # Eq B.35 with parent mass one, stripped coupling, spin sum divided by two.
    E,K=(1-w*(1-f))/2,w/2
    a=(1-2*E)*(1-2*K)*(2*(E+K)-1)-4*K*K*m*m
    b=K*K*(1-2*E)**2*(1-2*(E+K))**2
    c=4*m*m*(4*E*E+12*E*K+3*K*K-4*(E+K)-8*E*K*(E+K)+1)
    c-=(1-2*E)*(2*K*K-2*K+1)*(1-2*(E+K))
    c+=16*K*K*m**4
    return a*c/(2*b)
def coeffs(w,m):
    b=2*(1-4*m*m)/w**2
    u=1-w
    return np.array([b*m**4,-(2*b*u+1)*m*m,b*u*u+u,0,0])
def expected(w,f,m):
    z=f*(1-f)
    Y=z*(1-w)-m*m
    return (2*(1-4*m*m)*Y**2+w*w*z*Y)/(w*z)**2
rows=0
for w in (.2,.5,.8):
    for m in (0.,.01,.08):
        for f in (.04,.2,.4,.5,.8,.96):
            pred=expected(w,f,m)
            for angle in (0.,.37):
                y=physical(w,f,m,angle)
                assert abs(y/pred-1)<1e-10 and abs(y/barman(w,f,m)-1)<1e-10
                rows+=1
        print('w mass density at s=t',w,m,'%.10f'%physical(w,.5,m,0.))
    nodes,weights=leggauss(12)
    # Integrate ds at fixed w, ds=w df. E_k=w/2.
    rate=sum(v*physical(w,(x+1)/2,0.,.24) for x,v in zip(nodes,weights))*w/2
    X=w/2
    B36=(1-2*X)*(2*(X-1)*X+1)/X
    print('energy spectrum d/dw',w,'%.10f'%rate)
    assert abs(rate/B36-1)<1e-10
w=.5
for m in (0.,.01,.08):
    f=np.array([.04,.11,.2,.32,.5])
    z=f*(1-f)
    ys=np.array([physical(w,h,m,.37) for h in f])*z**2
    a=np.linalg.solve(np.vander(z,5,increasing=True),ys)
    assert max(abs(a-coeffs(w,m)))<1e-9
    print('mass C0 C1 C2 C3 C4',m,*['%.12g'%x for x in coeffs(w,m)])
print(rows,'polarization sums passed both formulae')

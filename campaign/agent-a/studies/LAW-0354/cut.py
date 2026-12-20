"""Angular pair cuts, spinor check, and exploratory dispersive integral."""
from math import pi,sqrt,sin,cos,log,fsum
from fractions import Fraction
import numpy as np
from numpy.polynomial.legendre import leggauss

eta=np.diag([1.,-1.,-1.,-1.])
sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
alpha=[np.eye(4)]+[np.kron(sigma[0],s) for s in sigma]
outer=np.multiply.outer
def project(q,s):
    P=outer(q,q)/s-eta
    B=outer(P,P)/3
    A=(np.einsum('ac,bd->abcd',P,P)+np.einsum('ad,bc->abcd',P,P))/2-B
    return P,A,B

def direct(p,r,m,xi):
    q=p+r
    s=q@eta@q
    def spin(k):
        a=sqrt(k[0]+m)*np.eye(2)
        b=np.einsum('a,aij->ij',k[1:],sigma)/sqrt(k[0]+m)
        return a,b
    u=np.vstack(spin(p))
    v=np.vstack(spin(r)[::-1])
    j=np.array([u.conj().T @ g @ v for g in alpha]).reshape(4,4)
    f=(np.einsum('am,b->abm',j,p-r)+np.einsum('bm,a->abm',j,p-r))/4
    t=-(outer(p,r)+outer(r,p))+s*eta/2+2*xi*(outer(q,q)-s*eta)
    def norm(x):return np.max(abs(x))
    for a in (t,j,f,p-r):
        assert norm(np.tensordot(q@eta,a,axes=1))<3e-12
    return (outer(t,t)/2,np.einsum('abm,cdm->abcd',f,f.conj()).real,
            outer(p-r,p-r),np.einsum('am,bm->ab',j,j.conj()).real)

def angular(s,m,xi,b):
    g=1/sqrt(1-b*b)
    boost=np.eye(4)
    boost[0,0]=boost[3,3]=g
    boost[0,3]=boost[3,0]=g*b
    e=sqrt(s)/2
    beta=sqrt(1-4*m*m/s)
    total=[np.zeros(shape) for shape in ((4,)*4,(4,)*4,(4,4),(4,4))]
    for z,w in zip(*leggauss(5)):
        for h in range(12):
            phi=2*pi*h/12
            x=sqrt(1-z*z)
            k=e*beta*np.array([x*cos(phi),x*sin(phi),z])
            pair=direct(boost@np.r_[e,k],boost@np.r_[e,-k],m,xi)
            for a,v in zip(total,pair):a+=w*beta*v/(32*pi**2)*(2*pi/12)
    P,A,B=project(boost@np.r_[2*e,0.,0.,0.],s)
    pred=(s**2*(A*beta**5/480+B*beta*(1-6*xi+2*m*m/s)**2/48)/pi,
          (A*s**2*beta**3*(5-2*beta**2)/240+B*m*m*s*beta**3/12)/pi,
          P*s*beta**3/(24*pi),P*s*beta*(3-beta**2)/(12*pi))
    for a,v in zip(total,pred):
        assert np.max(abs(a-v))<2e-11*np.max(abs(v))
    if xi==1/6 and b==0:
        # In COM extract A and B using rest-frame projector contractions.
        def D(t,j):
            return 12*(np.sum(A*t)/5+np.sum(B*t))-s*np.sum(P*j)/3
        d=D(4*total[0],2*total[2])
        sign=beta*(15-35*beta**2+21*beta**4)
        assert abs(60*pi*d/s**2-sign)<2e-12 and abs(d+D(total[1],total[3]))<2e-12
        print("COM m, residual x60pi/s^2",m,"%.9f"%sign)

def coefficients(n):
    b=[Fraction(1)]
    for j in range(1,n+1):
        b.append(b[-1]*Fraction(2*j-3,2*j))
    return [b[j]-(7*b[j-1] if j else 0)+(21*b[j-2] if j>=2 else 0) for j in range(n+1)]

def masses(k,w,seam):
    n=len(k)
    D=np.roll(np.eye(n),-1,axis=0)-np.eye(n)
    D[-1,0]=seam
    A=np.sqrt(k)[:,None]*D/np.sqrt(w)
    a=np.linalg.eigvalsh(A.T@A)
    if seam==1:
        assert abs(a[0])<1e-12
        a[0]=0.
    return a

def response(k,w,label):
    n=len(k)
    a=np.r_[masses(k,w,-1),masses(k,w,1)]
    signs=np.r_[np.ones(n),-np.ones(n)]
    U=4*max(a)
    u=4*a/U
    rho=fsum(h*x*x*log(x) for h,x in zip(signs,a) if x>0)/(16*pi**2)
    c=coefficients(90)
    M=[fsum(signs*u**j) for j in range(len(c))]
    assert all(abs(x)<1e-13 for x in M[:n])
    assert all(x*(-1)**(n+1)>0 for x in M[n:])
    assert all(-11<=x<0 for x in c[3:])
    # Rescale s to U. Integrate to S=2U with a threshold-resolving change of variable.
    def core(order):
        x,g=leggauss(order)
        l=(x+1)*pi/4
        ans=0
        points=sorted(set([0.,*u,2.]))
        for lo,hi in zip(points,points[1:]):
            s=lo+(hi-lo)*np.sin(l)**2
            r=u[:,None]/s
            r=np.minimum(1.,r)
            f=np.sqrt(1-r)*(1-7*r+21*r*r)
            ans+=np.sum(g*pi/4*(hi-lo)*np.sin(2*l)*s*(signs@f))
        return ans*U**2/(60*pi)
    tail=U**2/(60*pi)*fsum(float(c[j])*M[j]*2.**(2-j)/(j-2) for j in range(n,len(c)))
    bound=lambda j:22*n*(2*U)**2/(60*pi)*2.**(-j)/((j-2)*.5)
    assert abs(tail)<=bound(n) and tail*(-1)**n>0
    assert bound(len(c))<1e-16
    values=[-(core(h)+tail)/(104*pi) for h in (64,128)]
    assert all(abs(v/rho-1)<1e-7 for v in values)
    print(n,label,*("%.9g"%x for x in [rho,values[-1],tail,bound(n)]))

if __name__=="__main__":
    for m in (0.,.35,.8,.99):
        for xi in (1/6,0.,-.13):
            for b in (0.,.6):angular(4.,m,xi,b)
    print('24 angular tests passed, 4 tensors each')
    print('n weights rho_log rho_cut tail_integral absolute_bound')
    for n in (3,4,5,8):
        response(np.ones(n),np.ones(n),"uniform")
        z=np.arange(n)+1
        response(1+.25*np.sin(z),1+.2*np.cos(z),"varied")

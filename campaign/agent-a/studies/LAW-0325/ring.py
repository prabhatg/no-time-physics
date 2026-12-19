import numpy as np,sys
from scipy.linalg import eigh,eigvalsh
from scipy.special import xlogy
from math import pi
def fmt(*a):return ' '.join('%.9g'%x for x in a)
def save(name,A):
    if '--write' in sys.argv:np.savetxt(name,A,fmt='%.15g')
    assert np.allclose(A,np.loadtxt(name),atol=3e-9,rtol=3e-8)
def mesh(y,A):
    x=y.copy();k=4*pi
    for _ in range(15):
        x-=(x+A*np.sin(k*x)/k-y)/(1+A*np.cos(k*x))
    assert np.max(abs(x+A*np.sin(k*x)/k-y))<1e-12
    return x,1+A*np.cos(k*x)
def vacuum(n,A):
    i=np.arange(n);j=(i+1)%n
    x,N=mesh((i+1.)/n,A)
    s=mesh((i+.5)/n,A)[0]
    T=-.5*n*N;T[-1]*=-1
    H=np.zeros((n,n));H[i,j]=T;H+=H.T.copy()
    e,U=eigh(H,driver='evd');Q=U[:,:n//2]
    C=Q@Q.T;c=-2*T*C[i,j]
    assert min(c)>0 and abs(c.sum()+e[:n//2].sum())<1e-8
    p=eigvalsh(C[:n//2,:n//2]).clip(0,1)
    S=-(xlogy(p,p)+xlogy(1-p,1-p)).sum()
    bulk=-n*N.sum()/pi
    E=-c.sum()-bulk
    # static integral 2πk² convention here uses k as angular frequency
    d=-(4*pi)**2*(1/np.sqrt(1-A*A)-1)/(24*pi)
    angle=.2*np.cos(2*pi*s)
    W=c@(2*np.sin((angle-angle[j])/2)**2)
    def dens(b):
        b=(b-1)%n
        return [(p%n,q%n,T[z%n]*w*N[b]*n/4) for z,w in [(b-1,1),(b,2),(b+1,1)] for p,q in [(z,z+1),(z+1,z)]]
    def stress(k):
        return -sum(a*b*C[i,l]*C[j,h] for i,j,a in dens(0) for h,l,b in dens(n//k))*4*np.sin(pi/k)**4/pi**2
    return [n,A,S,e[n//2]/pi,bulk/n,E,d,E+pi/6-d,W/(.04*pi),stress(2),stress(4),np.sum(1/c)/pi,c.sum(),np.max(abs(c*pi/n/N-1))]
if __name__=='__main__':
    B=[]
    for n in (64,128,256,512,1024):
        f=vacuum(n,0);B.append(f)
        print('flat n,S,gap,bulk/n,E,d,residual,k,c2,c4,L,sharp,max calibration error',fmt(f[0],*f[2:]),flush=True)
        for A in [.2,.4,.6]:
            p,q=vacuum(n,A),vacuum(n,-A);B.extend([p,q])
            print('paired A c entropy, gap error, E residual, work, stress, ruler max errors',fmt(A,3*(p[2]-q[2])/np.log((1+A)/(1-A)),*[max(abs(p[j]-t),abs(q[j]-t)) for j,t in [(3,1),(7,0),(8,1),(9,1),(10,1),(11,1)]]))
    B=np.array(B);save('corrected.dat',B)
    print('flat c last3',fmt(3*np.polyfit(np.log(B[::7,0][-3:]),B[::7,2][-3:],1)[0]))

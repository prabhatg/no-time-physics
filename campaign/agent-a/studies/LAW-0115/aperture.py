from challenge import displacements
from source import *
from scipy.optimize import brentq
from fractions import Fraction
def criterion(eta,n):return eta*(3-eta)**2-4*(1-eta)**2*(2*n+1)**2
def spectrum(eta,n,u):
    t=exp(-4*u*(1-eta)*(2*n+1))
    z=2*u*sqrt(eta)*(3-eta)
    return np.sort([1+s*t*t+2*v*t*(cos(z) if s==1 else sin(z)) for v,s in product([-1,1],repeat=2)])/4
def limits():
    f,w=table('threshold','occupation lower upper fixedStrength')
    for n in (0.,.1,.25,.5,1.):
        lo=int(brentq(lambda x: criterion(x,n),0,1)*1e6)
        assert criterion(Fraction(lo,10**6),Fraction(str(n)))<=0 and criterion(Fraction(lo+1,10**6),Fraction(str(n)))>0
        fixed=brentq(lambda x:sin(pi/4*sqrt(x)*(3-x))-np.sinh(pi/2*(1-x)*(2*n+1)),0,1)
        print('threshold',n,lo,fixed)
        w(n,lo/1e6,(lo+1)/1e6,fixed)
    f.close()
    worst=0
    for eta,n,u in product(np.linspace(0,1,129),(0.,.1,.25,.5,1.),(.00001,.01,.1,pi/8,.6,1.,2.,3.)):
        M=displacements(4,eta,n,sqrt(u))[0]
        eigen=np.linalg.eigvalsh(M.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))
        worst=max(worst,max(abs(eigen-spectrum(eta,n,u))))
        assert min(eigen)>-1e-10 or criterion(eta,n)>0
    assert worst<1e-10
    print('5160 full partial-transpose spectra worst',worst)
@lru_cache(None)
def quad(n):
    return np.polynomial.legendre.leggauss(n)
@lru_cache(None)
def normalization(name,q):
    t,b,_=response(name,.4,64)
    return (1-q)*t+q*b
def fraction(angle,name,q,axis,n):
    # Cap integrated in local coordinates, using a transverse projector.
    z,w=quad(n)
    d=1-cos(angle*pi/180)
    z=np.repeat(1-d*(z+1)/2,2*n)
    phi=np.tile(np.arange(2*n)*pi/n,n)
    r=sqrt(1-z*z)
    v=np.array([r*cos(phi),r*sin(phi),z]).T
    if axis=='x':v=v[:,[2,0,1]]
    e,m,h=arms(name)
    P=np.eye(3)[None,:,:]-v[:,:,None]*v[:,None,:]
    full=(F(.4*v@e.T)*(m*h))@(e[:,:,None]*e[:,None,:]).reshape(-1,9)
    proj=P@full.reshape(-1,3,3)@P
    trace=np.trace(proj,axis1=1,axis2=2)
    tt=proj-trace[:,None,None]*P/2
    rate=(1-q)*2*np.sum(tt*tt,axis=(1,2))+q*trace*trace
    return np.repeat(w,2*n)@rate*d/(8*n)/normalization(name,q)
def run():
    limits()
    f,w=table('caps','case q axis degrees fraction change possible vacuumEigen')
    g,u=table('cone','case q axis anyStrength fixedStrength')
    for name,q,axis in product(['shear','three','thirteen'],[0.,1e-5],['x','z']):
        for a in (5,15,30,45,60,75,90):
            t=fraction(a,name,q,axis,40)
            y=fraction(a,name,q,axis,24)
            w(name,q,axis,a,t,abs(t-y),int(criterion(t,0)>0),min(spectrum(t,0,pi/8)))
            assert abs(t-y)<2e-7 and (a!=90 or abs(t-.5)<2e-7)
        def root(eta):return brentq(lambda angle:fraction(angle,name,q,axis,32)-eta,0,90)
        u(name,q,axis,root(brentq(lambda x:criterion(x,0),0,1)),root(float(data('threshold')[0]['fixedStrength'])))
    f.close();g.close()
if __name__=='__main__':run()

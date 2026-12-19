from charge import *
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import roots_legendre
from flint import arb,arb_mat,ctx
ctx.prec=150
def continuum(L=.5):
    # Half-side L=.5. Normalized continuum population of the same plane-fit stencil.
    h=.065
    def w(x):return np.exp(-2*(x/h)**2)
    norm=2*quad(lambda x:w(x)*x*x,0,h)[0]
    t,U=roots_legendre(80);q=h*t
    y=h*U*q*w(q)/norm
    d=np.array([.16,.22,.28,.16*(1+40*.08**2)])
    ref=np.array([-y@np.log(r+q[:,None]-q)@y/(4*pi) for r in d])
    total=np.zeros(4)
    for i in range(1,4097):
        a=(i-.5)*pi
        b=brentq(lambda x:np.cos(x)-np.sin(x)/(2*x),a-1.,a)
        for x,weight in [(i*pi,1.),(b,1-2*np.cos(b)**2)]:
            Fourier=2*quad(lambda t:w(t)*t,0,h,weight='sin',wvar=x/L,epsabs=1e-14)[0]/norm
            total+=np.cos(x*d/L)*Fourier**2/(8*x*weight)
        if i in (128,512,2048,4096):
            X=total/ref
            mul=((1+3*.256)/(1+.256))**2
            print('diamond modes ratios stress anomaly',i,*X,(X[:3]**2).mean(),(mul*X[-1]-X[0])/(mul-1))
def measurements(A):
    e=estimates(A)
    return e[[8,1,0]]
def fit(N,y,se,entropy,alt=False,verbose=True):
    # Rows with an explicit constant for S. Parameter zero is c-infinity.
    a=np.log(N)/6 if entropy else np.ones(len(N))
    b=1/np.log(N) if alt else 1/np.sqrt(N)
    X=np.c_[a,b,np.ones(len(N))] if entropy else np.c_[a,b]
    Z=X/se[:,None];v=y/se
    V=np.linalg.inv(Z.T@Z);coef=V@Z.T@v
    fix=np.linalg.lstsq(Z[:,1:],v-Z[:,0],rcond=None)[0]
    cost=lambda u:np.linalg.norm(Z@u-v)**2+2*len(u)
    if verbose:
        print('nmin logarithmic c se fixedAIC freeAIC slope',N[0],int(alt),coef[0],np.sqrt(V[0,0]),cost(np.r_[1,fix])-2,cost(coef),coef[1])
    if not alt and len(N)==4:
        # Ball arithmetic conditional on decimal input summaries, not on physical sampling
        build=lambda y:arb(str(y))
        L=[arb(int(n)).log() for n in N]
        H=arb_mat([[((l/6) if entropy else arb(1))/build(s),1/(arb(int(n)).sqrt()*build(s))]+([1/build(s)] if entropy else []) for l,n,s in zip(L,N,se)])
        J=arb_mat([[build(x)/build(s)] for x,s in zip(y,se)])
        W=(H.transpose()*H).inv()
        c=(W*H.transpose()*J)[0,0]
        assert abs(float(c)-coef[0])<1e-7
        print('conditional arithmetic c interval',c.str(15),W[0,0].sqrt().str(15))
    return coef[0]
def main():
    for L in (.5,1.,2.,4.):
        print("half width",L)
        continuum(L)
    N=np.array([1200,2400,4800,9600])
    v=[];s=[]
    for n in N:
        Y=np.loadtxt('charge%d.dat'%n)
        z=measurements(Y)
        sd=np.std([measurements(np.delete(Y,i,0)) for i in range(len(Y))],0)*np.sqrt(len(Y)-1)
        print('n stress anomaly S then SE',n,*z,*sd)
        v.append(z);s.append(sd)
    for i,(y,sig) in enumerate(zip(np.array(v).T,np.array(s).T)):
        print('channel',i)
        fit(N,y,sig,i==2)
        fit(N,y,sig,i==2,True)
        fit(N[1:],y[1:],sig[1:],i==2)
        if i==2:print('effective interval slopes',*(6*np.diff(y)/np.log(2)))
    # Independent entropy estimate from disjoint first half, stress from second half.
    A=np.loadtxt('charge1200.dat');B=np.loadtxt('charge9600.dat')
    print('split entropy/SE stress',6*(B[:4,0].mean()-A[:4,0].mean())/np.log(8),6*np.hypot(sem(A[:4,0]),sem(B[:4,0]))/np.log(8),measurements(B[4:])[0])
if __name__=='__main__':main()

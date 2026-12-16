import numpy as np, ctypes as c, sys, math
from scipy.special import beta, digamma
from scipy.optimize import brentq
from scipy.special import roots_legendre
rng=np.random.Generator(np.random.PCG64(223067))
lib=c.CDLL(sys.argv[1])
lib.count.argtypes=[c.c_void_p,c.c_int]
lib.count.restype=c.c_int
lib.propagate.argtypes=[c.c_void_p,c.c_int,c.c_void_p,c.c_void_p]
lib.propagate.restype=None
def draw(q,t):
    n=rng.poisson(q*4*math.pi*t/3)
    age=rng.random(n)*t
    v=np.expm1(np.sort(age[rng.random(n)<(-np.expm1(-age))**3]))
    z=rng.random(len(v))*2-1
    phi=rng.random(len(v))*2*np.pi
    r=v*np.cbrt(rng.random(len(v)))
    a=r*np.sqrt(1-z*z)
    return np.column_stack((v,a*np.cos(phi),a*np.sin(phi),r*z))
def moments(q,n=160):
    # Use S=12*sqrt(24/(πq))*x², x in [0,1], and a beta expansion.
    x,weights=roots_legendre(n)
    x=(x+1)/2
    b=16*math.sqrt(24/(math.pi*q))
    S=b*x*x
    u=S/(4+S)
    W=np.exp(-2*np.arcsinh(np.sqrt(S)/2))
    wt=math.pi*np.exp(4*math.pi*q/3*(np.log1p(-u)+u))*weights*b*x
    k=np.arange(n*2)
    B=beta(k+1,1.5)*np.cumprod(np.r_[1.,(k[1:]-1.5)/k[1:]])
    t=k[:,None]
    z=2*W*W**(2*t)*B[:,None]
    f=z.sum(0)
    logf=(z*(digamma(t+2.5)-digamma(t+1)-np.log(W))).sum(0)
    l=q*(f@wt)
    J=l/(2*math.pi*math.sqrt(6*q))
    mu=(logf@wt)/(f@wt)
    return l,mu/(3*J)
def solve(l):
    q=brentq(lambda q:moments(q)[0]-l,20,5000)
    return q,moments(q)[1]
def audit(x,c,out):
    # Construct the strict relation and count each interval directly.
    y=x[:,None,:]-x
    M=(y[:,:,0]>0)&(y[:,:,0]**2>(y[:,:,1:]**2).sum(2))
    R=M&(M.astype(float)@M==0)
    assert R.sum()==out[8]
    assert (R[-1]&R[:,0]).sum()==out[7]
    angle=(x[:,1,None]*x[:,2]-x[:,2,None]*x[:,1])/2
    h=np.sin(x[:,0])
    for sign in [1,-1]:
        V=R*np.exp(1j*(sign*angle+h[:,None]-h))
        # Neumann recurrence from early source to late receiver
        z=np.zeros(len(x),complex)
        z[-1]=1
        for i in range(len(z)-2,-1,-1):
            z[i]=c*(z[i+1:]@V[i+1:,i])
        g=z[0]/c*np.exp(-1j*(h[-1]-h[0]))
        assert abs(g-out[5]-1j*sign*out[6])<1e-12
print('q,T,trial,N,edges,two,direct,bare,row,model,past,half1,half2,magRe,magIm,rational,p1,p2,p3,p4')
for q,m in [(100,256),(400,64),(1600,8)]:
    l,g=moments(q)
    high=moments(q,320)
    err=max(abs(1-l/high[0]),abs(1-g/high[1]))
    print('oracle q L gain, refinement diff',q,round(l,7),round(g,8),format(err,'.2g'),file=sys.stderr)
    assert err<1e-5
    data=[]
    for _ in range(256):
        a=draw(q,10)
        data.append(lib.count(a.ctypes.data,len(a)))
    print('calibration links',*data,file=sys.stderr)
    C=[1/(math.pi*math.sqrt(6*q)),1/l]
    gain=[1,1,g]
    for lab,d in zip(['full','first','second'],[data,data[:128],data[128:]]):
        K=np.mean(d)
        fit,r=solve(K)
        print(lab,'K, fit, gain',K,round(fit,6),round(r,8),file=sys.stderr)
        C.append(1/K)
        gain.append(r)
    D=gain[3]
    r=1-1/D
    c0=np.array(C+[r*C[2]])
    base=2*math.sqrt(q/6)
    for t in [1,3,6]:
        end=math.expm1(t)
        for i in range(m):
            x=draw(q,t)
            x=x[np.linalg.norm(x[:,1:],axis=1)+x[:,0]<end]
            n=len(x)
            x=np.vstack(([0.]*4,x,[end,0.,0.,0.]))
            out=np.zeros(13)
            lib.propagate(x.ctypes.data,len(x),c0.ctypes.data,out.ctypes.data)
            if t==1 and i<3:audit(x,c0[1],out)
            assert np.hypot(*out[5:7])<out[1]+1e-12
            vals=np.r_[out[0],out[1],out[1:5],out[5:7]]*base*np.r_[gain,g,g]
            c=C[2]
            coeff=[out[9],c*out[7],c*c*out[11],c**3*out[12]]
            extra=[D*(out[2]-r*out[10])]
            for k in range(1,5):
                extra.append(D*out[2]-(D-1)*sum((-1)**j*math.comb(k-1,j)*coeff[j] for j in range(k)))
            vals=np.r_[vals,np.array(extra)*base]
            print(q,t,i,n,int(out[8]),int(out[7]),int(out[9]),*(format(v,'.11g') for v in vals),sep=',')

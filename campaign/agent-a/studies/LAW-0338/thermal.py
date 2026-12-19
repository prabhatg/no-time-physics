"""Real-axis tests, truncated mode rival and a two-level match to three readings."""
import numpy as np
from scipy.integrate import quad
from scipy.special import softmax
from junction import bits,cover
from itertools import product
def modes(b,t):
    n,E,_,arms=cover(0,b)
    A=np.zeros((len(E)+1,n),complex);A[-1,0]=1
    for y,(i,j) in enumerate(E):
        a=next(h for h,x in enumerate(arms) if i in x) if j==n-1 else 0
        A[y,i]=1;A[y,j]=-np.exp(2j*np.pi*t*a/3)
    return np.linalg.svd(A,compute_uv=False)
alt=np.array([(-1)**(3-sum(b)) for b in bits])
for t in (0,1):
    W=np.array([modes(b,t) for b in bits])
    def lz(beta):return -2*np.log(2*np.sinh(beta*W/2)).sum(1)
    def energyvar(beta):return 2*((W/(2*np.sinh(beta*W/2)))**2).sum(1)
    def compact(beta):
        # Two continuous intervals per complex oscillator, volume W each.
        return 2*np.log(2*np.sinh(beta*W/2)/beta).sum(1)
    L=np.array([lz(beta) for beta in (1,2,3)])
    stencil=np.array([1,-2,1])
    cv=stencil@L@alt
    integral=quad(lambda u:u*(energyvar(1+u)+energyvar(3-u))@alt,0,1,epsabs=1e-13)[0]
    assert abs(cv-integral)<1e-8 and abs(cv)>1e-8
    coeffs=np.arange(8)**3/87
    assert abs(stencil@(L+np.outer([1,2,3],coeffs)+np.sin(coeffs))@alt-cv)<1e-10
    variance=sum(c*c*np.sum(1/softmax(row)) for c,row in zip(stencil,L))
    print('twist C integral perTemperature3sigma',t,'%.11g %.11g %.6g'%(cv,integral,9*variance/cv**2))
    for b in [1.,1.5,2.,3.,4.]:
        assert abs((lz(b)+compact(b))@alt)<1e-10
    # Gaussian quadrature on X=exp(-energy) under the compact distribution
    M=np.exp([compact(b) for b in [1,2,3]])/np.prod(W**2,axis=1)
    M=np.vstack([np.ones(8),M])
    def mimic(b):
        out=[]
        for j in range(8):
            m=M[:,j]
            r,q=np.linalg.solve([[m[0],m[1]],[m[1],m[2]]],-m[2:4])
            x,y=np.roots([1,q,r])
            p=(m[1]-y)/(x-y)
            assert 0<y<x and 0<p<1
            out.append(np.log(p*x**b+(1-p)*y**b)+2*sum(np.log(W[j])))
            if b==1:print('cell',j,'p E1 E2 volume','%.10g %.10g %.10g %.10g'%(p,-np.log(x),-np.log(y),np.prod(W[j]**2)))
        return np.array(out)
    for b in [1.,1.5,2.,3.,4.]:
        y=(lz(b)+mimic(b))@alt
        if b in [1.,2.,3.]:assert abs(y)<1e-10
        print('two-level beta residual',b,'%.9g'%y if abs(y)>1e-10 else '<1e-10')
    # finite hidden oscillators in the cell with first switch flipped
    for cut in [4,16,64]:
        err=0.
        for b in np.linspace(1.,3.,81):
            Z=lz(b)+2*np.log1p(-np.exp(-cut*b*W)).sum(1)
            err=max(err,abs((lz(b)+Z[np.arange(8)^4])@alt))
        print('levels grid_max_residual',cut,'%.9g'%err)

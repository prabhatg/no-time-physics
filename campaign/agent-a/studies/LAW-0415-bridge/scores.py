import numpy as np
from numpy.linalg import norm
from data import interp,ckm
from scipy.stats import binom
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri
from math import hypot,log,exp,atan,pi,sqrt
M=513974356.2636227
eps=100*M/2.435e18
mu=interp(M)[0]
V=ckm(mu)
Yd=mu[[1,2,4]]
H=(V*Yd**2)@V.conj().T
K=(V*Yd**-2)@V.conj().T
def close(x,y):assert norm(x-y)<1e-10*max(norm(y),1e-18)
def fmt(*x):return ' '.join('%.7g'%v for v in x)
def score(slope,loop):
    for mean,err in [(-.00148,hypot(.00014,.00031)),(-.005,hypot(.0004,.0008))]:
        scale=1e13/hypot(1.1,.2)
        def like(t):
            w=hypot(1,scale*t*err)
            return exp(-.5*(scale*t*mean/w)**2)/w
        def power(t):
            c=ndtri(.975)
            w=hypot(1,scale*t*err)
            return ndtr((-c-scale*t*mean)/w)+ndtr((-c+scale*t*mean)/w)
        threshold=brentq(lambda u:power(u*1e-10)-.9,0,100)*1e-10
        print('conversion, theta90power, c90power, LRunit, powerunit',fmt(mean,threshold,np.tan(threshold)/slope,like(atan(slope)),power(atan(slope))))
        if loop is not None:
            print('portal peak LR, power',fmt(like(loop),power(loop)))
        for R in (1,.01,.0001):
            # Integrate over log(1+|k|*slope*scale*c) including zero.
            a=abs(mean)*slope*scale
            def bf(n):
                return 1/quad(lambda x:like(atan(slope*np.expm1(x)/a))*exp(x)/(a*R),0,np.log1p(a*R),epsabs=1e-20,epsrel=n)[0]
            f=bf(1e-10)
            assert abs(bf(1e-7)/f-1)<1e-6
            print('width, BF zero/free',fmt(R,f))
def build(k):
    i,j=(k+1)%3,(k+2)%3
    r=Yd[2]
    h=H[k,k].real
    s=r*r+h
    x=-H[:,k]/r
    x[k]=r
    A=H+np.outer(x,x.conj())
    P=np.eye(3,dtype=complex)
    P[i,i]=np.exp(-1j*np.angle(A[i,j]))
    x=P@x
    A=P@A@P.conj().T
    assert norm(A.imag)<1e-16
    Y=np.linalg.cholesky(A.real)
    p=np.linalg.solve(Y,x)
    b=p.conj()*sqrt(s*(s*K[k,k].real-1))/r
    t=norm(b)
    MH=M*hypot(1,t)
    z=b@np.linalg.inv(Y)
    G=P@H@P.conj().T
    close(Y@(np.eye(3)-np.outer(b.conj(),b)/(1+t*t))@Y.T,G)
    close(Y@b.conj()/hypot(1,t),x)
    close(Yd**2,np.linalg.eigvalsh(G))
    close(abs(x[i]/x[j])**2,abs(H[i,k]/H[j,k])**2)
    K0=K[k,k].real
    l=norm(K[:,k])**2
    q=K0-1/s
    close(norm(z)**2,q+(l-K0*K0)/q)
    close(1+t*t,s*(s*K0-1)/r**2)
    col=1j*z.conj()/norm(z)
    mat=np.block([[Y,eps*col[:,None]],[b[None,:],np.ones((1,1))]])
    close(np.linalg.det(mat)/np.linalg.det(Y),1-1j*eps*norm(z))
    assert abs((z@(col*1j)).imag)<1e-8
    print('pair',i+1,j+1,'r, b norm, MH/M, Y norm',fmt(r,t,MH/M,norm(Y)))
    print('D ratio, D sum at 174 GeV, norm z, slope',fmt(abs(x[i]/x[j])**2,(174*norm(x)/MH)**2,norm(z),eps*norm(z)))
    peak=None
    if MH<100*M:
        def portal(b1):
            F1=b1.real/100
            F2=1j*b1.imag/100
            close(np.outer(b1.conj(),b1),np.outer(b.conj(),b))
            return -(F1@F2.conj()).imag*.01*log(100*M/MH)/(8*pi*pi)
        b0=b*np.exp(-.5j*np.angle(b@b))
        peak=portal(b0*np.exp(.25j*pi))
        assert abs(portal(b0))<1e-19
        close(peak,abs(b@b)*.01*log(100*M/MH)/(16*pi**2*100**2))
        print('portal log peak, scale ratio',fmt(peak,100*M/MH))
    else:print('portal hierarchy fails')
    score(norm(z)*eps,peak)
if __name__=='__main__':
    for k in [2,0,1]:build(k)
    for n in range(1,1000):
        m=int(binom.ppf(.95,n,2/3))+1
        if binom.sf(m-1,n,.75)>=.90:
            print('SWAP pairs, threshold, size, power',n,m,fmt(binom.sf(m-1,n,2/3),binom.sf(m-1,n,.75)))
            break
# Exploratory. Compare a 6-dimensional uniform ball, no chosen axis.
def controls():
    print('Exploratory uniform ball conservative odds')
    for k,w in [(.00148,hypot(.00014,.00031)),(.005,hypot(.0004,.0008))]:
        sig=hypot(1.1,.2)/1e13
        for qmin in [9.22e-6,.00108]:
            for R in [1,.01,.0001]:
                q=qmin*R/(1+qmin*R)
                a=k*q/sig
                def integ(t):
                    y=np.expm1(t)/a
                    u=atan(q*y)/sig
                    h=hypot(1,w*u)
                    return exp(t-.5*(k*u/h)**2)/(a*h)
                L=quad(integ,0,np.log1p(a),epsabs=1e-20,epsrel=2e-10)[0]
                print('k, qmin, R, BF floor estimate',fmt(k,qmin,R,5*pi/(32*L)))
    # PDG 2025 section 12.4 direct row summaries. Conditional, no RG or joint fit.
    for ratio in [.0078125686,.01073]:
        D1,D2=.0016,-.001
        sd=hypot(.0007,ratio*.012)
        z=(D1-ratio*D2)/sd
        c=ndtri(.975)
        alt=D1/sd
        print('ratio, implied D2 if all anomaly, contrast z, p, power for D1=.0016 D2=0, LR vs free',
              fmt(ratio,D1/ratio,z,2*ndtr(-z),ndtr(-c-alt)+ndtr(alt-c),exp(-.5*z*z)))
    # SWAP readout, symmetric bit flips with known error and loss independent of state.
    for err in [0,.05,.1]:
        p=err+(1-2*err)*2/3
        t=err+(1-2*err)*.75
        for n in range(1,2000):
            m=int(binom.ppf(.95,n,p))+1
            if binom.sf(m-1,n,t)>=.90:
                print('flip, n, threshold, size, power, expected pairs at .9 per copy',fmt(err,n,m,binom.sf(m-1,n,p),binom.sf(m-1,n,t),n/.81))
                break
if __name__=='__main__': controls()

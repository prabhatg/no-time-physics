"""Tree-level charged-pair production from the local 0357 proposal."""
import numpy as np,csv
from math import exp,cos,sin,pi,sqrt,log
from scipy.linalg import eigh
from scipy.stats import binom
p0=781/840-pi/30
eta=(-29/21)/p0
q=exp(-1)/2
v=2*q*p0/45
M=2.
dual=2/(1+v)-.25
def solve(k):
    K=np.array([[1.,-k],[-k,1+k*k]])
    L=np.array([[1+v,-1.],[-1.,1.]])
    eig,U=eigh(L,K)
    T=(1+k*k)*(1+v)+1-2*k
    exact=np.sort(np.roots([1,-T,v]))
    assert np.max(abs(eig-exact))<1e-11
    R=np.array([(1-(1+k*k)*eig[0])/(eig[1]-eig[0]),((1+k*k)*eig[1]-1)/(eig[1]-eig[0])])
    assert np.max(abs(R-U[0]**2))<1e-10
    # finite log-aspect probe: derivative of the local quadratic interaction
    def coeff(x):
        z=1.
        for n,c in enumerate([4*pi,-6*pi,8.,-1.],3):
            z-=2*c*exp(4*n*x)/(n*(n+1)*(n+2))
        # Omitting corner caps for x>0 is O(x^5) here (0356 bounds).
        return 2*q*z/45
    d=(coeff(1e-5)-coeff(-1e-5))/2e-5
    G=U.T@np.diag([d,0.])@U
    assert max(abs((abs(G)-abs(v*eta)*np.sqrt(np.outer(R,R))).ravel()))<1e-9
    return np.sqrt(eig),R,U
def phase(m,n):
    return sqrt(max(0,(M*M-(m+n)**2)*(M*M-(m-n)**2)))/(2*M) if m+n<M else 0.
def rates(m,R):
    return np.array([phase(m[i],m[j])*(v*eta)**2*R[i]*R[j]/(8*pi*M**2) for i,j in [(0,0),(0,1),(1,0),(1,1)]])
def tracks(m,i,j):
    P=phase(m[i],m[j]);ep=sqrt(P*P+m[i]**2);en=M-ep
    return P,ep,en
def event(m,i,j,c,phi):
    P,E,F=tracks(m,i,j)
    u=complex(cos(phi),sin(phi))
    w=P*sqrt(1-c*c)*u
    # independently project both four-currents onto screen
    vp=np.array([E,w.real,w.imag,P*c])
    vn=np.r_[F,-vp[1:]]
    o=np.array([M,0,0,0]);l=np.array([1.,0,0,-1.]);r=np.array([0,1,1j,0])
    current=vp/(vp@l)-vn/(vn@l)
    tensor=sum(s*np.outer(t,t)/(t@l) for t,s in [(vp,1),(vn,1),(o,-1)])
    A=r@current;H=r@tensor@r
    ans=M/((E-P*c)*(F+P*c))
    checks=[l@current,*list(l@tensor),A-ans*w,H-A*w,H-ans*w*w,H/(A*A)-(E*F+P*(E-F)*c-P*P*c*c)/M]
    assert max(map(abs,checks))<1e-9
    return [P,E,F,A.real,A.imag,H.real,H.imag,(H/A**2).real]
def main():
    print('v eta cubic dual',*('%.10g'%x for x in (v,eta,v*eta,dual)))
    print('k ml mh Rl Rh pLL pLH widthsLL LH HL HH BRmixed BplusRMS dimless')
    probs=[]
    with open('sky.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('k i j cos phi p Epos Eneg EM1 EM2 plus cross H_over_A2'.split())
        for k in [0.,.25,1.,-.5,dual]:
            m,R,U=solve(k)
            wr=rates(m,R);mix=2*wr[1]/sum(wr);probs.append(mix)
            assert wr[-1]==0 and min(wr[:3])>0
            p,s=[phase(m[0],z) for z in m]
            # side-on sqrt(E Hplus^2), event azimuth uniform
            arms=[event(m,i,j,0,0)[5] for i,j in [(0,0),(0,1),(1,0)]]
            rms=sqrt(sum(z*z*u for z,u in zip(arms,wr))/(2*sum(wr)))
            print(*('%.10g'%y for y in [k,*m,*R,p,s,*wr,mix,rms]))
            for i,j in [(0,0),(0,1),(1,0)]:
                for c in [-.8,0,.6,.99]:
                    for phi in [0,pi/8,pi/4,1.1]:
                        w.writerow(['%.11g'%y if abs(y)>1e-12 else '0' for y in [k,i,j,c,phi,*event(m,i,j,c,phi)]])
    p0,p1=probs[1],probs[-1]
    print('null k=.25 alternative dual. n critical size power 2n KL(alt||null)')
    for n in [10,30,100,300,1000,3000,10000]:
        if p1>p0:
            k=binom.ppf(.95,n,p0)+1
            size,power=[binom.sf(k-1,n,u) for u in [p0,p1]]
        else:
            k=binom.ppf(.05,n,p0)-1
            size,power=[binom.cdf(k,n,u) for u in [p0,p1]]
        print(n,int(k),'%.9g %.9g %.9g'%(size,power,2*n*(p1*log(p1/p0)+(1-p1)*log((1-p1)/(1-p0)))))
    print('relative efficiency to imitate alternative','%.10g'%(p1*(1-p0)/(p0*(1-p1))))
    # Design calibration from previous independent ratio interval at k=1.
    print('k branch fractions over observationally illustrative band')
    for k in [.93917,1.,1.05867]:
        z=rates(*solve(k)[:2]);print(k,'%.10g'%(2*z[1]/sum(z)))
    # Independent curvature of a localized loop and real-score check
    g=log(47/45);gc=2*log(48/45)
    print('Poisson derivative under time-only log stretch; TT and current, nominal omega=1')
    for cost in (g,gc):
        d=.000331173701485
        P=q*(781/840-pi/30);gain=(1-exp(-cost))/(1-P*(1-exp(-cost)))
        print('%.9g %.9g %.9g %.9g %.9g'%(cost,P*cost*(1+eta/4),q*d*cost,q*d*gain,d/(781/840-pi/30)))
    rng=np.random.default_rng(357251)
    X=rng.random((65536,2,4))
    V=X.copy(); V[...,0]+=.03*np.sin(2*pi*X[...,0])
    for i in range(8):
        t=V[...,0];t-=(t+.03*np.sin(2*pi*t)-X[...,0])/(1+.06*pi*np.cos(2*pi*t))
    Y=V.copy();Y[...,0]+=.03*np.sin(2*pi*V[...,0])
    def gate(z):
        r=z[:,0]-z[:,1]
        return r[:,0]**2<np.sum(r[:,1:]**2,axis=1)
    assert abs(Y-X).max()<1e-11 and np.array_equal(gate(X),gate(Y))
    print('unchanged restored gates',len(X),'mismatches without metric pullback',sum(gate(V)!=gate(X)))
if __name__=='__main__':main()

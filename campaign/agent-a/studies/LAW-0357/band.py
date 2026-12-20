"""Momentum Galerkin. Calibrated positive moments come from operator norms, not a line sum."""
from math import exp,pi,sqrt,log
import numpy as np
from scipy.linalg import eigh
from scipy.stats import norm
p=781/840-pi/30
dp=-29/21
q=exp(-1)/2
h=.35
lo,hi=(1-.003)*(1-.005),1+.003
delta=max(1-lo,hi-1)
sd=.0007
zcrit=norm.ppf(.975)
def solve(n,k):
    m=np.arange(n)-n//2
    d=m[:,None]-m[None,:]
    rho=2/(47+sqrt(47**2-4))
    Gamma=-rho**abs(d)/np.maximum(abs(d),1)
    np.fill_diagonal(Gamma,-log(45*rho))
    A=100*q*dp*Gamma
    eye=np.eye(n)
    jump=np.eye(n,k=-1)
    cosb=(jump+jump.T)/2
    ca=np.kron(jump,jump.T)
    H=np.kron(q*p*Gamma,eye)+np.kron(eye,(jump@jump+(jump@jump).T)/8)-(ca+ca.T)/2
    H[np.diag_indices(n*n)]+=1.25+h*h/2*(m[:,None]**2+(m[None,:]+k*m[:,None])**2).ravel()
    E,U=eigh(H,driver="evd")
    gap=E-E[0]
    v=U[:,0].reshape(n,n)
    drive=np.stack([(A@v).ravel(),(v@cosb).ravel()],axis=1)
    H[np.diag_indices(n*n)]-=E[0]
    w=H@drive
    totals={2:(w*w).sum(axis=0),4:((H@w)**2).sum(axis=0)}
    amp=U.T@drive
    for l in totals:
        assert max(abs(totals[l]-gap**l@(amp**2)))<1e-9
    # Independent ground expectations. Compute product before projection near boundaries.
    def jmat(t):
        return -q*p*np.sign(t)*rho**abs(t)   # J / i
    def sinmat(t):
        return -.5*((t==1)*1-(t==-1)*1)      # sin / i
    product=lambda f,g:-np.sum(v*(f@v@g.T))
    js=product(jmat(d),sinmat(d))
    jsc=sum(product(jmat(d-j),sinmat(d+j)) for j in [-1,1])/2
    ss=np.sum(v*((eye/2-(jump@jump+(jump@jump).T)/4)@v.T).T)
    fy=amp[:,0]*amp[:,1]
    m1=gap@fy
    m3=gap**3@fy
    exact1=-100*h*h/2*k*(dp/p)*js
    exact3=100*h**4/2*dp/p*jsc
    factor=-ss/(100*(dp/p)*js)
    assert factor>0
    return np.array([m1,m3,exact1,exact3,factor]),gap,amp,totals
def output(*v):
    print(*('%.8g'%x if abs(x)>1e-10 else '0' for x in v))
def tests(c,k,L):
    vals,d,a,M=c
    i=d<=L
    g=d[i]
    x,y=a[i].T
    Yobs=g@(y*y)
    Yerr=delta*hi/lo*Yobs
    for r in [1,3]:
        if r==3 and k!=0: continue
        positive=g**r@(a[i]**2)
        part=g**(r+1)@(a[i]**2)
        total=M[r+1]
        cap=1.01*total
        rem=cap-lo/hi*part
        assert min(rem)>=0
        signed=g**r@((x+y)**2-(x-y)**2)/4
        truth=vals[(r-1)//2]
        unsub=sqrt(np.prod(cap))/L
        tail=sqrt(np.prod(rem))/L
        nominal=sqrt(max(0,np.prod(total-part)))/L
        assert abs(truth-signed)<=nominal+1e-10
        inerr=delta*hi/(2*lo)*sum(positive)+.0002
        # The noise in the two signed channels has been combined into one normal variate.
        bias=tail+inerr
        power=norm.cdf((abs(truth)-2*bias)/sd-zcrit)
        radius=bias+zcrit*sd
        if r==1:
            bounds=[vals[4]*a/b for a in (signed-radius,signed+radius) for b in (Yobs-Yerr,Yobs+Yerr+rem[1]/L)]
            xlo,xhi=min(bounds),max(bounds)
            assert xlo-1e-7<=k<=xhi+1e-7
        else:
            xlo,xhi=signed-radius,signed+radius
        output(k,L,r,signed,abs(truth-signed),nominal,unsub,tail,inerr,power,xlo,xhi)
if __name__=='__main__':
    for k in [-.5,0,.25,1]:
        print('n k M1 M3 analyticM1 analyticM3_if_diagonal recoveredKappa')
        rows=[]
        for n in [21,29,37]:
            c=solve(n,k)
            v,d,a,M=c
            rows.append(v)
            inferred=v[0]*v[4]/(d@(a[:,1]**2))
            output(n,k,*v[:3],v[3] if k==0 else 0,inferred)
        assert max(abs(rows[-1]-rows[-2]))<1e-7
        assert abs(v[0]-v[2])<1e-7 and abs(inferred-k)<1e-7
        if k==0: assert abs(v[1]-v[3])<1e-7
        print('A2 Y2 A4 Y4')
        output(*M[2],*M[4])
        print('k limit r signed absMiss idealTail unsubtracted withBudgets inBandError powerLower lo hi')
        for L in [.3,.6,1,1.8,3]:tests(c,k,L)

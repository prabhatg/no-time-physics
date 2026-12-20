"""Source variances from timelike spectra. Frequency and wave number are independent."""
import numpy as np, csv
from scipy.special import roots_legendre,logsumexp
from scipy.integrate import quad
from functools import lru_cache
pi=np.pi
@lru_cache(None)
def grid(n):
    x,w=roots_legendre(n)
    x=4*(x+1)
    g=4*w*np.exp(-x*x)
    return x[:,None],x[None,:],g[:,None]*g[None,:]
def V(a,b,m,isF,N):
    x,y,w=grid(N);z=a*a+b*b
    c=4*m*m*a*a
    be=x/np.sqrt(c+x*x)
    if isF:
        A=be**3*(1-.4*be**2);B=(1-be**2)*be**3;J=be-be**3/3
    else:
        A=.4*be**5;B=be*(1-be**2)**2;J=be**3/3
    t=w*x/np.sqrt(c+x*x+(a*a/z)*y*y)
    dens=np.sum(t*y**6*(2*A+B))/(576*pi**4*a*z**3.5)
    curr=np.sum(t*y**4*J)/(16*pi**4*a*z**2.5)
    return np.log([dens,curr])-c
def total(n,a,b,kind,N):
    terms=[]
    for isF in [False,True]:
        twist=(not isF) if kind=="split" else (kind=="gap")
        for j in range(n):
            terms.append(V(a,b,2*np.sin(pi*(j+.5*twist)/n),isF,N))
    return logsumexp(terms,axis=0)
def bench(a,b):
    # Independent massless integral with k/omega as the radial variable.
    return quad(lambda r:r**6/(a*a+b*b*r*r)**4,0,1,epsabs=1e-22)[0]/(160*pi**4)
def test():
    err=0
    print('n type L log10rms timeVar spaceVar bothRms correlation chargeBothRms')
    with open('windows.csv','w',newline='') as o:
        tab=csv.writer(o,lineterminator='\n')
        tab.writerow('n kind L aOverL bOverL lnDensityVariance lnChargeVariance'.split())
        for n in (3,4,8):
            for kind in ('split','equal','gap'):
                for L in (.1,1.,10.):
                    y=[]
                    for t,r in [(1,1),(2,1),(1,2),(2,2),(np.sqrt(2.5),np.sqrt(2.5))]:
                        a,b=t*L,r*L
                        v=total(n,a,b,kind,96)
                        err=max(err,max(abs(v-total(n,a,b,kind,64))))
                        assert abs(np.exp(V(a,b,0,True,96)[0])/bench(a,b)-1)<1e-9
                        y.append(v)
                        tab.writerow([n,kind,L,'%.6g'%t,'%.6g'%r,*['%.11g'%u for u in v]])
                    x,u,v,d,c=y
                    T,R,Q,G=np.exp([u[0]-x[0],v[0]-x[0],(d[0]-x[0])/2,c[0]-(x[0]+d[0])/2])
                    C=np.exp((d[1]-x[1])/2)
                    assert T<=R+1e-11 and R<=.06400001 and Q<=.12500001 and G<=.5120001 and C<=.2500001
                    print(n,kind,L,*('%.7g'%i for i in (x[0]/(2*np.log(10)),T,R,Q,G,C)))
    print('max log refinement under 1e-6',err<1e-6)
    assert err<1e-6,err
    H=67400/3.085677581491367e22*6.582119569e-16
    M=2.435e27
    rms=np.sqrt(bench(1,1))
    print('massless Dirac rms coefficient %.10g rms/critical %.10g gradient cap %.10g'%(rms,rms*H**2/(3*M*M),H/(4*np.sqrt(3)*pi*M)))
if __name__=='__main__':test()

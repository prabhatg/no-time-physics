"""Local Gaussian planning information, conditional on maximum GR grid sources."""
from search import generate,neutron,horizon,disk
import numpy as np
from scipy.stats import norm
from scipy.special import i0e
from scipy.integrate import quad
for Q,R in [(285,12.5),(600,20),(340,0),(50,10)]:
    r=quad(lambda a:2*a*np.exp(-.5*(a*np.sqrt(Q)-R)**2)*i0e(a*np.sqrt(Q)*R),0,1,epsabs=1e-16)[0]
    assert np.isclose(r,disk(R*R,Q),rtol=1e-7,atol=1e-16)
print('disk quadrature passed')
def real(x):return np.r_[x.real.ravel(),x.imag.ravel()]
for tag,args,snr,D in [('strain',[30.,1.,-.1],[19.987085,14.696543],400.),
                        ('170814',[25.,.8,-.1],[9.982459,13.715001],500.),
                        ('170817',[1.1979,.85,.01,400.],[18.089416,20.725072],40.7)]:
    P=np.load(tag+'.npz')['psd']
    bns=tag=='170817'
    f=np.arange(P.shape[1])/(16 if bns else 4)
    use=(f>=(60 if bns else 30))&(abs(f-60*np.rint(f/60))>1)
    f=f[use]
    gen=neutron if bns else generate
    scale=1/np.sqrt(P[:,use])
    temp=gen(*args)[use]*scale
    scale*=np.array(snr)[:,None]/np.linalg.norm(temp,axis=1)[:,None]
    h=gen(*args)[use]*scale
    X=.05759231578366124*(horizon(D)/400)*(f/100)**1.5
    cols=[real(v*np.eye(2)[i,:,None]) for i in (0,1) for v in (h,1j*h,1j*h*f)]
    for j,step in enumerate(([.000001,.0001,.00001,1.] if bns else [.001,.001,.0001])):
        q=args.copy();q[j]-=step
        cols.append(real((gen(*q)[use]*scale-h)/step))
    for name,y in [('paired',(-1+1j)*h*X),('phase',1j*h*X)]:
        v=real(y)
        matrix=np.stack([u/np.linalg.norm(u) for u in cols],axis=1)
        v0=v-matrix@np.linalg.lstsq(matrix,v,rcond=1e-9)[0]
        info=v0@v0
        print(tag,name,'D',D,'raw projected power-at-1pct',*('%.6g'%z for z in
            [v@v,info,norm.cdf(np.sqrt(info)-norm.ppf(.99))]))
log=np.array([-2.14436,.76568,-.34783])
print('conditional GR/paired',np.exp(-log),'illustrative product',np.exp(-log.sum()))

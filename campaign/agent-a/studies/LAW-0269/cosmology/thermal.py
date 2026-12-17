from test import *
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'heavy'))
from rate import gamma,gstar,H
from scipy.integrate import quad
from scipy.special import zeta
from scipy.interpolate import PchipInterpolator
def pressure(y):
    return quad(lambda z:z**4/np.expm1(z)/sqrt(y*y+z*z),0,80,epsabs=1e-11)[0]*15/pi**4
def thermal(hyb,steps):
    gg=207.25 if hyb else 187.25
    Ti=G*(15/(pi**2*(gg+1)))**.25
    ts=np.geomspace(Ti,500.,steps+1)
    gs=np.array([gstar(t,hyb)[1] for t in ts])
    x=np.log(Ti/ts)+np.log((gs[0]+1)/(gs+1))/3
    y=np.array([gamma(t,hyb)/H(t,hyb) for t in ts])
    tau=np.trapezoid(y,x)
    j=np.argmax(y);assert np.all(np.diff(y[j:])<0)
    stop=brentq(lambda t:gamma(t,hyb)-H(t,hyb),1000.,30000.)
    gd=gstar(stop,hyb)[1]
    y0=a/(1090*T0*(3.90909/gd)**(1/3))
    show('hybrid steps Ti ratio_i tau Tdec gdec therm_Pratio',hyb,steps,Ti,y[0],tau,stop,gd,pressure(y0))
    out=evolve(.60133,gg,100,gd=gd,ma=.003771204 if hyb else a)
    show('thermal F T Nbbn omega s N power tilt running',out[0],out[1],out[4],out[7],*out[8:13])
    return gg,tau,PchipInterpolator(-np.log(y[j:]),gs[j:],extrapolate=False),y[j]
def conditional(inputs,lo,hi,n=96):
    t,w=leggauss(n)
    mul=lo*(hi/lo)**((1+t)/2)
    values=[]
    for gg,tau,sp,start in inputs:
        gd=np.where(mul*start>1,sp(np.maximum(np.log(mul),-log(start)+1e-12)),gg)
        for f in latt:
            F,T,free,hot,bn,pr,z,om,s,N,A,ns,r,th=evolve(f,gg,mul*tau,gd=gd,ma=.003771204 if gg>200 else a)
            BB=-.5*(bn/.113)**2
            base=-.5*((ns-.9641)/.0044)**2-.5*((r+.0045)/.0067)**2
            DM=np.logaddexp(*[-.5*(om+v*.12)**2/(.012**2+.0012**2) for v in [0.,.001508]])-log(2)
            values.append(np.log(w/8)+np.array([BB,base,DM,BB+base+DM]))
    return logsumexp(np.hstack(values),axis=1)
for steps in [96,192]:
    inp=[thermal(i,steps) for i in (0,1)]
    for bounds in [(.1,10,1e-6,1e-4),(.001,1,1e-5,.01)]:
        for k in [96,192]:
            v=conditional(inp,*bounds[:2],n=k)
            d=conditional(inp,*bounds[2:],n=k)
            show('rVlo rVhi rDlo rDhi n log10BF_BBN_shape_DM_joint',*bounds,k,*((v-d)/log(10)))

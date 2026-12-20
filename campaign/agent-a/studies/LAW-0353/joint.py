"""Exploratory check on conditioning, local effects and BAO rank."""
from cone import *
from scipy.stats import norm
q,v=setup(64,8)[:2]
H=67400/3.085677581491367e22
print("sharp, SM3, C, V*, shot alpha",4,-34,34/(4*np.sqrt(v[0])))
print("sigmaAtFirstKnotPerAlpha",np.sqrt(v[0]/v[1]-1))
print("BAO fixed reference residual, p",base[2],chi2.sf(base[2],12))
print("alpha zscoreToday logDensityRelativeToBest twoTail shapePlusTypicality lowzD_rms f100m_rms")
for a,ll in zip([.02,.05,.1,.2,.4,.685,1],[float(line.split()[2]) for line in open('cone.log') if line.startswith('8 ')]):
    p=np.log(.685/a)+.5-.5*(.685/a)**2
    sd=a*np.sqrt(v[0]/v[1]-1)
    print(a,*('%.6g'%i for i in [.685/a,p,2*norm.sf(.685/a),2-2*(p+ll),sd*.01/(4*q[1]),H**2*(100/299792458)**2*sd/(4*q[1])]))
d=H**2*(100/299792458)**2*.685*np.sqrt(v[0]/v[1]-1)/(4*q[1])
print("rms phase for optical 1e15 Hz 1e4 s",2*np.pi*1e19*d,"dephasing",.5*(2*np.pi*1e19*d)**2)
print("rank diagnostic alpha p(chi2<=obs|valid) P(chi2<=obs,valid) 95halfwidthConditional")
b=calc(np.zeros((1,8)),0,power=True)[0][0]
for a in [.02,.05,.1,.2,.4,.685,1]:
    p=[]
    for j in range(8):
        w=ndtri(qmc.Sobol(8,scramble=True,seed=353700+j).random_base2(12))
        m,ok=calc(w,a,power=True)
        P=Q[1:,1:];m=m[ok]
        nc=base[-1]**2*(((m@P)*m).sum(1)-(m@P@b)**2/(b@P@b))
        f=ncx2.cdf(base[2],12,np.maximum(nc,0)).mean()
        p.append([f,f*ok.mean()])
    p=np.array(p)
    print(a,*('%.5g'%i for i in [*p.mean(0),2.365*p[:,0].std(ddof=1)/np.sqrt(8)]))
print("recoil shift for m=1GeV elastic R=1m scattering D=1m")
print('%.7g %.7g %.7g'%(d*(1.973269804e-16/100)**2,d/1e4,d/1e4))

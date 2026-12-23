"""GW150914 conditioned shape comparison. All times are seconds from segment start."""
from pathlib import Path
import sys,hashlib
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import logsumexp
from scipy.stats import ncx2
from scipy.ndimage import convolve1d
import lal,lalsimulation as lalsim
df=.25
f=np.arange(1401)*df
records=np.load('strain.npz')
def horizon(dl):
    H=lambda z:np.sqrt(.315*(1+z)**3+.685)
    integral=lambda z,r:299792.458/67.4*quad(lambda u:(1+u)**r/H(u),0,z)[0]
    z=brentq(lambda z:(1+z)*integral(z,0)-dl,0,1)
    return integral(z,.5)
def generate(mc,q,spin):
    m=mc*(1+q)**.2/q**.6*lal.MSUN_SI
    h,_=lalsim.SimInspiralChooseFDWaveform(m,m*q,0,0,spin,0,0,spin,400e6*lal.PC_SI,0,0,0,0,0,df,20.,352.,30.,None,lalsim.IMRPhenomD)
    return h.data.data[:len(f)].copy()
def neutron(mc,q,spin,tidal):
    m=mc*(1+q)**.2/q**.6*lal.MSUN_SI
    d=lal.CreateDict()
    lalsim.SimInspiralWaveformParamsInsertTidalLambda1(d,tidal)
    lalsim.SimInspiralWaveformParamsInsertTidalLambda2(d,tidal)
    h,_=lalsim.SimInspiralChooseFDWaveform(m,m*q,0,0,spin,0,0,spin,400e6*lal.PC_SI,0,0,0,0,0,1/16,50.,1024.,60.,d,lalsim.IMRPhenomD_NRTidalv2)
    return h.data.data[:16001].copy()
def disk(sq,Q):
    # uniform disk marginal, factoring exp(snr^2/2) out for numerical stability
    return 2*ncx2.cdf(Q,2,sq)/Q
def scan(raw,tag,low=30,high=350,refine=False,rate=2048,psd=None,models=('GR','phase','pair'),tilt=0,rad=1.,half=.05,event='150914'):
    ns=event=='170817'
    if ns:
        df=1/16;f=np.arange(16001)*df;rate=4096
    else:df=.25;f=np.arange(1401)*df
    if psd is None:psd=records['psd']
    mask=(f>=low)&(f<=high)&(abs(f-60*np.rint(f/60))>1)
    data=raw[None,...] if raw.ndim==2 else raw
    w=4*df*mask/psd
    d=data*w
    N=int(rate/df)
    times=np.flatnonzero(abs(np.arange(N)/rate-dict(zip(["150914","170814","170817"],[2.4,2.5,14.4]))[event])<=half)
    width=int(.0101*rate)
    window=np.ones(2*width+1)
    pairs=len(times)*(2*width+1)-width*(width+1)
    D=np.arange(200,601,50 if refine else 100)
    if ns:D=40.7+np.array([-1,0,1])*np.sqrt(3*(1.4**2+1.9**2))
    eff=np.array([horizon(r) for r in D])
    X=.05759231578366124*(f/100)**1.5*eff[:,None]/400
    pref=(400/D)[:,None]*np.maximum(f/100,.1)**tilt*rad
    T=np.stack([pref*np.exp({'GR':0,'phase':1j,'pair':-1+1j,'loss':-1.,'strong':-4+4j,'reverse':-1-1j}[m]*X) for m in models])
    # T shape: model,distance,frequency. Marginalize absolute times and detector angles.
    res=[];pars=[];info=[]
    if ns:
        shapes=((m,q,t,l) for m in np.linspace(1.1971,1.1981,11) for q in (.7,.85,1.)
                 for t in (-.01,0.,.01) for l in (0.,400.,800.))
    else:
        m0=23 if event=='170814' else 27
        shapes=((mc,q,spin) for mc in np.arange(m0,m0+7.01,.25 if refine else .5)
                for q in (.6,.8,1.) for spin in (-.2,-.1,0.,.1,.2))
    for par in shapes:
        h=(neutron(*par) if ns else generate(*par))*T
        Q=(abs(h)**2)@w.T
        freq=d[:,None,None,:,:]*h.conj()[None,:,:,None,:]
        z=np.fft.ifft(freq,n=N,axis=-1)[...,times]*N
        sq=abs(z)**2/Q[None,:,:,:,None]
        m=sq.max(axis=-1,keepdims=True)
        a=np.exp(.5*(sq-m))*disk(sq,Q[None,:,:,:,None])
        joint=(a[...,0,:]*convolve1d(a[...,1,:],window,axis=-1,mode='constant')).sum(axis=-1)/pairs
        L=np.log(np.maximum(joint,1e-300))+.5*m[...,0].sum(axis=-1)
        res.append(L)
        info.append(np.concatenate([np.sqrt(m[...,0]),times[sq.argmax(axis=-1)]/rate],axis=-1))
        pars.append(par)
    res=np.stack(res,axis=-1)
    info=np.stack(info,axis=-2)
    Z=logsumexp(res,axis=-1)-np.log(len(pars))
    def evidence(weight):
        return logsumexp(Z+np.log(weight/weight.sum()),axis=-1)
    weights=np.array([1.,4.,1.]) if ns else D.astype(float)**2
    l=evidence(weights)
    flat=evidence(np.ones(len(D)))
    print('scan',tag,'bins',int(mask.sum()),'shapes',len(pars),'models',*models)
    for i,row in enumerate(l):
        print('case',i,'logZ_GR %.5f'%row[0],'delta',*('%.5f'%x for x in row-row[0]),'winner',models[row.argmax()])
        if tag in ('event','fine','170814','170817','wide'):
            print('flat delta',*('%.5f'%x for x in flat[i]-flat[i,0]))
            print('D',*D)
            print('fixed paired minus GR',*('%.5f'%x for x in Z[i,models.index('pair')]-Z[i,0]))
            for j,name in enumerate(models):
                p=np.exp(Z[i,j]+np.log(weights)-logsumexp(Z[i,j]+np.log(weights)))
                di,pi=np.unravel_index(res[i,j].argmax(),res[i,j].shape)
                print(name,'distance mean %.2f'%(D@p),'peak',D[di],*pars[pi],'SNR times',*('%.6f'%x for x in info[i,j,di,pi]))
        elif tag=='off':
            print('GR peak SNR',*('%.3f'%x for x in info[i,0,...,:2].max(axis=(0,1))))
    return l
if __name__=='__main__':
    if sys.argv[1]=='blind':
        src=Path(sys.argv[2])
        print('blind hash',hashlib.sha256(src.read_bytes()).hexdigest())
        scan(np.load(src),'blind',models=('GR','phase','pair','strong'))
    if sys.argv[1]=='event':
        scan(records['event'],'event',models=('GR','phase','pair','loss','strong','reverse'))
        scan(records['off'],'off',models=('GR',))
    if sys.argv[1]=='vary':
        for name,opts in [('fine',dict(refine=True)),('low35',dict(low=35)),('to250',dict(high=250)),
                          ('small',dict(rad=.7)),('tiltUp',dict(tilt=.05)),('tiltDown',dict(tilt=-.05)),
                          ('doubleRate',dict(rate=4096))]:
            scan(records['event'],name,**opts)

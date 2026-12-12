"""Separate continuous interpolants and canonical evolution, using mass not stiffness."""
import numpy as np,json
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.integrate import solve_ivp,simpson,cumulative_simpson
from cases import cases
L=json.load(open('forecast.json'))
def echo(a,l):
    # folded null path with independent variable equal to traversed radial coordinate
    t=a[:,0]
    v=RectBivariateSpline(t,np.arange(8*l+1)/l,a[:,20:])
    def ray(x,y): return [1./float(v.ev(y[0],8-abs(8-x)))]
    y=solve_ivp(ray,[0.,16.],[0.],method='DOP853',atol=1e-11,rtol=1e-11,max_step=.1)
    assert y.success and y.y[0,-1]<24
    return float(CubicSpline(t,a[:,5]).integrate(0,y.y[0,-1]))-16
def matter(a,mu,p):
    t,N=a[:,0],a[:,6]
    w=np.sqrt(p*p+mu*mu*a[:,8])
    table=CubicSpline(t,np.array([N,N*w*w]).T)
    def rhs(t,Y):
        d,g=table(t)
        x,y,v,u=Y
        return [d*v,d*u,-g*x,-g*y]
    z=solve_ivp(rhs,(0,24),[1.,0,0,1.],rtol=2.e-12,atol=1.e-13,method='DOP853',max_step=.10)
    assert z.success
    # normalized phase-space quadratures for initial and final instantaneous vacuum
    W=np.diag([np.sqrt(w[-1]),1/np.sqrt(w[-1])])@z.y[:,-1].reshape(2,2)@np.diag([1/np.sqrt(w[0]),np.sqrt(w[0])])
    x,y,v,u=W.flatten()
    occ=((x-u)**2+(y+v)**2)/4
    return dict(phase=simpson(N*w,x=t)-24*np.hypot(mu,p),plain=simpson(N,x=t)*np.hypot(mu,p)-24*np.hypot(mu,p),
      occupation=occ,entropy=np.log1p(occ)+(occ*np.log1p(1/occ) if occ else 0),
      canonical=abs(np.linalg.det(W)-1),rotation=np.arctan2(y-v,x+u))
def run(name,l):
    a=np.fromfile(name+str(l)+'.bin').reshape(96*l+1,-1)
    t=a[:,0]
    obs=[matter(a,*args) for args in [(.65,0),(1.3,.8)]]
    out=[echo(a,l)]+[m[k] for m in obs for k in ('phase','occupation')]
    err=abs(np.array(L[name])-out)
    drift=np.max(abs(a[:,1:3]-a[0,1:3]),axis=0)
    flux=cumulative_simpson(a[:,11:13],x=t,axis=0,initial=0)
    res=np.max(abs(a[:,9:11]-a[0,9:11]-flux),axis=0)
    if l==80:
        # sample the data at half-unit intervals, retain full temporal flux extrema in JSON
        series[name]=a[::2*l,:20].round(11)
        if name in ('like','unlike','strong','split'):
            radial[name]=np.fromfile(name+'80.rad').reshape(25,241,9)[:,::5].round(9)
    return dict(output=out,errors=err.tolist(),probes=obs,initial=a[0,1:3].tolist(),
        drift=drift.tolist(),flux=res.tolist(),peak=a[:,3].max(),chi=a[:,4].max(),
        EM=a[:,13].max(),scalar=a[:,14].max(),lapseMin=a[:,6].min())
if __name__=='__main__':
    series={};radial={};allruns={};limits=[.01,.01,.0001,.01,.0001]
    for name in cases:
        rows=[run(name,l) for l in (20,40,80)]
        allruns[name]=rows
        raw=np.array([r['output'] for r in rows])
        d=rows[-1]
        print(name,'scores',np.round(d['output'],10),'miss',np.where(np.array(d['errors'])>limits)[0],
              'metric-only',np.round([p['plain']-p['phase'] for p in d['probes']],8))
        print(' abs error',np.array(d['errors']),'convergence',np.max(abs(np.diff(raw,axis=0)),axis=1))
        print(' drift',np.array(d['drift']),'flux',np.array(d['flux']),'peak',round(d['peak'],6),'chi',round(d['chi'],6))
    for group in [[n for n in cases if n!='split'],['split']]:
        results=[allruns[n][-1] for n in group]
        E=np.array([d['errors'] for d in results])
        print(group,'max error',E.max(0),'misses',(E>limits).sum(0),'symplectic',max(p['canonical'] for d in results for p in d['probes']))
    json.dump(allruns,open('runs.json','w'),indent=2)
    np.savez_compressed('samples.npz',**series)
    np.savez_compressed('shells.npz',**radial)

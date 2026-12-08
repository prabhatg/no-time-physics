"""Freeze local Ramsey calibration, two-branch finite-bandwidth maps, and continuum/ray forecasts."""
import argparse
from pathlib import Path
import numpy as np
from shared import ROOT,N,X,FRONTS,write,sha,calibration,settings,receiver,rate,velocity

def positive(cs,k):
    c,s=cs
    omega=np.arccos(c*np.cos(k))
    z=np.exp(-1j*k)
    component=(np.exp(-1j*omega)-z*c)/(-1j*z*s)
    a=np.array([1,component],complex);a/=np.linalg.norm(a)
    return a,omega


def rest_fixture(coins):
    # Uniform, explicitly shifted eight-site specimen. Measure analyzer probability contrasts.
    state=np.ones((2,8,2),complex)/np.sqrt(32)
    rows=[]
    for n in range(13):
        if n in (0,1,4,8,12):
            a,b=state[:,0]
            m=np.vdot(a,a).real+np.vdot(b,b).real
            pairs=[np.vdot(a+factor*b,a+factor*b).real/2 for factor in (1.,-1.,1j,-1j)]
            f=complex((pairs[0]-pairs[1])/m,-(pairs[2]-pairs[3])/m)
            rows.append(dict(n=n,mass=m,pXplus=pairs[0],pXminus=pairs[1],pYplus=pairs[2],pYminus=pairs[3],F_re=f.real,F_im=f.imag))
        for j,(c,s) in enumerate(coins.values()):
            r,l=state[j,:,0].copy(),state[j,:,1].copy()
            state[j,:,0]=np.roll(c*r-1j*s*l,1);state[j,:,1]=np.roll(c*l-1j*s*r,-1)
    f=[complex(r['F_re'],r['F_im']) for r in rows]
    delta=-np.angle(f[1]*f[0].conjugate())
    for r,val in zip(rows,f):
        r.update(delta_rest=delta,rest_error=abs(val-f[0]*np.exp(-1j*delta*r['n'])))
    return delta,rows


def propagate(coins,setup):
    ks=2*np.pi*np.fft.fftfreq(N)
    z=np.exp(-1j*ks)
    transforms=[]
    for cs,k in zip(coins.values(),(setup.kA,setup.kB)):
        c,s=cs
        polar,_=positive(cs,k)
        envelope=np.exp(-X**2/(4*setup.W**2)+1j*k*X)
        envelope/=np.linalg.norm(envelope)*np.sqrt(2)
        init=np.fft.fft(envelope[:,None]*polar,axis=0)
        uinit=np.array([z*(c*init[:,0]-1j*s*init[:,1]),z.conj()*(c*init[:,1]-1j*s*init[:,0])]).T
        omega=np.arccos(c*np.cos(ks))
        quadrature=(uinit-np.cos(omega)[:,None]*init)/np.sin(omega)[:,None]
        transforms.append((init,quadrature,omega))
    for n in FRONTS:
        yield n,np.array([np.fft.ifft(np.cos(n*omega)[:,None]*x+np.sin(n*omega)[:,None]*y,axis=0)
                          for x,y,omega in transforms])


def forecast_observable(a,b,tag):
    pA=np.vdot(a,a).real;pB=np.vdot(b,b).real;m=pA+pB
    cross=0j if tag else 2*np.vdot(a,b)
    bright=m>=1e-12
    f=cross/m if bright else np.nan+1j*np.nan
    return dict(mass=m,pA=pA,pB=pB,raw_re=cross.real,raw_im=cross.imag,F_re=f.real,F_im=f.imag,
                visibility=abs(f),Xplus=(m+cross.real)/2,Xminus=(m-cross.real)/2,
                Yplus=(m-cross.imag)/2,Yminus=(m+cross.imag)/2,outside=1-m)


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    coins=calibration();delta,rest=rest_fixture(coins)
    write(out/'rest_fixture.csv',rest)
    predictions=[];rays=[];spec=[];freq=[]
    for cfg in settings(coins):
        uA,wA=positive(coins['A'],cfg.kA);uB,wB=positive(coins['B'],cfg.kB)
        f0=np.vdot(uA,uB)
        thetaA,thetaB=[np.arctan2(s,c) for c,s in coins.values()]
        dv=cfg.kB-cfg.kA
        mu=wB-wA-dv*cfg.v
        lor=delta*np.sqrt(1-cfg.v**2) if cfg.family!='common_k' else None
        spec.append(dict(case=cfg.name,width=cfg.W,trajectory_v=cfg.v,kA=cfg.kA,kB=cfg.kB,
                         vA=velocity(coins['A'],cfg.kA),vB=velocity(coins['B'],cfg.kB),
                         wA=wA,wB=wB,theta_A=thetaA,theta_B=thetaB,ray_rate=mu,continuum_rate=lor if lor is not None else '',
                         init_F_re=f0.real,init_F_im=f0.imag))
        current=[]
        for n,psi in propagate(coins,cfg):
            x=receiver(cfg,n)
            dist=np.sum(abs(psi)**2,axis=2)
            cent=dist@X/dist.sum(axis=1)
            for which,selection in [('local',slice(x+N//2,x+N//2+1)),('pooled',slice(None))]:
                obs=forecast_observable(psi[0,selection],psi[1,selection],cfg.tag)
                current.append(dict(case=cfg.name,n=n,x=x if which=='local' else '',receiver=which,**obs,
                                    centroid_A=cent[0],centroid_B=cent[1]))
            fc=f0*np.exp(-1j*((wB-wA)*n-dv*x))
            fl=f0*np.exp(-1j*lor*n+1j*dv*(x-cfg.v*n)) if lor is not None else None
            if not cfg.tag:
                rays.append(dict(case=cfg.name,n=n,ray_re=fc.real,ray_im=fc.imag,
                                 rest_continuum_re=fl.real if fl is not None else '',
                                 rest_continuum_im=fl.imag if fl is not None else ''))
        predictions.extend(current)
        estimated=rate(current,cfg)
        if estimated:freq.append(dict(case=cfg.name,rate=estimated[0],usable=estimated[1],max_phase_step=estimated[2]))
    for f,r in [('finite_band',predictions),('ray_forecasts',rays),('setups',spec),('forecast_rates',freq)]:write(out/(f+'.csv'),r)
    files=('rest_fixture.csv','setups.csv','ray_forecasts.csv','forecast_rates.csv','finite_band.csv')
    receipt=out/'forecast_lock.sha256'
    receipt.write_text(''.join(f'{sha(out/f)}  {f}\n' for f in files))
    print('Rest Ramsey rate',delta,'forecast manifest SHA-256',sha(receipt))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)

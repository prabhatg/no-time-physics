import numpy as np
from math import cos,sin,sqrt,pi,asin,tan,floor,exp
from functools import lru_cache

def cal(): return dict(clock_A=.25,clock_B=.8,ray_c=1,leg_duration=40,periodic_extent=256,static_ruler_span=3,static_ruler_K=2,ruler_mass=1)
def configurations(ID):
    cases=[]
    for a in (1.,.5,.25,.125):
        for w in (12.,24.):
            cases.append(dict(a=a,v=.6,width=w,chirp=12 if w==12 else -12,ap=7 if w==12 else 17,pulse_gap=1.3,force=.28,load_window=1.4,load_age=.3))
    cases.insert(0,dict(cases[0],v=0.,chirp=0,force=0,load_window=0))
    cases.extend([dict(cases[-1],v=.3,width=24.,pulse_gap=1.07,force=-.16,load_window=.6),dict(cases[0],v=0.,chirp=-12,width=24.,force=.18,load_window=.9)])
    return cases

def eigenvector(theta,k,omega):
    # An eigenvector of U(k)=diag(exp(-ik),exp(ik))*exp(-i theta X), positive band e^{-i omega}.
    s=sin(theta);c=cos(theta); z=np.stack((-1j*s*np.exp(-1j*k),np.exp(-1j*omega)-c*np.exp(-1j*k)),axis=1)
    return z / np.linalg.norm(z,axis=1)[:,None]

@lru_cache(maxsize=2000)
def packet(a,v,w,rate,chirp,ap,local):
    n=round(40/a);N=round(256/a);theta=rate*a;k=asin(tan(theta)*v/sqrt(1-v*v))
    q=2*pi*np.fft.fftfreq(N);omega=np.arccos(np.clip(cos(theta)*np.cos(k+q),-1,1))
    env=np.exp(-(w*q/a)**2);env/=np.linalg.norm(env);el=eigenvector(theta,k+q,omega)
    ref=env[:,None]*el; spectral=ref*np.exp(1j*chirp*(q/a)**2)[:,None]
    x=np.arange(N);x=np.where(x<=N//2,x,x-N)
    if not local:
        weights=env*env*np.exp(1j*chirp*(q/a)**2)
        keep=env>1e-15
        samples=np.arange(2*n+1)
        # Floor(x+1/2) is fixed as the marked-site gate selection convention at each local sample.
        d=np.floor(v*samples+.5)
        phase=-samples[:,None]*omega[keep]+d[:,None]*(k+q[keep])
        series=np.exp(1j*phase)@weights[keep]
        # At reunion the mirror parity reverses space and spin, preserving a centered symmetric aperture.
        modes=spectral*np.exp(-2j*n*omega+2j*n*v*(k+q))[:,None]
        prob=np.sum(abs(np.fft.ifft(modes,axis=0,norm='ortho'))**2,axis=1)
    else:
        psi=np.fft.ifft(spectral,axis=0,norm='ortho'); target=np.fft.ifft(ref,axis=0,norm='ortho')
        other=target[(-x)%N,::-1].copy()
        series=[np.vdot(target,psi)]
        for leg in (1,-1):
            if leg<0:
                mirror=int(round(v*n));psi=psi[(2*mirror-x)%N,::-1].copy()*np.exp(2j*k*mirror)
            par=leg*k; co=cos(theta);si=-1j*sin(theta)
            for j in range(1,n+1):
                r=co*psi[:,0]+si*psi[:,1];l=si*psi[:,0]+co*psi[:,1]
                psi[:,0]=np.roll(r,1)*np.exp(-1j*par);psi[:,1]=np.roll(l,-1)*np.exp(1j*par)
                disp=floor(v*j+.5) if leg==1 else 2*round(v*n)-floor(v*(n+j)+.5)
                ref_here=np.roll(target if leg==1 else other,int(disp),axis=0)
                series.append(np.vdot(ref_here,psi)*np.exp(1j*par*disp))
        prob=np.sum(abs(psi)**2,axis=1)
    norm=float(prob.sum()); assert abs(norm-1)<1e-11
    series=np.asarray(series);unwrap=np.unwrap(np.angle(series))
    return dict(rate=float(-(unwrap[-1]-unwrap[0])/(2*n*theta)),visibility=float(abs(series[-1])),capture=float(prob[abs(x*a)<=ap].sum()),min_fidelity=float(min(abs(series))),max_phase_step=float(max(abs(np.diff(unwrap)))),norm=norm)

def ray(c,local):
    v=c['v'];g=c['pulse_gap']*sqrt(1-v*v); T=80.
    # The near mirror coincides with the material-clock center throughout its return.
    def X(t): return v*(t if t<=40 else 80-t)
    t=0.;x=0.;s=1;times=[]
    while t<T:
        if local:
            # Causal next event from a direct root of signed photon-mirror separation.
            from scipy.optimize import brentq
            f=lambda u:s*(x+s*(u-t)-X(u)-(g if s==1 else 0))
            if f(T)<-1e-11: break
            tnew=brentq(f,t,T,xtol=1e-13)
        else:
            tnew=None
            for slope,inter,hi in ((v,0.,40.),(-v,80*v,80.)):
                if hi<t:continue
                h=(inter+(g if s==1 else 0)-x+s*t)/(s-slope)
                if t+1e-11<=h<=hi+1e-11:tnew=h;break
            if tnew is None:break
        x=X(tnew)+(g if s==1 else 0);t=tnew
        if s==-1:times.append(t)
        s=-s
        if T-t<1e-10:break
    return times

def reading(ID,c,local):
    a,v,w=(c[x] for x in ('a','v','width'))
    if ID=='T420':
        z=[packet(a,v,w,r,0,c['ap'],local) for r in (.25,.8)]
        def ideal(r):
            t=r*a;k=asin(tan(t)*v/sqrt(1-v*v));return (np.arccos(cos(t)*cos(k))-v*k)/t
        ref=[packet(a,0.,w,r,0,c['ap'],local) for r in (.25,.8)]
        ra=z[0]['rate']/ref[0]['rate'];rb=z[1]['rate']/ref[1]['rate']
        return rb-ra,ideal(.8)-ideal(.25),dict(A=z[0],B=z[1],A_rest=ref[0]['rate'],B_rest=ref[1]['rate'],normalized_A=ra,normalized_B=rb,optical_steady=sqrt(1-v*v))
    if ID=='T421':
        z=packet(a,v,w,.25,c['chirp'],c['ap'],local);baseline=packet(a,v,w,.25,0,c['ap'],local)
        return z['visibility']-baseline['visibility'],0.,dict(chirped=z,reference=baseline)
    if ID=='T422':
        ts=ray(c,local); period=2*c['pulse_gap']/sqrt(1-v*v)
        # The ordinary full-cycle counter is insensitive when no kink is sampled. A precise last return is not.
        return ts[-1],int(floor(80/period+1e-10))*period,dict(returns=len(ts),times=ts,near_mirror_at_reunion=0)
    if ID=='G483':
        z=packet(a,v,w,.25,0,c['ap'],local)
        N=round(256/a);q=2*pi*np.fft.fftfreq(N);theta=.25*a;k=asin(tan(theta)*v/sqrt(1-v*v));omega=np.arccos(cos(theta)*np.cos(k+q))
        sp=np.exp(-(w*q/a)**2)[:,None]*eigenvector(theta,k+q,omega); pp=np.abs(np.fft.ifft(sp,axis=0))**2
        x=np.minimum(np.arange(N),N-np.arange(N))*a
        rest=packet(a,0.,w,.25,0,c['ap'],local)
        return z['capture'],rest['capture'],dict(z,rest_capture=rest['capture'],initial_capture=float(pp[x<=c['ap']].sum()/pp.sum()),aperture_halfspan=c['ap'])
    F,L,d=c['force'],c['load_window'],c['load_age'];K=2.;mass=1.;om=sqrt(K/mass)
    if local:
        from scipy.integrate import solve_ivp
        state=np.zeros(2)
        for duration,force in [(L,F),(d,0)]:
            if duration:
                s=solve_ivp(lambda t,y:(y[1],(force-K*y[0])/mass),(0,duration),state,rtol=2e-12,atol=1e-13)
                state=s.y[:,-1]
        dx=float(state[0]);vel=float(state[1])
    else:
        dx=F/K*(cos(om*d)-cos(om*(L+d)));vel=F/K*om*(sin(om*(L+d))-sin(om*d))
    return 3+dx,3.,dict(velocity=vel,marked_tip=3+dx,force=F,unload_age=d,stored_energy=.5*K*dx*dx)

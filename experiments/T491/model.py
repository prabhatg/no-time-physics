"""Two compact plaquettes with one common electric link; a separate transverse Maxwell strip."""
from functools import lru_cache
import itertools,math
import numpy as np
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import solve_ivp
@lru_cache(maxsize=8)
def geom(full,L=3):
    # Each oriented circuit changes three exterior links and the common link in opposite directions.
    A=(1,1,1,0,0,0,1);B=(0,0,0,1,1,1,-1)
    if full:
        todo=[(0,)*7];states={todo[0]}
        for v in todo:
            for sign,d in itertools.product((-1,1),(A,B)):
                w=tuple(x+sign*y for x,y in zip(v,d))
                if max(map(abs,w))<=L and w not in states:todo.append(w);states.add(w)
        states=sorted(states);mn=[(x[0],x[3]) for x in states];E=np.array(states)
    else:
        mn=[(a,b) for a,b in itertools.product(range(-L,L+1),repeat=2) if abs(a-b)<=L]
        E=np.array([(a,a,a,b,b,b,a-b) for a,b in mn])
    idx={key:i for i,key in enumerate(mn)};operators=[]
    for k,shift in enumerate((A,B)):
        op=np.zeros((len(mn),len(mn)))
        for j,(a,b) in enumerate(mn):
            if full:
                dest=tuple(E[j]+shift)
                if dest in states:op[states.index(dest),j]=1
            else:
                dest=idx.get((a+(k==0),b+(k==1)))
                if dest is not None:op[dest,j]=1
        operators.append(op)
    return E,np.array(mn),idx,*operators
def evol(H,v,T,h,variant):
    if T==0:return v
    if variant=='forecast':
        e,Q=np.linalg.eigh(H);return Q@(np.exp(-1j*T*e/h)*(Q.conj().T@v))
    if variant=='base':return expm(-1j*T*H/h)@v
    return expm_multiply(-1j*T*H/h,v,traceA=-1j*T*np.trace(H)/h)
def compact(kind,s,c,variant,rival):
    full=variant!='forecast';E,mn,idx,A,B=geom(full)
    m,n=mn.T;valE=.5*c['chi']*np.sum(E**2,axis=1) if full else .5*c['chi']*(4*m*m+4*n*n-2*m*n)
    if rival and kind=='neighbor':valE=.5*c['chi']*(4*m*m+4*n*n)
    h=.9 if full else c['refE']*c['refT']/c['refPhi']
    psi=np.zeros(len(m),complex)
    for a,b,re,im in s['field']:psi[idx[(a,b)]]=complex(re,im)
    psi/=np.linalg.norm(psi)
    def unit(v,probe=None,start=0,stop=None):
        for left,right,phi,dt in s['gates'][start:stop]:
            z=np.exp(1j*phi);H=np.diag(valE).astype(complex)-c['K']/2*(left*(A+A.T)+right*(z*B+z.conjugate()*B.T))
            if probe is not None:H+=np.diag(probe)
            v=evol(H,v,dt,h,variant)
        return v
    free=unit(psi);P=abs(free)**2;rw=(B+B.T)/2
    if kind=='neighbor':val=float(np.vdot(free,unit(psi,c['meter']*n*n)).imag)
    if kind=='remote_meter':
        early=unit(psi,stop=1)
        if rival or not s['meter_on']:val=float(np.vdot(free,rw@free).real)
        else:
            val=0.
            for valm in range(-3,4):
                z=early*(m==valm)
                if np.linalg.norm(z)>1e-14:
                    out=unit(z,start=1);val+=float(np.vdot(out,rw@out).real)
    if kind=='two_clocks':
        local=float(np.vdot(free,unit(psi,c['meter']*m)).imag)
        shared=float(np.vdot(free,unit(psi,c['meter']*(m-n))).imag)
        val=0. if rival else shared-local
    if kind=='covar':val=0. if rival else float(P@(m*n)-(P@m)*(P@n))
    return val,{'mean_left_flux':float(P@m),'mean_right_flux':float(P@n),'mean_field_energy':float(P@valE),'boundary_weight':float(P@(np.max(abs(E),axis=1)==3))}

def strip(s,c,variant,rival):
    extent=24;step=c['step'];imp=c['impedance'];freq1=c['omega1']
    # The one-mode ring calibration determines wave speed in this fixed spatial registry.
    speed=freq1*step/(2*math.sin(math.pi/extent));alpha=speed/imp;beta=speed*imp
    k=2*math.pi*s['mode']/extent;d=s['detector'];t=s['time'];amp=s['amplitude']
    if variant=='forecast':
        w=2*speed*math.sin(k/2)/step
        if rival:w=s['mode']*freq1
        # B evolves with curl E and coefficient alpha. For continuum rival B/E mode amplitude
        # is fixed from one-mode impedance; endpoint coordinates use staggered grid centers.
        val=amp/imp*math.sin(k*(d+.5))*math.sin(w*t)
        return val,{}
    alpha=1.22/1.4;beta=1.22*1.4
    E=amp*np.cos(k*np.arange(extent));y=np.r_[E,np.zeros(extent)]
    def f(tt,z):
        e,b=np.split(z,2)
        return np.r_[beta*(np.roll(b,1)-b)/step,alpha*(e-np.roll(e,-1))/step]
    sol=solve_ivp(f,(0,t),y,method='DOP853',rtol=1e-12 if variant=='fine' else 1e-9,atol=1e-14 if variant=='fine' else 1e-11)
    if not sol.success:raise ValueError(sol.message)
    e,b=np.split(sol.y[:,-1],2)
    return float(b[d]),{'discrete_energy_drift':float(np.sum(e**2/beta+b**2/alpha)-np.sum(E**2/beta))}
def score(kind,s,c,mode):
    return (strip(s,c,'forecast',mode=='rival') if kind=='strip' else compact(kind,s,c,'forecast',mode=='rival'))[0]
def observe(kind,s,c,refine=False):
    var='fine' if refine else 'base'
    return strip(s,c,var,False) if kind=='strip' else compact(kind,s,c,var,False)

"""Compact U(1) ring with a charged particle, electric strings, and magnetic plaquette."""
from functools import lru_cache
import itertools,math
from collections import deque
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import expm_multiply

def bkg(n):return 1 if n==1 else 5
def hop_allowed(mask,i,k):return bool(mask&(1<<i)) and not mask&(1<<k)
def with_charge(mask,i,k):return mask^(1<<i)^(1<<k)
def reduced_labels(n,L):
    bg=bkg(n);out=[]
    for mask in range(16):
        if mask.bit_count()!=n:continue
        delta=[((mask>>i)&1)-((bg>>i)&1) for i in range(4)]
        for m in range(-L,L+1):
            E=tuple(m-sum(delta[:i+1]) for i in range(4))
            if min(E)>=-L and max(E)<=L:out.append((mask,E))
    return out
def full_labels(n,L):
    bg=bkg(n);out=[]
    # Independently enumerate every electric register record and test local Gauss.
    for E in itertools.product(range(-L,L+1),repeat=4):
        occup=[int(bool(bg&(1<<i)))+E[i-1]-E[i] for i in range(4)]
        if min(occup)>=0 and max(occup)<=1 and sum(occup)==n:
            out.append((sum(v*(1<<i) for i,v in enumerate(occup)),E))
    return out
@lru_cache(maxsize=12)
def geom(n,L,full,fermion=False):
    lab=full_labels(n,L) if full else reduced_labels(n,L)
    idx={key:i for i,key in enumerate(lab)};D=len(lab)
    links=[np.zeros((D,D)) for _ in range(4)];loop=np.zeros((D,D))
    for j,(mask,E) in enumerate(lab):
        if full:
            dest=idx.get((mask,tuple(x+1 for x in E)))
        else:
            # In the independent reduced basis m=E_last. W increments the winding label.
            dest=next((d for d,(a,el) in enumerate(lab) if a==mask and el[-1]==E[-1]+1),None)
        if dest is not None:loop[dest,j]=1
        for i in range(4):
            k=(i+1)%4
            if not hop_allowed(mask,i,k):continue
            new=with_charge(mask,i,k)
            if full:
                eis=list(E);eis[i]+=1;dest=idx.get((new,tuple(eis)))
            else:
                target_m=E[-1]+(i==3)
                dest=next((a for a,(b,el) in enumerate(lab) if b==new and el[-1]==target_m),None)
            if dest is not None:
                sign=(-1)**sum(bool(mask&(1<<r)) for r in range(min(i,k)+1,max(i,k))) if fermion else 1
                if full and fermion:
                    sign=(-1)**((mask&((1<<i)-1)).bit_count()+((mask^(1<<i))&((1<<k)-1)).bit_count())
                links[i][dest,j]=sign
    Es=np.array([E for m,E in lab]);occ=np.array([[(m>>i)&1 for i in range(4)] for m,E in lab])
    return lab,idx,links,loop,Es,occ
def state(lab,idx,n,s):
    mask=s.get('mask',bkg(n));v=np.zeros(len(lab),complex)
    for winding,ar,ai in s['field']:
        j=next(j for j,(m,E) in enumerate(lab) if m==mask and E[-1]==winding)
        v[j]=ar+1j*ai
    return v/np.linalg.norm(v)
def prop(H,v,t,h,variant):
    if not t:return v.copy()
    if variant=='forecast':
        a,Q=np.linalg.eigh(H);return Q@(np.exp(-1j*a*t/h)*(Q.conj().T@v))
    if variant=='fine':return expm_multiply(-1j*t*H/h,v,traceA=-1j*t*np.trace(H)/h)
    return expm(-1j*t*H/h)@v
def system(s,c,kind,rival,variant):
    full=variant!='forecast';n=s.get('n',1);L=3
    lab,idx,T,W,E,occ=geom(n,L,full,s.get('fermion',False) and not (rival and kind=='exchange'))
    v=state(lab,idx,n,s);v0=v.copy()
    h=.9 if full else c['refE']*c['refT']/c['refPhi'];scale=s.get('ratio',1.)
    h*=scale
    K=c['K']*scale;J=c['J']*scale*s.get('material',1.);chi=c['chi']*scale
    realW=(W+W.T)/2; ee=E[:,0]**2; total=np.sum(E**2,axis=1); diag=.5*chi*total
    adj=np.sum(occ*np.roll(occ,1,axis=1),axis=1);bias=s.get('bias', [0]*4)
    U=scale*s.get('U',0.)
    diag=diag+U*adj+scale*(occ@np.array(bias))
    B=np.diag(diag).astype(complex)
    for j in range(4):
        z=np.exp(1j*s.get('twist',0.)*(j==3)); B-=J*s.get('edge_gain',[1]*4)[j]*s.get('hop',0)*(z*T[j]+z.conjugate()*T[j].T)
    B-=K*s.get('mag',1.)*realW
    return lab,T,W,E,occ,v,B,h,diag,realW

def calc(kind,s,c,mode):
    rival=mode=='rival';var=mode if mode in ('base','fine') else 'forecast'
    if kind=='impulse' and mode=='candidate':s=dict(s,ratio=1.)
    lab,T,W,E,occ,v,H,h,diag,R=system(s,c,kind,rival,var);v0=v.copy();t=s['time'];n=2
    adj=np.sum(occ*np.roll(occ,1,axis=1),axis=1);scale=s.get('ratio',1.)
    if kind in ('exchange','action'):
        if kind=='action':
            # Reference atom signals equal left/right occupation on its first calibrated transfer.
            from scipy.optimize import brentq
            g=c['J_ref']*s['ref_material'];hA=c['refE']*c['refT']/c['refPhi']
            if var=='forecast':t=math.pi*hA/(4*g)
            else:
                raw=np.array([[0,-g],[-g,0.]])
                def trigger(x):
                    return abs(expm(-1j*x*raw/.9)[1,0])**2-.5
                t=brentq(trigger,0.,1.25*.9/g,xtol=1e-13)
            if rival:h*=1+.45*(s['material']-1)
        D=np.diag(c['meter']*adj)
        v=prop(H,v,t,h,var);probe=prop(H+D,v0,t,h,var)
        val=float(np.vdot(v,probe).imag)
    if kind=='pair':
        if rival:
            initial=((abs(v)**2)@occ);mean=np.roll(initial,1)+np.roll(initial,-1)
            H=H+np.diag(s['U']*(occ@mean-adj))
        v=prop(H,v,t,h,var)
        val=float((abs(v)**2)@adj)
    if kind=='feedback':
        mid=prop(H,v,t/2,h,var);cohorts=[mid*(occ[:,0]==d) for d in (0,1)]
        probs=[np.vdot(z,z).real for z in cohorts];val=0.
        for d,z in enumerate(cohorts):
            for ctrl in ((0,1) if rival else (d,)):
                phase=(2*ctrl-1)*s['feedback_angle']
                z2=prop(H,z*np.exp(1j*phase*occ[:,2]),t/2,h,var)
                val+=(probs[ctrl] if rival else 1.)*float((abs(z2)**2)@np.sum(E**2,axis=1))
        val*=c['chi']/2
        # Separate unsorted state components are traced; do not use a conditional ensemble for the primary.
        v=mid
    if kind=='impulse':
        slope=c['slope']*scale
        if var=='forecast':
            ev,Q=np.linalg.eigh(H);z=Q.conj().T@v
            gap=(ev[:,None]-ev[None,:])*t/h
            integ=t*np.exp(.5j*gap)*np.sinc(gap/(2*np.pi))
            val=float(np.sum((np.conj(z)[:,None]*z[None,:])*(Q.conj().T@R@Q)*integ).real*slope)
            v=prop(H,v,t,h,var)
        else:
            def rhs(u,y):
                q=y[:-1];return np.r_[(-1j/h)*(H@q),slope*np.vdot(q,R@q).real]
            sol=solve_ivp(rhs,(0,t),np.r_[v,0.],method='DOP853',rtol=2e-12 if var=='fine' else 1e-9,atol=1e-13 if var=='fine' else 1e-11)
            if not sol.success:raise RuntimeError(sol.message)
            val=float(sol.y[-1,-1].real);v=sol.y[:-1,-1]
    aux={'gate':float(t),'mean_adjacent_pair':float((abs(v)**2)@adj),'winding_phase_quadrature':float(np.vdot(v,W@v).imag),'boundary_probability':float(sum(abs(v[j])**2 for j,(_,e) in enumerate(lab) if max(abs(x) for x in e)==3)),'fermion_count':2}
    if kind=='feedback':aux['before_feedback_site0_outcome_probability']=float(probs[1])
    return val,aux
def score(kind,s,c,mode):return calc(kind,s,c,mode)[0]
def observe(kind,s,c,refine=False):return calc(kind,s,c,'fine' if refine else 'base')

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
    K=c['K']*scale;J=c['J']*scale;chi=c['chi']*scale
    realW=(W+W.T)/2; ee=E[:,0]**2; total=np.sum(E**2,axis=1); diag=.5*chi*total
    adj=np.sum(occ*np.roll(occ,1,axis=1),axis=1);bias=s.get('bias', [0]*4)
    U=scale*s.get('U',0.)
    diag=diag+U*adj+scale*(occ@np.array(bias))
    B=np.diag(diag).astype(complex)
    for j in range(4):
        z=np.exp(1j*s.get('twist',0.)*(j==3)); B-=J*s.get('hop',0)*(z*T[j]+z.conjugate()*T[j].T)
    B-=K*s.get('mag',1.)*realW
    return lab,T,W,E,occ,v,B,h,diag,realW
def calc(kind,s,c,mode):
    rival=mode=='rival';var=mode if mode in ('base','fine') else 'forecast'
    lab,T,W,E,occ,v,H,h,diag,R=system(s,c,kind,rival,var);v0=v.copy();t=s['time'];F=s['force'];n=s.get('n',1)
    def expect(v,z):return float(np.vdot(v,z@v).real)
    if kind=='spring':
        M=s['mass'];k=c['spring'];beta=c['slope'];initial=expect(v,R)
        def f(tt,y):
            psi=y[:-2];q=y[-2].real
            stress=initial if rival else expect(psi,R)
            return np.r_[-1j*(H@psi-beta*q*(R@psi))/h,y[-1],(F-k*q+beta*stress)/M]
        sol=solve_ivp(f,(0,t),np.r_[v,0.,0.],method='RK45' if var=='forecast' else 'DOP853',rtol=3e-11 if var=='fine' else 3e-9,atol=1e-12)
        if not sol.success:raise ValueError(sol.message)
        q=sol.y[-2,-1].real;v=sol.y[:-2,-1];val=c['rest']+q
    elif kind=='ramsey':
        D=np.diag(c['meter']*E[:,0]**2)
        if rival:
            val=float(-np.imag(np.vdot(v,np.exp(1j*t*np.diag(D)/h)*v)))
        else:
            v=prop(H,v,t,h,var);b=prop(H+D,v0,t,h,var);val=float(np.vdot(v,b).imag)
    elif kind=='wilson':
        v=prop(H,v,t,h,var);forward=v.copy()
        for i in ([0,1,2,3] if s['direction']>0 else [3,2,1,0]):
            forward=prop(T[i]+T[i].T,forward,math.pi/2,1.,var)
        if not rival:val=float(np.vdot(v,forward).imag)
        else:
            # Number dephasing at pre-interferometer entry; retain each winding population.
            z=0j
            for i0 in np.flatnonzero(abs(v)>1e-14):
                state0=np.eye(1,len(v),i0,dtype=complex).ravel();f0=state0
                for i in ([0,1,2,3] if s['direction']>0 else [3,2,1,0]):
                    f0=prop(T[i]+T[i].T,f0,math.pi/2,1.,var)
                z+=abs(v[i0])**2*np.vdot(state0,f0)
            val=float(z.imag)
    elif kind=='arrival':
        # Compare a closed two-path return with a real mid-course site measurement.
        v=prop(H,v,t/2,h,var);work=[]
        if rival:
            for j in range(4):
                if np.any(abs(v*occ[:,j])>1e-13):work.append(prop(H,v*occ[:,j],t/2,h,var))
        else:work=[prop(H,v,t/2,h,var)]
        val=float(sum(np.sum(abs(w)**2*occ[:,2]) for w in work));v=work[0]
    elif kind=='faraday':
        if rival:
            # Remove prepared relative phases; evolve every occupied electric history.
            val=0.
            for i in np.flatnonzero(abs(v0)>1e-12):
                w=prop(H,np.eye(1,len(v0),i,dtype=complex).ravel(),t,h,var)
                val+=abs(v0[i])**2*float((abs(w)**2)@np.mean(E,axis=1))
        else:
            v=prop(H,v,t,h,var);val=float((abs(v)**2)@np.mean(E,axis=1))
    else:raise ValueError(kind)
    aux={'electric_energy':float(.5*c['chi']*((abs(v)**2)@np.sum(E**2,axis=1))),'boundary_probability':float(sum(abs(v[j])**2 for j,(_,e) in enumerate(lab) if max(abs(x) for x in e)==3)),'gauss_residual':float(max(abs(e[(i-1)%4]-e[i]-((m>>i)&1)+((bkg(n)>>i)&1)) for m,e in lab for i in range(4)))}
    return val,aux
def score(kind,s,c,mode):return calc(kind,s,c,mode)[0]
def observe(kind,s,c,refine=False):return calc(kind,s,c,'fine' if refine else 'base')

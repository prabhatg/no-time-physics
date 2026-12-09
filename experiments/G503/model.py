"""Two distinguishable material emitters and a finite quantized field mode."""
import math
import numpy as np
from scipy.linalg import expm
N=7
def idx(a,b,n):return (2*a+b)*N+n
def density(kind,s,product=False):
    rho=np.zeros((4*N,4*N),complex)
    if kind=='correlation':
        lo,hi=s['photons']
        if product: prep=[(a,n,.25) for a in ['e','g'] for n in (lo,hi)]
        else:prep=[('e',hi if s['parity']>0 else lo,.5),('g',lo if s['parity']>0 else hi,.5)]
    else:prep=[(s['A'],s['n'],1.)]
    for a,n,weight in prep:
        v=np.zeros(4*N,complex)
        av={'e':[0,1],'g':[1,0],'+':[2**-.5,2**-.5]}[a];bv={'e':[0,1],'g':[1,0],'+':[2**-.5,2**-.5]}[s['B']]
        for aa in (0,1):
            for bb in (0,1):v[idx(aa,bb,n)]=av[aa]*bv[bb]
        rho+=weight*np.outer(v,v.conj())
    return rho
def operators():
    eye=np.eye(2);p=np.diag([0.,1.]);x=np.array([[0,1],[1,0]],complex);y=np.array([[0,-1j],[1j,0]])
    return [np.kron(np.kron(a,b),np.eye(N)) for a,b in [(p,eye),(eye,p),(x,eye),(y,eye)]]
PA,PB,XA,YA=operators()
def pulses(s,c,kind,rival,reference,refine):
    base=c['reference_gap']*c['reference_gate']/c['reference_phase'] if not reference else .9
    rho=density(kind,s,product=(rival and kind=='correlation'))
    for j,(atom,area,phase) in enumerate(s['contacts']):
        # Area is the signed gate duration; optical phase is in radians.
        dip=c['gA'] if atom=='A' else c['gB']
        if atom=='B':dip*=s['material']
        if reference:
            lowering=np.array([[0.,1.],[0.,0.]]);eye=np.eye(2);an=np.diag(np.sqrt(np.arange(1,N)),1)
            atom_lower=np.kron(lowering,eye) if atom=='A' else np.kron(eye,lowering)
            term=np.kron(atom_lower,an.T)*np.exp(1j*phase)*dip
            H=term+term.conj().T
            if refine:
                vals,vecs=np.linalg.eigh(H);u=(vecs*np.exp(-1j*area*vals/base))@vecs.conj().T
            else:u=expm(-1j*area*H/base)
        else:
            u=np.eye(4*N,dtype=complex)
            for other in (0,1):
                for n in range(N-1):
                    i=idx(1,other,n) if atom=='A' else idx(other,1,n)
                    k=idx(0,other,n+1) if atom=='A' else idx(other,0,n+1)
                    mag=1 if rival and kind in ('ladder','double') else math.sqrt(n+1)
                    a=area*dip*mag/base
                    u[i,i]=u[k,k]=math.cos(a);u[k,i]=-1j*np.exp(1j*phase)*math.sin(a);u[i,k]=-1j*np.exp(-1j*phase)*math.sin(a)
        rho=u@rho@u.conj().T
        if kind=='echo' and rival and j==0:
            # Unread field number condition between visits, conserving energy.
            ns=np.arange(4*N)%N;rho=np.where(ns[:,None]==ns[None,:],rho,0)
        if kind=='meter' and j==0 and s['eta']>0 and not rival:
            eta=s['eta']
            if reference:
                out=0*rho
                for sig in [-1,1]:
                    op=np.diag(np.sqrt((1+sig*eta*(1-2*np.diag(PA)))/2))
                    out+=op@rho@op.conj().T
                rho=out
            else:
                a=np.arange(4*N)//(2*N)
                rho*=np.where(a[:,None]==a[None,:],1.,math.sqrt(1-eta**2))
    return rho
def read(rho,kind):
    pop=np.real(np.diag(rho));n=np.arange(4*N)%N
    aux={'emitter_A':float(np.trace(PA@rho).real),'emitter_B':float(np.trace(PB@rho).real),'field_quanta':float(pop@n),'total_excitations':float(pop@(n+np.diag(PA)+np.diag(PB))), 'top_weight':float(pop[n==N-1].sum())}
    if kind=='correlation':v=aux['emitter_A']
    if kind=='ladder':v=aux['emitter_B']
    if kind=='echo':v=np.trace(XA@rho).real.item()
    if kind=='double':v=float(pop@(n*(n-1)/2))
    if kind=='meter':v=float(pop@((-1.)**n))
    return v,aux
def score(kind,s,c,mode):return read(pulses(s,c,kind,mode=='rival',False,False),kind)[0]
def observe(kind,s,c,refine=False):return read(pulses(s,c,kind,False,True,refine),kind)

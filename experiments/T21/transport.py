"""Timed terminal first-click propagation, independently assembled matrix balance."""
import numpy as np
from scipy.linalg import eigh, expm, solve_continuous_lyapunov


def settings(length,kind):
    if kind == "uneven":
        return (np.resize([.85,1.15,.70,1.30],length),
                np.resize([.25,-.15,0.,.10],length+1),1.40)
    return np.ones(length),np.zeros(length+1),(.35 if kind=="slow" else 1.)


def timed_gate(mark):
    if mark==".":
        return np.eye(3,dtype=complex)
    j = {"A":1,"B":2}[mark]
    generator=np.zeros((3,3))
    generator[0,j]=generator[j,0]=1.
    angle=np.arctan2(3.,4.) if mark=="A" else np.arctan2(5.,12.)
    return expm(-1j*angle*generator)


def timed_matrix(word,hops,onsite,mode):
    # Units J=ℏ=1. Position-major order. Edges carry the entire unitary.
    n=len(word)+1
    h=np.kron(np.diag(onsite),np.eye(3)).astype(complex)
    product=np.eye(3,dtype=complex)
    for i,(mark,w) in enumerate(zip(word,hops)):
        g=timed_gate(mark)
        lo,hi=slice(3*i,3*i+3),slice(3*i+3,3*i+6)
        h[hi,lo]=-w*g
        h[lo,hi]=-w*g.conj().T
        product=g@product
    if mode!="chain":
        short={"consistent":product,"sign":-product,"identity":np.eye(3)}[mode]
        h[-3:,:3]=-1.5*short
        h[:3,-3:]=-1.5*short.conj().T
    return h


def explicit_balance_gate(mark):
    g=np.eye(3,dtype=complex)
    if mark!=".":
        j,c,d=(1,4/5,3/5) if mark=="A" else (2,12/13,5/13)
        g[0,0]=g[j,j]=c
        g[0,j]=g[j,0]=-1j*d
    return g


def balance(word,hops,onsite,kappa,mode):
    # Independent construction. Internal-major basis, reversed spatial numbering,
    # forward and adjoint matrix elements inserted by enumerating each transition.
    n=len(word)+1
    terminal=[j*n for j in range(3)]
    initial=n-1
    h=np.diag(np.tile(onsite[::-1],3)).astype(complex)
    def join(old,new,w,gate):
        for j in range(3):
            for k in range(3):
                a,b=old+j*n,new+k*n
                val=-w*gate[k,j]
                h[b,a]+=val
                h[a,b]+=val.conjugate()
    product=np.eye(3,dtype=complex)
    for i,(label,strength) in enumerate(zip(word,hops)):
        gate=explicit_balance_gate(label)
        product=gate@product
        join(n-1-i,n-2-i,strength,gate)
    if mode!="chain":
        if mode=="identity":
            gate=np.eye(3)
        else:
            gate=-product if mode=="sign" else product
        join(n-1,0,1.5,gate)
    energies,vectors=eigh(h)
    groups=np.split(np.arange(3*n),np.flatnonzero(np.diff(energies)>1e-10)+1)
    bright=[]
    for group in groups:
        space=vectors[:,group]
        _,s,vh=np.linalg.svd(space[terminal],full_matrices=False)
        bright.append(space@vh[s>1e-10].conj().T)
    basis=np.column_stack(bright)
    det=basis[terminal]
    launch=basis[initial].conj()
    dark=1-np.vdot(launch,launch).real
    k=-1j*basis.conj().T@h@basis-(kappa/2)*det.conj().T@det
    if np.max(np.linalg.eigvals(k).real)>=0:
        raise ArithmeticError("Projected balance includes nondecaying modes")
    x=solve_continuous_lyapunov(k,-np.outer(launch,launch.conj()))
    deposited=kappa*det@x@det.conj().T
    return deposited,dark,x.trace().real/deposited.trace().real


def integrate(word,hops,onsite,kappa,mode,dark):
    h=timed_matrix(word,hops,onsite,mode)
    k=-1j*h
    terminal=np.arange(len(h)-3,len(h))
    k[terminal,terminal]-=kappa/2
    # Integrate the launch density over the first unit. Double exact semigroup
    # intervals thereafter. Every return to an earlier progress site is retained.
    x=np.zeros_like(k)
    nodes,weights=np.polynomial.legendre.leggauss(16)
    for node,w in zip(nodes,weights):
        psi=expm(k*((node+1)/2))[:,0]
        x+=w/2*np.outer(psi,psi.conj())
    step=expm(k)
    tails=[]
    for e in range(21):
        t=2**e
        survival=np.vdot(step[:,0],step[:,0]).real
        d=kappa*x[-3:,-3:]
        m=d.trace().real
        # Integration by parts yields the first moment of the finite click measure.
        mean=(x.trace().real-t*survival)/m if m>1e-12 else None
        tails.append(dict(t=t,survival=survival,bright_remaining=survival-dark,
                          mass=m,conditional_mean=mean))
        if (t>=64 and survival-dark<=1e-11) or e==20:
            return d,mean,tails
        x+=(step@x)@step.conj().T
        step=step@step
    raise AssertionError("Dyadic cap bypassed")


def scalar_benchmark(hops,onsite,kappa,mode):
    if mode=="identity":
        return None,None
    n=len(onsite)
    h=np.diag(onsite).astype(complex)
    for i,hopping in enumerate(hops):
        h[i,i+1]=h[i+1,i]=-hopping
    if mode!="chain":
        h[0,-1]=h[-1,0]=1.5 if mode=="sign" else -1.5
    k=-1j*h
    k[-1,-1]-=kappa/2
    launch=np.eye(n)[:,0]
    x=solve_continuous_lyapunov(k,-np.outer(launch,launch))
    m=kappa*x[-1,-1].real
    return m,x.trace().real/m

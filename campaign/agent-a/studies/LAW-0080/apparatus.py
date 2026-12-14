"""Synthetic issuer. No import of the forecasting or scoring code."""
import numpy as np
from itertools import product
from math import pi
def echo(edges):
    tags=[]
    for u,v in zip(range(len(edges)),range(1,len(edges)+1)):
        tags.append((u,v))
    tags += [(v,u) for u,v in reversed(tags)]
    return dict(tags=tags,span=abs(sum(edges)))

def issue(case,typ=np.complex128):
    a,b,h,m,k,r,c,n=case
    p={'clean':[1,0,0],'dark':[1/3]*3,'bath':[.5,.25,.25]}[m]
    probs=np.outer(p,p)
    for i,j in product(range(3),repeat=2):
        probs[i,j]+=r*(2 if (i+j)%3==k else -1)/16
    assert probs.min()>=0 and abs(probs.sum()-1)<1e-14
    def phase(q): return typ(np.cos(q)+1j*np.sin(q))
    def splitter(v):
        w=np.sqrt(1-v*v)
        return np.array([[1,0,0],[0,v,-w],[0,w,v]],dtype=typ)
    def gate(q): return np.diag(np.array([1,phase(q),1],dtype=typ))
    def rho(x): return np.outer(x,x.conj())
    K=np.kron
    I=np.eye(3,dtype=typ)
    init=np.array([1,1,0],dtype=typ)/np.sqrt(typ(2))
    bell=np.array([1,0,0,1],dtype=typ)/np.sqrt(typ(2))
    joint=np.zeros((9,9),dtype=typ)
    single=np.zeros((2,3,3),dtype=typ)
    double=np.zeros_like(single)
    flags=np.zeros((2,2))
    basis=np.eye(2,dtype=typ)
    ops=[basis[::-1],np.diag([typ(1),typ(-1)])]
    residual=0.
    def check(x):
        nonlocal residual
        residual=max(residual,float(np.max(np.abs(x))))
    # Sharp source register, remaining charge and occupied internal ports.
    for ledger in [[(2,0,0),(1,1,0),(0,1,1)],[(2,0,0),(0,0,2)]]:
        assert all(sum(row)==2 and min(row)>=0 for row in ledger)
    for (i,j),w in np.ndenumerate(probs):
        if not w: continue
        f,g=2*pi*i/3,2*pi*j/3
        L,R=gate(f)@gate(a),gate(g)@gate(b)
        U,V=K(L,I),K(I,R)
        check(U@V-V@U)
        beam=splitter(h)
        for idx,M in enumerate([L,R]):
            single[idx]+=w*rho(beam@M@init)
        # Remote input in R or S. Partial traces before any common gate.
        for remote in I[:2]:
            for idx,src in enumerate([K(init,remote),K(remote,init)]):
                state=(K(beam,beam)@U@V@src).reshape(3,3)
                if idx: state=state.T
                check(state@state.conj().T-rho(beam@[L,R][idx]@init))
        J=np.eye(9,dtype=typ)
        J[4,4]=phase(c)
        W=J@V@U
        out=K(beam,beam)@W@K(init,init)
        check(np.vdot(out,out)-1)
        joint+=w*rho(out)
        for q in (1,2):
            M=gate(q*g)@gate(2*b)@gate(q*f)@gate(2*a)
            y=splitter(h*h)@M@init
            check(np.vdot(y,y)-1)
            double[q-1]+=w*rho(y)
            T=K(np.diag([W[4,4],M[1,1]]),basis)
            for l,op in enumerate(ops):
                O=K(op,basis)
                dark=(T@O@bell-O@T@bell)*typ(.5)
                flags[q-1,l]+=w*np.vdot(dark,dark).real
    # Difference of plus and minus port probabilities at quadratures 0,π/2.
    def read(mat,i,j,scale):
        x,y=np.eye(len(mat),dtype=typ)[[i,j]]
        def diff(t):
            z=phase(t)*x
            return sum(s*np.vdot(y+s*z,mat@(y+s*z)).real/2 for s in (1,-1))
        return complex(diff(0),diff(pi/2))*scale/2
    for mat in [joint,*single,*double]: check(mat.trace()-1)
    return dict(A=read(single[0],1,0,2),C=read(single[1],1,0,2),
      branches=[float(4*joint[0,0].real)]+[read(joint,i,0,4) for i in (1,3,4)],
      D=read(joint,3,1,4),S=read(joint,4,0,4),
      H1=read(double[0],1,0,2),H2=read(double[1],1,0,2),
      failA=float(single[0,2,2].real),failC=float(single[1,2,2].real),
      failPair=float(sum(joint[i,i].real for i in [2,5,6,7,8])),
      failB=float(double[1,2,2].real),failRival=float(double[0,2,2].real),
      flags=flags.tolist(),check=residual,echo=echo([1]*n),
      fold=echo([1,1,-1,1,1]) if n==5 else None,table=probs.tolist())

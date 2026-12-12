"""Direct network with a reference and a coherent order flag."""
import numpy as np
import sys
from pathlib import Path

I=np.eye(2,dtype=complex)
X=I[::-1].copy()
Z=np.diag([1.,-1.])
Y=1j*X@Z
P=[I,X,Y,Z]
phi=I.reshape(-1)/np.sqrt(2)

def devices():
    for j in range(1,13):
        weights=np.array([1+(3*j+5*k)%11 for k in range(4)])
        ops=[]
        for k,w in enumerate(weights/weights.sum()):
            q=(1+j%3,k-1,(j*k)%5-2,(j+k)%4)
            ops.append(np.sqrt(w)*(q[0]*I+1j*sum(a*b for a,b in zip(q[1:],P[1:])))/np.linalg.norm(q))
        yield ops
    for w in [*np.eye(4),[.25]*4,[.5,0,0,.5],[.5,.25,0,.25],[.75,0,.25,0]]:
        yield [np.sqrt(a)*b for a,b in zip(w,P)]

def measure(ops):
    V=np.vstack(ops)
    assert np.linalg.norm(V.conj().T@V-I)<1e-12
    d=len(ops)
    assert np.array_equal((20*np.eye(2*d))@V,V@(20*I)) or np.allclose((20*np.eye(2*d))@V,V@(20*I))
    state=np.kron(V,I)@phi
    infidelity=1-np.linalg.norm(state.reshape(d,4)@phi)**2
    probs=[]
    ordinary=[]
    for gate in [X,Y,Z]:
        path0=np.kron(V,I)@np.kron(gate,I)@phi
        path1=np.kron(np.eye(d),np.kron(gate,I))@state
        antisymmetric=(path0-path1)/2
        probs.append(np.vdot(antisymmetric,antisymmetric).real)
        norms=[]
        for op in P:
            channel=lambda A:sum(K@A@K.conj().T for K in ops)
            norms.append(np.linalg.norm(channel(gate@op@gate)-gate@channel(op)@gate))
        ordinary.append(max(norms))
    return probs,[infidelity,*ordinary]

def unit(x):return (1+1j*x)/(1-1j*x)
def issue(root):
    packets,refs=zip(*(measure(ops) for ops in devices()))
    a_mark=[]
    outcomes=[]
    for j in range(1,7):
        a=(j+1)/13
        for context in (False,True):
            u,v=unit(a),unit(-a/3)
            b=u*v*(unit(.2) if context else 1)
            pair=u*v*(unit(.2) if context else 1)
            q,t=measure([np.diag([pair,b])])
            a_mark.append([u,v])
            outcomes.append([b,*q,t[0]])
    np.savez_compressed(root/'flags.npz',dark=packets,A=a_mark)
    np.savez_compressed(root/'hidden.npz',target=refs,context=outcomes)

if __name__=='__main__':issue(Path(sys.argv[1]))

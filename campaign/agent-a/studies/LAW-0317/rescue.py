from itertools import permutations
from fractions import Fraction as F
import numpy as np
from capacity import graph
def daggers():
    score=F(0);both=F(0);case=None
    for p in permutations(range(1,7)):
        E=list(zip(*graph(p)));Q=[[(0,)]]
        for j in range(1,8):Q.append([x+(j,) for i,b in E if b==j for x in Q[i]])
        A=Q[-1]
        if len(A)<2:continue
        signs={i:(-1 if sum(a==i for a,b in E)>1 else 1) for i in range(1,7)}
        for x,y in permutations(A,2):
            common=set(x[1:-1])&set(y[1:-1])
            w=F(1,720*len(A)*(len(A)-1))
            idx=sum(signs[i] for i in common)
            score+=w*F([0,1,2,1][idx%4],2)
            both+=w*F([0,1,2,1][len(common)%4],2)
            if case is None and idx==0 and len(common)==2:case=p,x,y
    assert both==F(17681,43200) and score==F(91909,302400)
    print('baseline rival witness',both,score,case)
daggers()
# Explicit charges: full arms ordered 0,+,- each. Input vacuum,+,-.
eye=np.eye(9)
V=np.stack([eye[0],(eye[3]+eye[1])/np.sqrt(2),(eye[6]+eye[2])/np.sqrt(2)],1)
q=np.array([0,1,-1]);Q=np.add.outer(q,q).reshape(-1)
assert np.allclose(Q[:,None]*V,V*q)
assert np.allclose(V.T@V,np.eye(3))
W=np.stack([(eye[3]-eye[1])/np.sqrt(2),(eye[6]-eye[2])/np.sqrt(2),*eye[[4,5,7,8]]],1)
assert np.allclose(V@V.T+W@W.T,eye)
# On failure store the full missing mode and charge, return vacuum.
for a in range(6):
    assert np.allclose(Q*W[:,a],[1,-1,2,0,0,-2][a]*W[:,a])
def entropy(p):
    return -sum(t*np.log2(t) for t in (p,1-p) if t>1e-14)
for k in range(5):
    phi=np.pi*k/4
    for dual in (False,True):
        phase=np.exp(1j*phi*(np.repeat(q,3)+int(dual)*np.tile(q,3)))
        A=phase[:,None]*V
        ok=V.T@A;lost=W.T@A
        P=ok.conj().T@ok
        assert np.allclose(P+lost.conj().T@lost,np.eye(3))
        pred=1 if dual else np.cos(phi/2)**2
        assert np.allclose(P,np.diag([1,pred,pred]))
        print('pi/4 units',k,'common',dual,'P',round(pred,10),'bits',round(entropy(pred),10))
        for eta in (0,.5,1):
            # The record overlap eta is the only cross term.
            psi=np.zeros((9,2),complex)
            psi[3]=phase[3]*np.array([1,0])/np.sqrt(2)
            psi[1]=phase[1]*np.array([eta,np.sqrt(1-eta**2)])/np.sqrt(2)
            assert abs(np.linalg.norm(V.T@psi)**2-(1+eta*(1 if dual else np.cos(phi)))/2)<1e-12

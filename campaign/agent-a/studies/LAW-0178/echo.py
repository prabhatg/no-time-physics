"""Real graph updates. Phase from commutator evolution, power from independent kick and reverse."""
import numpy as np
from math import pi
def curl(q):
    return np.stack([np.roll(q[v],-1,u)-q[v]-np.roll(q[u],-1,v)+q[u] for u,v in [(1,2),(2,0),(0,1)]])/4
def adj(b):
    p=np.zeros_like(b)
    for d,(u,v) in enumerate([(1,2),(2,0),(0,1)]):
        p[v]+=np.roll(b[d],1,u)-b[d]
        p[u]-=np.roll(b[d],1,v)-b[d]
    return p/4
def mech(p,b):
    p=p-2*adj(b)
    return p,b+2*curl(p)
def H(p,b):return .5*np.sum(p*p+b*b-2*p*adj(b))
def check(L,multi):
    faces=np.zeros((3,L,L,L))
    faces[2,0,0,0]=1
    if multi:
        faces[0,0,0,0]=-1
        faces[1,1,1,0]=1
        faces[1,1,2,1]=-1
    J=4*adj(faces)
    assert np.max(abs(sum(np.roll(J[i],1,i)-J[i] for i in range(3))))==0
    p,b=J.copy(),np.zeros_like(J)
    # Coefficients of J·q_n under pullback, versus forward field evolution.
    Q,P=J.copy(),np.zeros_like(J)
    S=[];E=[]
    for n in range(22):
        S.append(.5*np.sum(P*J))
        E.append(H(p-J,b))
        assert abs(H(p,b)-.5*np.sum(J*J))<1e-10
        p,b=mech(p,b)
        P=P+2*Q
        Q=Q-2*adj(curl(P))
    print('L complex n S DeltaH inferred')
    assert max(map(abs,S))<16*pi
    for n in range(1,21):
        pred=S[1]-.5*(S[n+1]-S[n-1])
        assert abs(E[n]-pred)<1e-10
        if not multi and L==24 and n in [1,2,4,8]:
            assert abs(E[n]-{1:3.5,2:7.25,4:2.234375,8:3.86102294921875}[n])<1e-10
        print(L,int(multi),n,'%.10f %.10f %.10f'%(S[n],E[n],pred))
    if not multi:
        wrap=lambda x:(x+pi)%(2*pi)-pi
        assert abs(wrap(S[1])-wrap(S[2])/2-E[1])>6
if __name__=="__main__":
    for L in (7,13,24):
        for i in (False,True):check(L,i)
    L=24
    d=4*np.sin(pi*np.arange(L)/L)**2
    m=d[:,None,None]+d[None,:,None]
    t=(m+d[None,None,:])/16
    t[0,0,0]=.25
    w=2*np.arcsin(np.sqrt(t))
    modes=m/(2*np.sqrt(t*(1-t))*L**3)
    assert abs(np.sum(modes*np.sin(w))-4)<1e-10
    rival=2*np.sum(modes*w*(1-np.cos(w)))
    print('log n1 %.10f vs 2H=7'%rival)
    assert abs(rival-7)>.01

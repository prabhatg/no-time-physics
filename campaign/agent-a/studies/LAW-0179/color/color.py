import numpy as np
from scipy.linalg import expm
from math import pi,sqrt
from itertools import product
def generators(d):
    eye=np.eye(d)
    for a in range(1,d):
        for b in range(a):
            M=np.outer(eye[a],eye[b])
            yield (M+M.T)/2
            yield 1j*(M-M.T)/2
        yield np.diag([1]*a+[-a]+[0]*(d-a-1))/sqrt(2*a*(a+1))
# B should represent the cyclic forward difference (head minus tail)
B=np.kron(np.eye(3),np.roll(np.eye(4),1,axis=1)-np.eye(4))
lam,U=np.linalg.eigh(B.T@B)
S=(U*np.sqrt(np.maximum(lam,0)*(lam>1e-10)))@U.T
M=B@S
def modes(k):
    # oriented loop edge phases based at lower-left cube vertex
    R=np.zeros((12,3),complex)
    for i in range(3):
        x,y=(i+1)%3,(i+2)%3
        R[4*i:4*i+4,x]=[1,0,-np.exp(1j*k[y]),0]
        R[4*i:4*i+4,y]=[0,np.exp(1j*k[x]),0,-1]
    assert np.allclose(R.conj().T@R,4*np.eye(3))
    D=R.conj().T@M/4
    H=M.T@M-4*D.conj().T@D
    lam,U=np.linalg.eigh(H)
    assert lam.min()>-1e-10 and lam.max()<16+1e-10
    w=np.sqrt(np.where(lam>1e-10,lam,0))
    g2=2*abs(R[8:].sum(axis=0)@D@U)**2
    assert np.max(g2[w==0],initial=0)<1e-10
    return w,g2
for d in (2,3):
    T=list(generators(d))
    Gram=np.array([[np.trace(a@b)/d for b in T] for a in T])
    assert np.max(abs(Gram-np.eye(len(T))/(2*d)))<1e-12
    for i,row in enumerate(Gram):
        c=row[i].real
        print('SU',d,'index',i,'B %.9f I %.9f speed %.9f'%(c/8,c/2,sqrt((c/8)/(c/2))))
for ray in [[1,0,0],[1,1,1]]:
    k=2*pi*np.array(ray)/(128*np.linalg.norm(ray))
    w,_=modes(k)
    speed=w[w>0][:2]/np.linalg.norm(k)
    assert max(abs(2*speed-1))<.01
    print('ray',ray,'speeds %.9f %.9f'%tuple(speed))
L=8
t=np.array([0.,1.,2.,4.])
resp=np.zeros((2,len(t)))
maximum=0
for indices in product(range(L),repeat=3):
    k=np.array(indices)*2*pi/L
    w,g=modes(k)
    resp+=np.outer([1,np.cos(k[0])],(g@np.sinc(np.outer(w,t)/pi))*t)/L**3
    maximum=max(maximum,w.max())
print('maximum gap %.9f'%maximum)
assert maximum>2
for i in range(2):
    print('offset',i,'Abelian',*[round(float(v),9) for v in resp[i]])
    for d in (2,3):
        row=2*d*resp[i]
        print('SU',d,'each component',*[round(float(v),9) for v in row])
        assert row[0]==0 and max(abs(row))>1e-6
def diagnostics(W):
    d=len(W)
    return np.trace(W).real/d,(abs(np.trace(W))**2-1)/(d*d-1)
for j,T in enumerate(generators(3)):
    ang=.01*6*resp[1,1]
    f,a=diagnostics(expm(1j*ang*T))
    print('generator',j,'angle %.9f F %.11f adj %.11f ratio %.9f'%(ang,f,a,(1-a)/(1-f)))
    assert abs((1-a)/(1-f)-2.25)<.01
A,Bc=list(generators(3))[:2]
X,Y=expm(1j*pi*A),expm(1j*pi*Bc)
comm=X@Y@X.conj().T@Y.conj().T
for name,W in [('trivial',np.eye(3)),('center',np.eye(3)*np.exp(2j*pi/3)),('commutator',comm)]:
    print(name,'F %.9f adj %.9f'%diagnostics(W))
assert abs(diagnostics(comm)[0]+1/3)<1e-10
# Exact single-particle transport. Label of the occupied face is fixed.
H=np.roll(np.eye(4),1,axis=1)
H=-H-H.T
for time in [0,pi/4,pi/2,pi]:
    state=expm(-1j*time*H)[:,0]
    pop=abs(state)**2
    print('time %.9f'%time,'populations',*[round(float(v),9) for v in pop])
    assert abs(pop.sum()-1)<1e-12 and abs(pop[2]-np.sin(time)**4)<1e-12

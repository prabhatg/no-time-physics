# Agent B: rebuild A's six-coordinate block and test the secular quadratic and zero-point sum.
import numpy as np
cyc=[(0,1,2),(1,2,0),(2,0,1)]
def K6(k):
    q=2*np.sin(np.asarray(k)/2); d=q*q
    X=np.zeros((6,3))
    for i,a,b in cyc:
        X[i,i]=2*np.sqrt(4-(d[a]+d[b])/2)
        X[3+i,a]+=2*q[b]; X[3+i,b]+=2*q[a]
    return np.diag([4,4,4,16,16,16.])-X@X.T/4
def secular(u):
    return np.sort(np.roots([1,-(16-2*u),16*u]).real)
for k in [0.05,0.7,2.0,np.pi]:
    w2=np.sort(np.linalg.eigvalsh(K6([k,0,0])))
    print("axis k",k,"eig w^2",np.round(w2,10),"secular roots",np.round(secular(np.sin(k/2)**2),10))
k=2*np.pi/128
for kv,name in [([k,0,0],"axial"),([k,k,0],"face-diag"),([k,k,k],"body-diag")]:
    w2=np.sort(np.linalg.eigvalsh(K6(kv))); w=np.sqrt(np.clip(w2,0,None))
    kk=np.linalg.norm(kv); print(name,"lowest nonzero w/|k|",np.round(w[w>1e-9][:2]/kk,7))
def zp(L):
    ks=2*np.pi*np.arange(L)/L; tot=0.0; nz=0
    for kx in ks:
        for ky in ks:
            KK=np.array([K6([kx,ky,kz]) for kz in ks])
            w2=np.linalg.eigvalsh(KK); nz+=np.sum(np.abs(w2)<1e-10)
            tot+=np.sum(np.sqrt(np.clip(w2,0,None)))+6*L
    return 0.5*tot/L**3,nz
for L in [16,32,64]:
    print("L",L,"zero-point per cell (N=1)",*zp(L))

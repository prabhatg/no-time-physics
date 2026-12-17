from shared import get,covers
import numpy as np
for n in (128,256,512,1024):
    P,R=get(4,n,0)
    P=np.round(P,7)
    P[:,0]-=1
    i,j=np.where(covers(R))
    U=np.linalg.qr(np.c_[np.ones(n),P[:,0]])[0]
    def phase(A):
        G=U[i].T@(np.exp(1j*A)[:,None]*U[j])
        w,V=np.linalg.eigh(1j*(G-G.conj().T))
        assert w[0]<0<w[1]
        Z=V/np.sqrt(abs(w))
        return -np.arctan(np.linalg.eigvalsh(Z.conj().T@(G+G.conj().T)@Z)).sum()
    for h in (.05,.025):
        curv=[]
        for a,b in [(0,1),(1,2)]:
            p,q=P.T[[a,b]]
            A=(p[i]*q[j]-q[i]*p[j])/2
            curv.append((phase(h*A)+phase(-h*A)-2*phase(0*A))/h**2)
        print(n,h,*[round(x,8) for x in (*curv,curv[0]/curv[1])])

"""Trace square by expanding each spinor in 3 Laurent coefficients, then contracting."""
import numpy as np
from square import r,occupation,exterior
def hs(a,b,M):
    A,B=[np.fft.fft(exterior(12,n,s),axis=0)[[-1,0,1]]/12 for n,s in ((a,1),(b,-1))]
    q=occupation(a)[1][:,None,:]+occupation(b)[1][None,:,:]-2
    q[:,:,0]-=a+b-8
    ns=np.arange(-M,M+1)
    D=r**abs(q.cumsum(axis=-1)[None]+ns[:,None,None,None]).sum(axis=-1)
    d=ns[:,None]-ns[None,:]
    W=(1-r)/(1+r)
    G=np.zeros(d.shape,dtype=complex)
    for i in range(3):
        for u in range(3):
            F=(A[i]*A[u].conj())@D
            for j in range(3):
                for v in range(3):
                    T=F@(B[j]*B[v].conj()).T
                    G+=W**2*r**(abs(d-(i+j-2))+abs(d-(u+v-2)))*(D.reshape(len(ns),-1)@T.reshape(len(ns),-1).T)
    assert np.max(abs(G.imag))<1.e-13
    return G.real.sum()
if __name__=='__main__':
    for a,b,e in [(4,4,.18453),(5,4,.06815),(5,3,.18453),(6,2,.18453),(7,1,.18453),(8,0,.18453),(6,3,.06815),(7,2,.06815),(8,1,.06815)]:
        for M in (9,18):
            h=hs(a,b,M)
            print(a,b,M,'HS2 %.12g ratio %.8g'%(h,h/e**2))

"""Exploratory alignment by an internal clock with finite quantum memory of boundary increments."""
from relational import operators
import numpy as np
def run(L,n):
    ops,v,R=operators(L,0)
    t,w=np.polynomial.legendre.leggauss(n)
    t=6.5*(t+1);w=w/2
    A=[]
    for h in ops:
        e,W=np.linalg.eigh(h.toarray())
        A.append((np.exp(-1j*np.outer(t,e))*(v@W))@W.T/2)
    # Clock A plus-x outcome. Clock B and transport are still quantum.
    x=(A[0]+A[2])/np.sqrt(2); y=(A[1]+A[3])/np.sqrt(2)
    b=(x+y)/np.sqrt(2)
    den=x@x.conj().T+y@y.conj().T
    both=b@b.conj().T
    far=(x*R[1])@x.conj().T+(y*R[1])@y.conj().T
    out=[]
    for d in [0,.37,7]:
        # Orthogonal durable records, no coherent comparison of q.
        a,B,D=[(w@np.diag(mat)).real for mat in [den,both,far]]
        out.append([d,0,a,B/a,D/a])
        for spread in [.2,1.,np.inf]:
            # Real Gaussian clock-pointer overlap and an external coherent projection.
            delta=t[:,None]-t[None,:]
            gram=np.exp(-.5*(delta/spread)**2-1j*d*delta)*np.outer(w,w)
            a,B,D=[np.sum(gram*mat).real for mat in [den,both,far]]
            assert 0<a<=1 and 0<=B<=a and 0<=D<=a
            out.append([d,spread,a,B/a,D/a])
    return np.array(out)
if __name__=='__main__':
    a,b=run(2,192),run(2,320)
    print('max quadrature error',abs(a[:,2:]-b[:,2:]).max())
    print(b)
    np.savetxt('memory.csv',b,fmt='%.11g',delimiter=',',comments='',header='offset,pointer_width,p_A_and_selection,p_B_given_A_and_selection,p_far_given_A_and_selection')

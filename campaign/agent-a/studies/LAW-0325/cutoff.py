from base import *
from scipy.stats import sem
def regions(u,v,levels):
    n=len(u);p=np.argsort(u);u=u[p];v=v[p]
    I=(abs(u-.5)<.25)&(abs(v-.5)<.25)
    C=np.triu(v[:,None]<v,1).astype(float)
    D=.5*(C-C.T)
    E,U=np.linalg.eigh(D.T@D);E=np.sqrt(E.clip(0))
    R=[]
    for k in levels:
        coef=k**(-.25)
        A=U[:,E>=np.sqrt(n)*coef/(4*pi)]
        B=A[I];Z=(B*E[-A.shape[1]:]+1j*D[I]@A)@B.T/2
        R.append(entropy(Z,I,coef))
    return R
def warp(u,k):
    # Density factor at .25 via piecewise linear transport; pin outer and inner boundaries
    a=np.array([0,.15,.23,.25,.27,.35,1.])
    b=a.copy();b[2]=.25-.02/k;b[4]=.25+.02/k
    return np.interp(u,a,b)
def batch(n,h):
    g=np.random.default_rng(325700+n);A=[]
    for _ in range(h):
        u,v=draw(g,n,0,3)
        for k in [1.5,2.,4.]:
            w=warp(u,k)
            assert np.array_equal(w.argsort(),u.argsort()) and np.array_equal(abs(u-.5)<.25,abs(w-.5)<.25)
        row=regions(u,v,[1,1.5,2,4])
        u,v=draw(g,n,.9,3)
        row+=regions(u,v,[1,1.225**2])+regions(u,1-v,[1,.775**2])
        A.append(row)
    A=np.array(A);save('cut%d.dat'%n,A)
    G=np.c_[A[:,1:4]-A[:,:1],A[:,4]-A[:,6],A[:,5]-A[:,7]]
    print(n,'shifts and SE k1.5 k2 k4 curved bare local',fmt(*G.mean(0),*sem(G)),flush=True)
if __name__=='__main__':
    for n,h in zip([200,400,800,1600],[20,16,12,8]):batch(n,h)

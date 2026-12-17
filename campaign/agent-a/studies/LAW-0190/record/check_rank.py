"""Exploratory finite-matrix cross-check of continuum leakage and launch norm."""
from receiver import gl,np,brentq,scatter
from itertools import product
for m,ray in product([.1,.0125],[.5,2]):
    k,w=gl(8,m,np.pi)
    K=np.array(list(product(k,repeat=3)))
    weight=np.prod(np.array(list(product(w,repeat=3))),axis=1)
    def line(K):
        B=np.prod((2+np.cos(K))/3,axis=1)
        E=np.arccosh((3+2*m*m)/B-2)
        return E,2/(B*np.sinh(E))
    def bubble(P):
        u,y=line(K+[P/2,0,0])
        v,z=line(K-[P/2,0,0])
        return np.cosh(u+v),weight*y*z*np.sinh(u+v)
    E0=np.arccosh(1+2*m*m)
    x,a=bubble(0)
    g=1/((a/(x-1)).sum()+.5/np.pi**2)
    M=brentq(lambda r:1-g*(a/(x-np.cosh(r))).sum(),0,2*E0)
    P=ray*E0
    x,a=bubble(P)
    v=np.sqrt(a)
    evals,vec=np.linalg.eigh(np.diag(x)-g*np.outer(v,v))
    ec=2*line(np.array([[P/2,0.,0.]]))[0][0]
    energies=np.arccosh(evals)
    weights=(v@vec)**2/np.sinh(energies)
    norm=weights.sum()
    C=weights/norm
    assert 0<energies[0]<ec<=energies[1]
    bound=brentq(lambda e:1-g*(a/(x-np.cosh(e))).sum(),0,ec)
    r=1/(np.sinh(bound)*g*g*(a/(x-np.cosh(bound))**2).sum())
    assert abs(r/weights[0]-1)<1e-9 and abs(bound-energies[0])<1e-11
    t,h=gl(96,m,np.pi)
    A=(a/(x-np.cos(t[:,None]))).sum(1)
    assert abs(h@(A/(1-g*A))/norm-1)<1e-10
    O=np.hypot(M,4*np.arcsinh(np.sin(P/4)))
    for L in [0,1/32]:
        T,R,A=scatter(energies,O,.002*O,L)
        leak=(1-C[0])*scatter(ec,O,.002*O,L)[0]
        residual=T[1:]@C[1:]
        assert 0<residual<leak
        assert abs(energies@C-((T+R+A)*energies)@C)<1e-11
        print('m %.5g ray %.2g loss %.5g pole %.8g continuum %.8g cap %.8g energy %.8g transmitted %.8g absorbed %.8g'%(m,ray,L,C[0]*T[0],residual,leak,energies@C,(T*energies)@C,(A*energies)@C))

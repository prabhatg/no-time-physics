"""Central matching, coherent retarded network and independent-current controls."""
import numpy as np
from scipy.linalg import schur
from data import interp,ckm
MI=513974356.2636227
mu,sd=interp(MI)
def lift(data):
    # vectorized. det(V_PDG)=1 and the other diagonal phases vanish.
    u,d,s,c,b,t,A,B,C,delta=np.moveaxis(np.asarray(data)[...,:10],-1,0)
    p=(u/c)*(t*t-c*c)/(t*t-u*u)
    q=(c/t)*(1-u*u/c**2)/(1-u*u/t**2)
    r1=np.cos(A)*np.cos(C)
    r3=np.cos(B)*np.cos(C)
    diag2=np.cos(A)*np.cos(B)-np.sin(A)*np.sin(B)*np.sin(C)*np.exp(1j*delta)
    r2,beta=np.abs(diag2),np.angle(diag2)
    z=r2*beta
    for _ in range(10):
        z=r2*np.sin(beta+np.arcsin(p*z/r1)+np.arcsin(q*z/r3))
    x,y,z3=-p*z,z,-q*z
    v1,v2,v3=[np.sqrt(r*r-l*l)+1j*l for r,l in [(r1,x),(r2,y),(r3,z3)]]
    return np.stack([v1,v2,v3],axis=-1)
def spectra(data):
    return np.asarray(data)[...,[0,3,5]],np.asarray(data)[...,[1,2,4]]
def coefficients(data,signs=np.ones(3)):
    U,D=spectra(data)
    D=D*signs
    v=lift(data)
    # V_ij V_ji from unitary cofactors, including phases.
    a,b=0,0
    for i in range(3):
        for j in range(3):
            w=v[...,i]*v[...,j]
            if i!=j:w=w-np.conj(v[...,3-i-j])
            a=a+w*D[...,j]/U[...,i]
            b=b+np.conj(w)*U[...,i]/D[...,j]
    r=D.prod(axis=-1)/U.prod(axis=-1)
    return a,b,r
def theta(coef,e):
    a,b,r=coef
    return np.angle((1+e*(a+e*r*(b+e)))*(1+e*(b+e*(a+e)/r)))
def build(data):
    U,D=spectra(data)
    V=ckm(data)
    V=V@np.diag(lift(data)/np.diag(V))
    return np.diag(U)@V.conj().T,V@np.diag(D),V
def observable(A,B):
    l,u,r=np.linalg.svd(A)
    m,d,n=np.linalg.svd(B)
    v=l[:,::-1].conj().T@m[:,::-1]
    a=np.arctan2(abs(v[0,1]),abs(v[0,0]))
    b=np.arctan2(abs(v[1,2]),abs(v[2,2]))
    c=np.arcsin(abs(v[0,2]))
    # quartet unitarity inversion of PDG delta from a rephasing invariant
    phi=np.angle(-v[0,0]*v[1,2]*np.conj(v[0,2]*v[1,0])/
        (np.cos(a)*np.cos(c)**2*np.sin(b)*np.sin(c))-np.cos(a)*np.sin(b)*np.sin(c))
    return np.r_[u[2],d[2],d[1],u[1],d[0],u[0],a,b,c,phi]
if __name__=='__main__':
    np.set_printoptions(precision=10,suppress=False)
    A,B,V=build(mu)
    E,Q=schur(A,output="complex")
    assert np.all(E.diagonal().real>0) and np.max(abs(E.diagonal().imag))<1e-13
    assert np.linalg.norm(V.conj().T@V-np.eye(3))<1e-14 and abs(np.linalg.det(V)-1)<1e-14
    assert max(abs(observable(A,B)-mu[:10])/sd[:10])<1e-6
    print("paired diagonal",V.diagonal())
    print("magnitudes V_L",abs(V))
    print("ratio right/left ub intensity %.7f"%abs(V[2,0]/V[0,2])**2)
    print("real positive path diagonals",np.sort(E.diagonal().real))
    print("interfering phase %.8f"%np.angle(E[0,1]*E[1,2]/E[0,2]))
    # passive dilation test. Kraus loss leg, no conditioning in the mass operator
    C=np.eye(3)-E.conj().T@E
    assert min(np.linalg.eigvalsh(C))>0
    print("loss eigenvalues",np.linalg.eigvalsh(C))
    co=coefficients(mu)
    print('traces',*(('%.8g%+.8gj'%(z.real,z.imag)) for z in co))
    slope=(co[0]+co[1]).imag
    print('slope %.12g'%slope)
    def direct(A,B):return np.angle(np.linalg.det(A)*np.linalg.det(B))
    assert abs(direct(A,B))<1e-14
    for e in [1e-8,-1e-6,1e-6,-1e-4,1e-4]:
        a=A+e*B;b=B+e*A
        pull=(observable(a,b)-mu[:10])/sd[:10]
        print('%+.1e theta %+.10g max charged pull %.6g'%(e,theta(co,e),max(abs(pull))))
        assert abs(theta(co,e)-direct(a,b))<1e-13
    for signs in [[1,-1,-1],[-1,1,-1],[-1,-1,1]]:
        a,b,_=coefficients(mu,signs)
        print('signs',signs,'slope %.10g'%(a+b).imag)
    R=B@V.conj().T
    print('intensity slope %.10g'%np.trace(np.linalg.solve(A,R)+np.linalg.solve(R,A)).imag)
    # continuous determinant-one family phase, same CKM and same theta at zero
    from scipy.optimize import brentq
    def f(x):
        a,b,_=coefficients(mu,np.exp(1j*np.array([0,x,-x])))
        return (a+b).imag
    roots=[brentq(f,-.1,.1)]
    print('free det-one phase giving zero first derivative %.10g'%roots[0])

"""Independent continuum midpoint control for mirrored diamond detectors."""
from probe import np,eigh,width,dist,sys
def absolute(A):
    K=-A@A
    l,P=eigh((K+K.T)/2,driver='evd')
    return (P*np.sqrt(l.clip(0)))@P.T
def evaluate(m,L,lo,hi,full=False):
    p=np.zeros(m)
    p[lo:hi]=1/(hi-lo)
    q=p[::-1];g=p-q
    i=np.arange(m)
    S=np.sign(i-i[:,None]).astype(float)
    e=np.ones(m)/np.sqrt(m)
    R=np.outer(e,e)
    A0=(np.eye(m)+(np.sqrt(2)-1)*R)
    B0=np.eye(m)-R
    A=absolute(A0@S@A0)
    B=absolute(B0@S@B0)
    assert np.linalg.norm((A@A-B@B)@g-2*(S@e)*((S@e)@g))<1e-7
    qT,qX=g@A@g/4,g@B@g/4
    d=2*L*(lo+hi-m)/m
    w=2*L*(hi-lo)/m
    lower=w*d**4/(72*L**5)
    assert qT-qX>=lower>0
    if full:
        D=m*(np.kron(S,R)+np.kron(R,S))/4
        G=np.stack([np.kron(p,p)-np.kron(q,q),np.kron(p,q)-np.kron(q,p)],axis=1)
        l,Z=eigh(1j*D,driver='evd')
        diag=(np.abs(Z.conj().T@G)**2).T@l.clip(0)
        np.testing.assert_allclose(diag,[qT,qX],rtol=1e-10)
    return qT,qX,qT-qX,lower
if __name__=='__main__':
    evaluate(12,1,8,10,True)
    rows=[]
    for L in [1,2,4]:
        for m in [100*L,200*L]:
            for d in dist:
                lo,hi=np.rint(((np.array([-width,width])+d)/2+L)*m/(2*L)).astype(int)
                rows.append([L,m,d,*evaluate(m,L,lo,hi)])
    np.savetxt(sys.stdout,rows,fmt='%.13g')

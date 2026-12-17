"""Diagnostics, independent of acceptance checks."""
from verify import *
from shared import covers,phase,relation
for file in sys.argv[1:]:
    n,k,C=json.load(open(file))
    p,r=get(4,n,0)
    p=np.round(p,7)
    h=round((2*np.pi/(3*n))**.25,7)
    J=[j for j,a,_ in C]
    L=np.zeros((len(C),2,n,2),complex)
    P=np.zeros((len(C),n))
    for i,(j,a,fields) in enumerate(C):
        for u,(d,A) in zip([1,1j],fields):
            L[i][:,a,:]+=u*(np.asarray(A,float)/d).reshape(2,2,-1).transpose(0,2,1)
        P[i,a]=np.linalg.pinv(np.c_[np.ones(len(a)),p[a]-p[j]])[0]
    def op(H):return np.linalg.svd(H.reshape(-1,2*n),compute_uv=False)[0]
    t,x=p.T[:2]
    def wave(w,b):
        phase=np.exp(1j*(x*b-t*w))
        return (np.eye(2)*phase[J,None,None]+np.einsum('iajb,j->iab',L,phase)).reshape(-1,2)/np.sqrt(len(J))
    def err(b,s):
        return np.linalg.norm(wave(b,b)@np.array([1,s]))/(np.sqrt(2)*h*b)
    high=min(np.linalg.svd(wave(0,b/h),compute_uv=False)[-1] for b in np.linspace(np.pi/2,2*np.pi,65))
    eta=1
    def boost(z):return np.array([[np.cosh(z),np.sinh(z)],[np.sinh(z),np.cosh(z)]])
    p2=p.copy();p2[:,:2]=p[:,:2]@boost(eta)
    assert np.array_equal(relation(p2),r)
    S=boost(-eta/2)
    B=np.einsum('ac,icjd,db->iajb',S,L,S)+P[:,None,:,None]*(S@S-np.eye(2))[None,:,None,:]
    def mom(X,pp):
        return np.einsum('iajb,ijk->iabk',X,pp[None,:,:]-pp[J,None,:])
    berror=max(abs(mom(B,p2)-mom(L,p)).max(),abs(B.sum(2)+np.eye(2)).max())
    links=covers(r)
    alpha=np.sin(4*t+2*x)
    def dress(phi):
        path=np.zeros_like(phi)
        for j in J:
            for i in np.where(r[:,j])[0][::-1]:
                mid=np.flatnonzero(links[i] & r[:,j])
                z=j if links[i,j] else mid[0]
                path[i,j]=phi[i,z]+path[z,j]
        return L*np.exp(1j*path[:,J].T)[:,None,:,None]
    D=dress(phase(p))
    diff=dress(phase(p)+alpha-alpha[:,None])-D*np.exp(1j*(alpha[J,None]-alpha))[:,None,:,None]
    assert abs(diff).max()<1e-12 and berror<1e-10
    print(n,k,'norm low+ low- mid+ highMin boosted gauge',' '.join('%.6f'%a for a in
          (op(L),err(.02,1),err(.02,-1),err(.2,1),high,op(B),op(D))),'affineBoostOK rephaseOK',flush=True)
    # Same cover phases and *all* saturated paths as the causal scalar.
    from scipy.linalg import solve_triangular
    def paths(f):
        return solve_triangular(np.eye(n)-links*np.exp(1j*f),np.eye(n),unit_diagonal=True)
    count=paths(0).real
    def allpaths(f):
        return L*(paths(f)/np.maximum(1,count))[:,J].T[:,None,:,None]
    allD=allpaths(phase(p))
    cov=allpaths(phase(p)+alpha-alpha[:,None])-allD*np.exp(1j*(alpha[J,None]-alpha))[:,None,:,None]
    assert abs(cov).max()<1e-12
    print(n,k,'allpaths norm %.6f rephaseOK'%op(allD),flush=True)

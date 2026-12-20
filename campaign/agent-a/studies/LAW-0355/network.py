"""Complex Gaussian scalar on gated diamonds. Tail acts from the left, U maps head to tail."""
import numpy as np, csv
from math import log,pi
from scipy.linalg import expm
def basis(d):
    if d==1:return [np.ones((1,1))]
    B=[]
    for i in range(d):
        for j in range(i):
            p=np.zeros((d,d),complex);p[i,j]=1
            B.extend([p+p.T,1j*(p-p.T)])
    B.extend([np.diag([1.,-1.,0.]),np.diag([1.,1.,-2.])/np.sqrt(3)])
    return B
edges=[(0,1),(1,3),(0,2),(2,3)]
def block(i,d):return slice(i*d,(i+1)*d)
def kinetic(U,d):
    M=3*np.eye(4*d,dtype=complex)
    for u,(i,j) in zip(U,edges):
        M[block(i,d),block(j,d)]=-u
        M[block(j,d),block(i,d)]=-u.conj().T
    return M
def project(C,d):
    A=1j*(C.conj().T-C)
    return A if d==1 else A-np.trace(A)/d*np.eye(d)
def currents(U,d,G):
    out=[];div=np.zeros((4,d,d),complex);bare=div.copy()
    for (i,j),u in zip(edges,U):
        # derivative of logdet M for U -> exp(i eps T) U
        J=project(u@G[block(j,d),block(i,d)],d)
        div[i]+=J;div[j]-=u.conj().T@J@u
        bare[i]+=J;bare[j]-=J
        out.append(J)
    return np.array(out),div,bare
def unitary(rng,d):
    v=sum(z*b for z,b in zip(rng.normal(size=len(basis(d))),basis(d)))
    return expm(1j*v)
def run(seed,d):
    rng=np.random.default_rng(355700+seed)
    g=[unitary(rng,d) for _ in range(4)]
    phase=np.array([1.] if d==1 else [1.,-.6,-.4])*pi/2
    V=[np.diag(np.exp(1j*phase))]+[np.eye(d)]*3
    U=[g[i]@u@g[j].conj().T for u,(i,j) in zip(V,edges)]
    M=kinetic(U,d);G=np.linalg.inv(M)
    J,D,bare=currents(U,d,G)
    assert np.min(np.linalg.eigvalsh(M))>=1-1e-12
    cost=np.linalg.slogdet(M)[1]-d*log(45)
    assert abs(cost-sum(np.log((47-2*np.cos(phase))/45)))<1e-11
    raw=2*np.sin(phase)/(47-2*np.cos(phase))
    if d==3:raw-=np.mean(raw)
    exact=np.array([(1 if k<2 else -1)*g[i]@np.diag(raw)@g[i].conj().T for k,(i,j) in enumerate(edges)])
    assert abs(J-exact).max()<1e-11 and abs(D).max()<1e-10
    if d==3:assert abs(bare).max()>1e-6
    # Independent finite differences in every generator on the first edge.
    err=0.
    for t in basis(d):
        h=.0002
        def f(x):return np.linalg.slogdet(kinetic([expm(1j*x*t)@U[0]]+U[1:],d))[1]
        cur=(f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)
        err=max(err,abs(cur-np.trace(t@J[0])))
    assert err<1e-9
    # Before scalar integration, check the source from an arbitrary off-shell field.
    z=rng.normal(size=4*d)+1j*rng.normal(size=4*d)
    _,rawD,_=currents(U,d,np.outer(z,z.conj()))
    residual=0
    for i in range(4):
        for t in basis(d):
            dz=1j*t@z[block(i,d)]
            force=2*np.vdot(dz,(M@z)[block(i,d)]).real
            residual=max(residual,abs(force+np.trace(t@rawD[i])))
    assert residual<1e-10 and abs(rawD).max()>1e-6
    return cost,abs(D).max(),abs(bare).max(),err,abs(rawD).max(),residual
if __name__=="__main__":
    print('rank tests logCost maxWardBelow1e-10 minBare maxFiniteDifferenceBelow1e-9 minOffShell maxFullBelow1e-10')
    for d in (1,3):
        a=np.array([run(i,d) for i in range(64)])
        print(d,len(a),'%.10g'%a[0,0],a[:,1].max()<1e-10,'%.7g'%a[:,2].min() if d>1 else 'NA',a[:,3].max()<1e-9,'%.7g'%a[:,4].min(),a[:,5].max()<1e-10)
    print('logCost at pi/2, derivative, mixed added active, removed active')
    print(*('%.10g'%x for x in [log(47/45),2/47,2/47,-2/47]))
    print('color logCost identity, center, center-symmetric',0,'%.10g'%(3*log(48/45)),'%.10g'%(2*log(48/45)))

"""Post-review controls. Distinguish gain, commutator, active probe and neutral gap."""
from covers import *
from regular import graph
def audit(v,a):
    host=build(v)
    h,edges,path,N,L,sea,gates,vac=host
    H,e,m,V,F=generate(host,a,1)
    U=expm(-1j*H.toarray())
    ket=np.eye(len(e))[:,vac]
    Y=U.conj().T@np.diag(e)@U
    A=gates[0].toarray()
    def signal(t):return abs(U@(expm(-1j*t*A)@ket))**2@e
    g=(signal(1e-5)-signal(-1e-5))/2e-5
    comm=(A@Y-Y@A)[vac,vac].imag
    x=(A@A)[vac,vac]-A[vac,vac]**2
    y=((Y@Y)[vac,vac]-Y[vac,vac]**2).real
    cov=(A@Y)[vac,vac].real-A[vac,vac]*Y[vac,vac].real
    assert abs(g+comm)<1e-8 and x*y-cov*cov>=comm*comm/4-1e-9
    log('audit n a comm-im gain covariance-det comm2/4',len(v),a,comm,g,x*y-cov**2,comm**2/4)
    if len(v)==4:
        B=gates[1].toarray()
        assert edges[0][0]==edges[1][0] and h[edges[0][1]]==h[edges[1][1]]
        G=expm(1j*.25*A);K=expm(1j*.25*B)
        log('fork Hcomm Ucomm vacuum-difference',np.linalg.norm(A@B-B@A),np.linalg.norm(G@K-K@G),np.linalg.norm((G@K-K@G)@ket))
        assert np.linalg.norm((G@K-K@G)@ket)>1e-6
for a in [1,4]:
    for v in [(0,1),(0,2,1,3),(0,2,3,1,4)]:audit(v,a)
T,L,M=graph(16,0,0)
for m in [1,2]:
    H=diags(m*M+(L**2).sum(1)/2)-.5*T
    ev=eigsh(H,k=2,which='SA',tol=1e-11,v0=np.random.default_rng(316).normal(size=len(M)),return_eigenvectors=False)
    rows=[l.split() for l in open('regular.log')]
    E={int(x[8]):float(x[10]) for x in rows if x[0]=='external' and int(x[7])==m}
    C=(3*E[1]-E[3])/2
    slope=(E[3]-E[1])/2
    plateau=(E[9]+E[11])/2
    log('m neutral gap intercept slope plateau crossing',m,max(ev)-min(ev),C,slope,plateau,(plateau-C)/slope)

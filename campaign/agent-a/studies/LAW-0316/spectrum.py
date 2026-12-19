from model import *
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.optimize import minimize_scalar
from scipy.linalg import eigh
def scan(tag,c,w,k):
    r,s,R0=cases[tag];R0=float(R0)
    def diag(R):
        H,m,e,u,v,d=system(tag,c,w,k,R)
        # fixed start, nonzero projections on both extreme uniform phases
        x=np.random.default_rng(316).normal(size=len(u));x=x/np.linalg.norm(x)+u
        h,B=eigsh(H,k=3,which='SA',tol=1e-13,v0=x)
        assert np.max(abs(H@B-B*h))<1e-8
        return h,B
    def gap(R):
        h,B=diag(R)
        return h[1]-h[0]
    # Three-point parabolic interpolation of squared gap after bounded search
    a=minimize_scalar(lambda x:gap(R0+x)**2,method='bounded',bounds=(-.06,.06),options={'xatol':2e-11})
    R=R0+a.x
    assert a.success and abs(R-R0)<.0599
    h,B=diag(R);f=h[1]-h[0]
    H,m,e,u,v,d=system(tag,c,w,k,R)
    A=2*k**len(w)*leading(w)*(2**.5 if tag=='8' else 1)
    assert f>0 and h[2]-h[1]>f
    # At pi/gap, evolve entire low pair. Tail norm is conserved.
    low=B[:,:2]
    p=low@((low.T@u)*[1,-1])
    tail=np.linalg.norm(u-low@(low.T@u))
    lowP=max(0,np.linalg.norm(v*p)-tail)**2
    highE=(np.linalg.norm(np.sqrt(e)*p)+np.sqrt(e.max())*tail)**2
    # sharper bound via probability in destination and largest complement energy
    highE=min(highE,lowP*float(weight(s))*R+(1-lowP)*max(e))
    if tag=="6":
        wrong=labels(c).index((0,1))*sum(len(labels(c))**i for i in range(len(w)))
        log("original wrong orientation upper",c,k,*w,(abs(p[wrong])+tail)**2)
    if k==.004:assert abs(f/A-1)<.10
    if k==.008 and w==(1,1,1):assert lowP>.9
    log('gap',tag,c,''.join(map(str,w)),k,R0,R,gap(R0),f,A,f/A,h[2]-h[1],np.pi/f,tail,lowP,float(weight(r))*R,highE)
    # independent full dense unitary on smaller cutoff for all channels at retuned length
    if c==3 and k==.008:
        hv,V=eigh(H.toarray(),driver='evd')
        full=V@(np.exp(-1j*(hv-hv[0])*np.pi/f)*(V.T@u))
        assert abs(np.linalg.norm(full)-1)<1e-8
        probs=abs(full)**2
        assert v@probs>lowP-1e-8 and e@probs<=highE+1e-8
        hop=float(np.vdot(full,H@full).real-(m+e)@probs)
        assert abs((m+e)@probs+hop-u@(H@u))<1e-8
        log('full',tag,c,''.join(map(str,w)),k,R,v@probs,d@probs,m@probs,e@probs,hop,u@(H@u))
        a=expm_multiply(-.3j*H,u);b=V@(np.exp(-.3j*hv)*(V.T@u))
        assert np.linalg.norm(a-b)<1e-8
for tag in cases:
    for c in [3,4]:
        for k in [.004,.008,.016]:scan(tag,c,(1,1,1),k)
        scan(tag,c,(1,2,3),.008)
    r,s,R0=cases[tag]
    for c in [2,3,4,5]:
        J=[j for j in labels(c) if dist(j,r)==1]
        log('rise',tag,c,len(J),sum(weight(j)-weight(r) for j in J))
    for M in [1,2,4,8,16]:
        H,m,e,u,v,d=system(tag,4,(1,1),.08,1,M)
        for t in [.1,1,4]:
            x=expm_multiply(-1j*t*H,u)
            p=abs(x)**2;E=float(np.vdot(x,H@x).real)
            assert abs(E-u@(H@u))<1e-8 and abs(p.sum()-1)<1e-8
            log('heavy',tag,M,t,1-p@u,p@v,p@d,p@m,p@e,E-p@(m+e),E)

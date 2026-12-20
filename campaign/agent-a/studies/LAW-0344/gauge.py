"""One spacetime cell on a null diamond. No continuum or Monte Carlo input."""
import numpy as np
from math import pi,cos,sqrt,exp,log
from scipy.linalg import block_diag
rng=np.random.default_rng(34417)
def adj(u):return u.T.conj()
def norm(u):return np.linalg.norm(u)
def unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    u=q*np.diag(r)/np.abs(np.diag(r))
    if n>1:u[:,0]/=np.linalg.det(u)
    return u
def pos(x):
    s,v=np.linalg.eigh(x)
    return (v*np.maximum(s,0))@adj(v)
def require(x):assert x<1e-10,x
def trial(V):
    n=len(V);I=np.eye(n,dtype=complex);O=I*0
    def ops(A,B,C,D):
        G=np.block([[O,O,O,O],[A,O,O,O],[B,O,O,O],[O,C,D,O]])
        H=block_diag(I,np.vstack((A,B))/sqrt(2),I)
        J=block_diag(I,np.vstack((adj(C),adj(D)))/sqrt(2),I)
        blind=block_diag(I,np.vstack((I,I))/sqrt(2),I)
        return G,H,J,blind
    g,h,j,b=ops(I,I,I,V)
    R,S,T,U=[unitary(n) for _ in range(4)]
    a=block_diag(R,S,T,U);q=block_diag(R,R,U)
    gr,hr,jr,br=ops(S@adj(R),T@adj(R),U@adj(S),U@V@adj(T))
    require(norm(gr-a@g@adj(a)))
    require(norm(hr-a@h@adj(q)))
    require(norm(jr-a@j@adj(block_diag(R,U,U))))
    def compressed(g,h):return adj(h)@g@h
    def herm(g):return 1j*(g-adj(g))
    def cov(g,h):return pos(herm(compressed(g,h)))
    require(norm(cov(gr,hr)-q@cov(g,h)@adj(q)))
    blind_error=norm(cov(gr,br)-q@cov(g,b)@adj(q))
    assert blind_error>1.e-3
    e=np.linalg.eigvalsh(herm(g))
    d=np.linalg.eigvalsh(herm(compressed(g,h)))
    z=np.linalg.eigvals(V)
    co=np.abs(1+z)/2
    # Avoid sqrt subtraction cancellation at phases close to zero.
    low=np.abs(1-z)/np.sqrt(2+2*co)
    hi=np.sqrt(2+2*co)
    require(norm(e-np.sort(np.r_[-hi,-low,low,hi])))
    iflux=np.sqrt(3+z.real)
    require(norm(d-np.sort(np.r_[-iflux,np.zeros(n),iflux])))
    require(norm(d-np.linalg.eigvalsh(herm(compressed(g,j)))))
    for q0 in (h,j):
        c=compressed(g,q0)
        require(norm(c@c-adj(q0)@g@g@q0))
        require(norm((c@c)[-n:,:n]-I-V))
        w=cov(g,q0)
        require(norm(w-pos(herm(c))))
        assert np.linalg.eigvalsh(w)[0]>-1.e-10
    B=herm(compressed(g,h))
    wc=pos(B)
    wf=adj(h)@pos(herm(g))@h
    require(norm(wc-pos(-B)-B))
    # Separate charge-reversed transfer for a complex multiplet.
    require(norm(pos(-B)-cov(g.conj(),h.conj()).conj()))
    loss=1-norm(compressed(g,h))**2/norm(g)**2
    discrepancy=norm(wc-wf)/norm(wf)
    require(abs(loss-np.mean(1-z.real)/4))
    # Best rank n projection even with arbitrary color mixing.
    middle=g[n:3*n,:n]
    receiver=g[-n:,n:3*n]
    K=middle@adj(middle)+adj(receiver)@receiver
    optimal=1-np.linalg.eigvalsh(K)[-n:].sum()/(4*n)
    require(abs(optimal-np.mean(1-co)/2))
    # Rotating but retaining both arm combinations is lossless.
    H2=block_diag(I,np.block([[I,I],[I,-I]])/sqrt(2),I)
    require(norm(cov(g,H2)-adj(H2)@pos(herm(g))@H2))
    # Gauge-covariant one-arm control can fail even on a flat connection.
    one=block_diag(I,np.vstack((I,O)),I)
    require(norm((compressed(g,one)@compressed(g,one))[-n:,:n]-I))
    return loss,optimal,discrepancy,blind_error,np.mean(low)/2
print('phi loss best_loss state_error blind_error missing_endpoint pass_both')
def row(label,V):
    vals=trial(V)
    print(label,*['%.9g'%(0 if abs(x)<1.e-12 else x) for x in vals],vals[0]<.01 and vals[2]<.01)
for phi in [0,.05,.1,.25,.5,1,pi/2,2*pi/3,pi,2*pi]:
    row('%.8g'%phi,np.diag([np.exp(1j*phi)]))
for k in [1,2]:row('center%d'%k,np.eye(3)*np.exp(2j*pi*k/3))
X,Y=unitary(3),unitary(3)
assert norm(X@Y-Y@X)>.5
row('commutator',X@Y@adj(X)@adj(Y))
print('area_fraction M_smooth M_sheet p_smooth p_sheet combined_SE separation')
for r in [1,.5,.25,.125,.0625,.03125]:
    smooth=(1+2*cos(r*pi/2))/3; sheet=exp(-r*log(3))
    a,b=(1-smooth)/2,(1-sheet)/2
    se=sqrt((a*(1-a)+b*(1-b))/65536)
    print(*['%.10g'%x for x in [r,smooth,sheet,a,b,se,abs(a-b)/se]])
    if r==1:require(abs(a-b))
    if r==.0625:assert abs(a-b)>5*se

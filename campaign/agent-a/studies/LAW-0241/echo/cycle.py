"""Charge-conserving echo. Shared Hamiltonian from LAW-0240, independent cycle evaluator."""
import numpy as np
from scipy.linalg import expm
from itertools import product
from flint import arb,ctx
import z3 as z
from math import sqrt, pi, cos, sin, log, comb
ctx.prec=160
b2=(1+1/arb(5).sqrt())/2
lam=arb(21).sqrt()/2
r=arb.pi()*arb(21).sqrt()
b=b2*r.sin()/lam
# beta*alpha=1/sqrt(5)
im=(1/arb(5).sqrt()-b2/2)*(1-r.cos())/(lam**2)
vis2=b*b+im*im
assert .30524<b<.30525 and .09317<b*b<.09318 and .093<vis2<.094
print('Arb b in (.30524,.30525), FI in (.09317,.09318), overlap squared in (.093,.094)')
x,y,c,d,e,f=z.Reals('x y c d e f')
def test(name,*props,expect=z.unsat):
    q=z.SolverFor('QF_NRA')
    q.add(*props)
    ans=q.check()
    print(name,ans)
    assert ans==expect
test('rank one incompatible',x*x+y*y<.094,1-x*x-y*y==0)
test('phase decoder feasible',y*y+x*x==1,x==.30524,expect=z.sat)
test('permanent preparation lower bound',x>0,y>.72,d<-.61,e==x*(3.5*y-d),e<=3.13*x)
test('external work cannot be zero for signal',x>0,y>0,c+x*y==d,c==d)
test('reset residual nonzero',x>0,d*d+c*c<.094,x*(1-d*d-c*c)==0)
# direct numerical implementation in the Q=2 sector
states=[t for t in product([0,1],[0,1],[0,1],range(3)) if sum(t)==2]
n=len(states)
I=np.eye(n,dtype=complex)
def ket(*v):return I[:,states.index(v)]
def dia(fun):return np.diag([fun(*t) for t in states]).astype(complex)
def transition(i,j):
    M=I*0
    for col,t in enumerate(states):
        u=list(t)
        u[i]+=1;u[j]-=1
        if tuple(u) in states:M[states.index(tuple(u)),col]=1
    return M
A,B,D,R=[dia(lambda *a:a[i]) for i in range(4)]
E=transition(0,3)
AB=transition(0,1)
AD=transition(0,2)
H0=(A+B+D+R)/2
V=A+2.5*A@B-AB-AB.T
W=AD+AD.T
M=H0+V+W
assert np.allclose(H0,I)
beta=sqrt(float(b2))
alpha=sqrt(1-float(b2))
g=alpha*ket(1,0,0,1)+beta*ket(0,1,0,1)
h=(E-E.T)@g
vg=(1-sqrt(5))/2
assert np.linalg.norm(V@g-vg*g)<1.e-13
U=expm(-2j*pi*M)
# readout returns the D occupation to R and routes into the two memory basis vectors
m0=I-D
m1=-1j*transition(3,2)
K=[(m0+sign*m1)@U/sqrt(2) for sign in (1,-1)]
assert np.linalg.norm(sum(k.conj().T@k for k in K)-I)<1.e-12
gamma=np.vdot(g,m1@U@h)
assert abs(gamma-complex(float(b),float(im)))<1.e-12
v=gamma.real
def show(label,*numbers):print(label,*('%.10g'%(x if abs(x)>1.e-13 else 0) for x in numbers))
show('gamma real imaginary',v,gamma.imag)
# orthogonal residual and a controlled swap with an initially empty degenerate register
res=[(sqrt(2)*k@h-np.vdot(g,sqrt(2)*k@h)*g)/sqrt(1-abs(gamma)**2) for k in K]
def swap(a,b):
    u=a-b
    assert abs(np.vdot(a,b))<1.e-12
    assert abs(np.vdot(u,u)-2)<1.e-12
    return np.eye(len(u))-np.outer(u,u.conj())
blank,used=np.eye(2)
swaps=[swap(np.kron(r,blank),np.kron(g,used)) for r in res]
assert max(np.linalg.norm(S@S-np.eye(2*n)) for S in swaps)<1.e-11
# Input states after coherent transfer, before collapse
base=np.hstack([k@g for k in K])
tangent=np.hstack([k@h for k in K])
# Alternate, phase-sensitive decoder maps the two orthogonal vectors into spin g
# times pointer |+>, exp(i psi)|->. Construct its isometry on the occupied subspace.
phase=v+1j*sqrt(1-v*v)
dst=np.column_stack([np.hstack([g,g])/sqrt(2),phase*np.hstack([g,-g])/sqrt(2)])
src=np.column_stack([base,tangent])
assert max(np.linalg.norm(T.conj().T@T-np.eye(2)) for T in (dst,src))<1.e-12
decode=dst@src.conj().T
def ev(p,O):return np.vdot(p,O@p).real
print('theta pplus single error if theta nonzero, raw R1, encoded work, V detach work, recovery work, sink occupation')
for theta in [-pi/2,-.1,0,.1,pi/2]:
    s,c=sin(theta/2),cos(theta/2)
    p=expm(theta*(E-E.T)/2)@g
    assert np.linalg.norm(p-c*g-s*h)<1.e-12
    # fixed two-quadrature relative phase gate sequence for a genuinely unknown delay
    X=E+E.T
    L=expm(-1j*pi*X/4)
    local=expm(-1j*theta*(A-.5*I))
    assert np.linalg.norm(L@local@L.conj().T@g-p)<1.e-12
    r=U@p
    prep=ev(p,V)-vg
    detach=-ev(r,W)
    cost=vg-ev(r,V)
    assert abs(prep-s*s*(3.5*beta**2-vg))<1.e-11
    assert abs(prep+detach+cost)<1.e-11
    out=[k@p for k in K]
    probs=[np.vdot(o,o).real for o in out]
    assert abs(probs[0]-(1+v*sin(theta))/2)<1.e-12
    q=(decode@np.hstack(out)).reshape(2,n)
    assert abs(np.linalg.norm(q[0])**2-probs[0])<1.e-12
    assert sum(abs(np.vdot(g,r))**2 for r in q)>1-1.e-11
    raw=sum(ev(o,R@(2*I-R)) for o in out)
    # R=1 iff combined AB has occupation 1, D=0 after transfer
    assert abs(raw-(c*c+s*s*ev(U@h,D)))<1.e-12
    sink=0.
    for S,o in zip(swaps,out):
        end=(S@np.kron(o,blank)).reshape(n,2)
        assert np.linalg.norm((I-np.outer(g,g))@end)<1.e-11
        sink+=np.linalg.norm(end[:,1])**2
    assert abs(sink-s*s*(1-abs(gamma)**2))<1.e-11
    show('case',theta,probs[0],(1-v*abs(sin(theta)))/2,raw,prep,detach,cost,sink)
for delta in [-.01,.01]:
    jitter=expm(-1j*(2*pi+delta)*M)
    z0,z1=(m0+m1)@jitter@g,(m0+m1)@jitter@h
    slope=np.vdot(z0,z1).real
    assert abs(slope)>.25
    fidelity=0
    for sign,S in zip([1,-1],swaps):
        o=(m0+sign*m1)@jitter@g/sqrt(2)
        end=(S@np.kron(o,blank)).reshape(n,2)
        fidelity+=np.linalg.norm(g.conj()@end)**2
    show('offset slope baseline recovery fidelity',delta,slope,fidelity)
# Relative phase diffusion or blind independent phase erases signed sensitivity
phi=[np.exp(2j*pi*t/8) for t in range(8)]
assert abs(sum((w*gamma).real for w in phi)/8)<1.e-14
bad=ket(0,1,0,1)
p=expm(.1*(E-E.T)/2)@bad
show('wrong input pplus',np.linalg.norm(K[0]@p)**2)
print('Relative phase averaging to zero, exact ideal-cycle return and work balances checked')
# Hidden R=0 initial state. Only the mode initially in A can flip from A into R.
st1=[t for t in product([0,1],[0,1],[0,1],range(3)) if sum(t)==1]
def transfer1(i,j):
    F=np.zeros((len(st1),len(st1)),complex)
    for n,x in enumerate(st1):
        z=list(x);z[i]+=1;z[j]-=1
        if tuple(z) in st1:F[st1.index(tuple(z)),n]=1
    return F
def basis1(ix):return np.eye(len(st1))[:,st1.index(ix)]
x,y,z=transfer1(0,1),transfer1(0,2),transfer1(0,3)
G=alpha*basis1((1,0,0,0))+beta*basis1((0,1,0,0))
M1=np.eye(len(st1))/2+x@x.T-x-x.T+y+y.T
vin=expm(.1*(z-z.T)/2)@G
vout=expm(-2j*pi*M1)@vin
assert abs(vout[st1.index((0,0,1,0))])<1e-12
print('hidden R initial level 0 erases signed signal')
def entropy(p):
    if p<1e-15 or 1-p<1e-15:return 0
    return -(p*log(p)+(1-p)*log(1-p))/log(2)
def branches(theta,phase=0):
    c,s=cos(theta/2),sin(theta/2)*np.exp(1j*phase)
    return [np.array([c+sign*s*gamma,s*sqrt(1-abs(gamma)**2)])/sqrt(2) for sign in [1,-1]]
print('delta marginal success Hsink|pointer bits Hjoint before pointer bits')
for delta in [.1,pi/3,pi/2]:
    c,s=cos(delta/2),sin(delta/2)
    det=(c*s)**2*(1-abs(gamma)**2)
    h0=entropy((1-sqrt(1-4*det))/2)
    for out in range(2):
        # trace(Σ prior_i K_y rho_i K_y†) = 1/2.
        ps=[branches(theta)[out] for theta in (delta,-delta)]
        rho=sum(np.outer(w,w.conj()) for w in ps)
        assert abs(np.trace(rho)-1)<1e-12 and abs(np.linalg.det(rho)-det)<1e-12
        assert abs(entropy(np.linalg.eigvalsh(rho)[0])-h0)<1e-12
    show('source',delta,(1+v*sin(delta))/2,h0,entropy(s*s))
    if delta==pi/3:
        t=abs(np.vdot(*ps))/np.linalg.norm(ps[0])/np.linalg.norm(ps[1])
        assert t<1
        p=(1+v*sin(delta))/2
        for count in (2,16,64,256):
            err=hc=0.
            for k in range(count+1):
                a,b=[comb(count,k)*u**k*(1-u)**(count-k) for u in (p,1-p)]
                post=a/(a+b)
                err+=min(a,b)/2
                hc+=(a+b)/2*entropy((1-sqrt(1-4*post*(1-post)*(1-t**(2*count))))/2)
            show('N iid bits common bits common guess error',count,count*h0,hc,err)
# Detector statistics at a perpendicular drive phase, same calibration for real superpositions
true=np.linalg.norm(branches(pi/2,pi/2)[0])**2
alt=abs((1+1j*phase)/2)**2
assert abs(true-alt)>.4
show('imaginary held-out pplus true vs shortcut',true,alt)

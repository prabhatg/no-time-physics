"""Two registers, edge-sector normalization, elastic reverse, random causal wiring."""
import numpy as np
from math import sqrt,cos,sin,pi,log10
rng=np.random.default_rng(390)
for b in (2,3,4,5):
    pulse=np.ones(1)
    for depth in range(1,5):
        pulse=np.repeat(pulse,b)/sqrt(b)
        assert abs(pulse@pulse-1)<1e-12
        M=len(pulse)
        if depth==4:
            product=np.outer(pulse,pulse)
            same=np.diag(pulse)
            overlap=np.sum(same*product)**2
            assert abs(overlap-1/M)<1e-12
            print('b leaves P_same',b,M,'%.9f'%overlap)
# Finite radial boundary weights including zero. Measure pair rate at S=0.5.
def packet(n,S):
    Q=np.eye(n-1,n,k=1)-.5*np.eye(n-1,n)
    s,V=np.linalg.eigh(Q.T@Q)
    assert abs(s[0])<1e-12
    s[0]=0
    r=V[0]/abs(V[0,0])
    a,b=np.meshgrid(s,s,indexing='ij')
    lam=(S-a-b)**2-4*a*b
    ps=np.where(np.sqrt(a)+np.sqrt(b)<=sqrt(S),np.sqrt(np.maximum(0,lam))/S,0)
    q=(np.outer(r,r)*np.sqrt(ps))
    I=np.sum(q*q)
    assert 1<=I<=16/9
    k=ps*sqrt(S)/2
    e1=(S+a-b)/(2*sqrt(S))
    e2=sqrt(S)-e1
    for e,m in [(e1,a),(e2,b)]:
        assert np.max(abs((e**2-k*k-m)[ps>0]))<1e-13
    # opposite momenta boosted at beta .6
    assert np.max(abs(1.25*(e1+.6*k)+1.25*(e2-.6*k)-1.25*sqrt(S)))<1e-13
    assert np.max(abs(1.25*(k+.6*e1)+1.25*(-k+.6*e2)-.75*sqrt(S)))<1e-13
    return q.ravel()/sqrt(I),I
q,I=packet(64,.5)
g=.4
c,t=cos(g*sqrt(I)),sin(g*sqrt(I))
def turn(x,y,sign):
    b=q@y
    return c*x+1j*sign*t*b,y+q*((c-1)*b+1j*sign*t*x)
x,y=turn(1,np.zeros_like(q),1)
a,b=turn(x,y,-1)
assert abs(a-1)+np.linalg.norm(b)<1e-12
print('I emission matched pair capture',*(f'{z:.10f}' for z in (I,np.vdot(y,y).real,abs(turn(0,q,-1)[0])**2)))
print('no massive incoming capture %.10f'%abs(turn(0,np.eye(1,len(q))[0],-1)[0])**2)
# Ordered graph on 32 rails with through wires. A vertex consumes two
# rails once. Disjoint updates commute, so reverse their order per layer.
def run(rounds):
    u=np.zeros(32,complex);u[0]=1
    v=u.copy()
    peak=0
    for j in range(rounds):
        pairs=rng.permutation(32).reshape(-1,2)
        phases=np.exp(2j*pi*rng.random(32))
        for state,order in [(u,pairs),(v,pairs[::-1])]:
            state*=phases
            for l,r in order:
                p,h=state[l],state[r]
                state[l],state[r]=c*p+1j*t*h,c*h+1j*t*p
                peak=max(peak,abs(state[l])**2,abs(state[r])**2)
        assert np.linalg.norm(u-v)<1e-12 and abs(np.vdot(u,u)-1)<1e-10
    print('layers peak finalmax',rounds,'%.7f %.7f'%(peak,np.max(abs(u))**2))
run(2048)
# Non-Abelian transport. Simultaneous transformations of endpoints.
U=np.diag([1j,-1j,1]);V=np.roll(np.eye(3),1,axis=0)
A,B,C=U,V,V@U
path=V@U
assert np.allclose((C@V@B.T)@(B@U@A.conj().T),C@path@A.conj().T)
singlet=np.eye(3)/sqrt(3)
assert np.allclose(path@singlet@path.conj().T,singlet)
print('ordered colour discrepancy %.8f'%np.linalg.norm(path-U@V))
for delta in (0,pi/2,pi):
    print('two path phase %.5f capture %.6f'%(delta,abs((1+np.exp(1j*delta))/2)**2))
# Published scale tests, not joint likelihoods
for m,k in [(5e-11,1e-61),(1.,1e-44)]:
    d=k/(1.22089e19*m*m)
    print('GeV k dmax log-prior fraction',m,k,'%.6g %.6f'%(d,(120+log10(d))/120))
for mass in [.00197327,.00591981]:
    print('mass eV, target/cm3, p ceiling eV at v=.001',mass,'%.5g %.5g'%(1260/mass,.001*mass))

"""Thermal probe at zero strain. Energies in units k_B T. No sample rejection."""
from math import exp, log, log1p, comb, fsum, sqrt, cos, pi
import numpy as np
from fractions import Fraction as F

N,L=512,64
tol=1.e-10
w=[float(F(comb(N,k)*(L-1)**(N-k),L**N)) for k in range(N+1)]
assert abs(fsum(w)-1)<1e-15
p=[min(1.,4/(k+1)) for k in range(N+1)]
def entropy(t):
    return -t*log(t)-(1-t)*log1p(-t) if 0<t<1 else 0.
def mean(x):
    return fsum(t*v for t,v in zip(w,x,strict=True))
# Geometry-independent conditional result for one thermal qubit.
def site(D,r,t):
    if t==1:
        return 0.,0.,0.,0.
    u=(t-r)/(1-2*r)
    assert 0<u<1
    basis=np.array([[sqrt(u),sqrt(1-u)],[-sqrt(1-u),sqrt(u)]])
    P=np.outer(basis[0],basis[0])
    assert abs((1-r)*P[0,0]+r*P[1,1]-t)<tol
    # Kubo static response using spectral components, beta = 1.
    diag=r*(1-r)*(2*u-1)**2
    off=2*(1-2*r)*u*(1-u)/D
    Q=2*D*(1-2*r)*u*(1-u)
    injection=returned=0.
    for i,prob in enumerate([1-r,r]):
        # Full fixed-energy block for a given incident index i.
        for b in basis:
            amps=b[i]*b
            j=amps[1]**2
            injection+=prob*D*(j-i*(amps@amps))
            V=np.array([b,[-b[1],b[0]]])
            if i: V=V[::-1,:]
            ret=V@amps
            assert abs(ret[1-i])<tol and abs(ret[i]-b[i])<tol
            returned+=prob*D*(ret[1]**2-i*(amps@amps))
    assert abs(Q-injection)<tol and abs(returned)<tol
    return diag+off,Q,entropy(u),returned
def ladder(D,r,M):
    # p=1/2 at k=7. Initially m=1..M, physical battery levels 0..M+1.
    u=(p[7]-r)/(1-2*r)
    start=np.zeros(M+2)
    start[1:-1]=1/sqrt(M)
    states=[]
    for i,pr in enumerate([1-r,r]):
        for v in [[sqrt(u),sqrt(1-u)],[-sqrt(1-u),sqrt(u)]]:
            b=np.array(v)
            V=np.array([b,[-b[1],b[0]]])
            if i: V=V[::-1,:]
            # index j=probe, m=battery. Label i and outcome b fixed.
            x=np.zeros((2,M+2))
            for m in range(1,M+1):
                for j in [0,1]:
                    x[j,m+i-j]+=start[m]*b[i]*b[j]
            rho=(x@x.T)/(b[i]**2)
            err=np.linalg.eigvalsh(rho-np.outer(b,b))
            assert abs(max(err)-.5/M)<tol
            states.append((i,pr,b,V,x))
    def energies(x):
        a=abs(x)**2
        return D*np.array([a[1].sum(),a.sum(axis=0)@np.arange(M+2)])
    pre=D*np.array([r,(M+1)/2])
    inj=sum(pr*energies(x) for i,pr,b,V,x in states)-pre
    assert abs(inj.sum())<tol and abs(inj[0]-D*(1-2*r)/2)<tol
    print('gap width conditional_trace_distance Q',D,M,'%.9g'%max(err),'%.10g'%inj[0])
    for phase in [0,pi/3,pi/2,pi,None]:
        out=np.zeros(2)
        for i,pr,b,V,x in states:
            # Split battery levels incoherently for the dephasing attack.
            masks=np.eye(M+2) if phase is None else [np.ones(M+2)]
            for mask in masks:
                z=(x*mask).astype(complex)
                if phase is not None: z[1]*=np.exp(1j*phase)
                y=np.zeros_like(z)
                # Same raw total energy D*h in both coordinates.
                for h in range(1,M+2):
                    y[0,h],y[1,h-1]=V@[z[0,h],z[1,h-1]]
                if phase==0:
                    assert max(abs(y[i]-b[i]*start))<tol and max(abs(y[1-i]))<tol
                out+=pr*energies(y)
        out-=pre
        target=(1-(cos(phase) if phase is not None else 0))*inj[0]
        assert abs(out.sum())<tol and abs(out[0]-target)<tol
        print('phase_pi' if phase is not None else 'battery_dephase',
              '%.6f'%(phase/pi) if phase is not None else '-',
              'probe_residual %.8f'%abs(out[0]),'battery_change %.8f'%(out[1] if abs(out[1])>tol else 0.))
print('pilot mean and outcome entropy given k', '%.12f'%mean(p), '%.12f'%mean([entropy(t) for t in p]))
for D in [64,128]:
    r=exp(-D)/(1+exp(-D))
    chi,Q,h,W=map(mean,zip(*(site(D,r,t) for t in p)))
    # Frozen B and inherited nonuniform count penalty rounded from LAW-0366.
    modulus=.04-.029592161996793303-chi
    print('D r chi nonuniform_modulus Q erase_given_i_and_k',D,
          *['%.12g'%x for x in [r,chi,modulus,Q,h]])
    assert modulus>0 and Q>10 and h<.7 and abs(W)<tol
    for M in [1,32]:ladder(D,r,M)
# Exploratory. A diagonal effect simulates records on energy-diagonal inputs.
print('extra control: gap, sharp slope, diagonal slope, sharp repeat, diagonal repeat')
for D in (64,128):
    P=np.ones((2,2))/2
    mask=np.diag(np.diag(P))
    def read(e):
        val,basis=np.linalg.eigh(np.diag([0.,D])+e*P)
        wei=np.exp(-val)
        rho=(basis*wei)@basis.T/wei.sum()
        return np.array([np.trace(rho@x) for x in [P,mask]])
    h=.001
    s=(read(h)-read(-h))/(2*h)
    assert abs(s[0]+np.tanh(D/2)/(2*D))<tol and abs(s[1])<tol
    print(D,'%.10g'%s[0], '%.10g'%(s[1] if abs(s[1])>tol else 0.),1,.5)

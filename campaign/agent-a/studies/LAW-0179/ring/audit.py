"""Independent tight-binding response, with no parent imports."""
from math import pi, cos, sqrt, comb
import numpy as np
from scipy.integrate import solve_ivp

I=np.eye(4)
E=np.roll(I,1,axis=0)
B=E.T-I
links=np.array([np.outer(E[:,a],I[a]) for a in range(4)])
sites=np.array([np.outer(x,x) for x in I])
def hopping(phase):
    M=np.exp(1j*phase)[:,None,None]*links
    return -M.sum(axis=0)-M.sum(axis=0).conj().T, -1j*(M-M.conj().transpose(0,2,1))
H0,edges=hopping(np.zeros(4))
e,U=np.linalg.eigh(H0)
ops=np.concatenate((edges,sites))
contact=np.diag([.5]*4+[0]*4)
def kubo(z,charge=1):
    result=contact.astype(complex)
    for delta,ex in zip(e[1:]-e[0],U[:,1:].T):
        v=U[:,0].conj()@ops@ex
        res=np.outer(v,v.conj())
        assert np.linalg.eigvalsh(res).min()>-1e-12
        result+=res/(z-delta)-res.T/(z+delta)
    return result*charge**2

# Linearized phase-density Hamilton equations with +v n and -n theta_dot.
L=B.T@B
def phase_density(z):
    # Keep the uniform mode out, including at z=0
    P=I-np.ones((4,4))/4
    K=np.block([[1j*z*P-(I-P),-2*L],[.5*L,1j*z*P+(I-P)]])
    rhs=np.block([[I*0,P],[.5*B.T,I*0]])
    theta,n=np.split(np.linalg.solve(K,rhs),2)
    return np.vstack([.5*(I@np.eye(4,8)-B@theta),n])
for z in (0,.5,1.5,1.99+.1j,2.1,3,4+.1j,5,2j):
    K=kubo(z)
    assert np.max(abs(K-phase_density(z)))<1e-10
    assert np.max(abs(K@np.vstack([B,1j*z*I])))<1e-10
    assert np.max(abs(np.hstack([B.T,-1j*z*I])@K))<1e-10
    assert np.max(abs(4*K-kubo(z,2)-3*kubo(z,0)))<1e-10
    print('Lehmann, density, both Ward tests, rival',z,'pass')
assert np.max(abs(kubo(0)[:4,:4]-np.ones((4,4))/8))<1e-10
print('Phi, 1x unit, 4x unit, double and 3 neutral, extra path')
for phi in (0,.01,.5,pi/2,pi,2*pi):
    def spectrum(q,extra=0):
        H,_=hopping(q*np.array([phi,0,0,0]))
        Hp=H+extra*(1-cos(phi))*(2*I+H)
        return np.linalg.eigvalsh(Hp)[0]+2
    cost=spectrum(1)
    analytic=2*(1-cos(min(phi,2*pi-phi)/4))
    assert abs(cost-analytic)<1e-10
    assert abs(spectrum(1,.5)-cost*(1+.5*(1-cos(phi))))<1e-10
    if phi==pi: assert abs(spectrum(2))<1e-10 and cost>.5
    print(' '.join('%.9f'%(0 if abs(x)<1e-12 else x) for x in [phi,cost,4*cost,spectrum(2),spectrum(1,.5)]))

print('bias, imbalance, linear')
for v in (0,.01,.5,1,2,4):
    O=np.diag([1,-1,1,-1])
    ground=np.linalg.eigh(H0+v*O)[1][:,0]
    value=(ground.conj()@O@ground).real
    assert abs(value+v/sqrt(4+v*v))<1e-10
    print(v,'%.9f'%value,-v/2)
# Startup transient for sinusoidal A(t) on a normalized zero-flux pattern
w=.5
a=np.array([1.,0,-1,0])/sqrt(2)
t=np.linspace(0,8*pi,129)
def direct(amp):
    def fields(time):
        return hopping(amp*a*np.sin(time*w))
    sol=solve_ivp(lambda time,y:-1j*fields(time)[0]@y,(0,t[-1]),U[:,0],
                  t_eval=t,method="DOP853",atol=2e-14,rtol=2e-13)
    assert sol.success and np.max(abs(np.linalg.norm(sol.y,axis=0)-1))<1e-10
    return np.array([a@(y.conj()@fields(time)[1]@y).real for y,time in zip(sol.y.T,t)])
pred=.5*(2*w*np.sin(2*t)-w*w*np.sin(w*t))/(4-w*w)
data=[t,pred]
for amp in (.01,.001):
    observed=(direct(amp)-direct(-amp))/(2*amp)
    err=max(abs(observed-pred))
    data.append(observed)
    print('transient',amp,'peak %.8f error %.8f'%(max(abs(observed)),err))
    if amp==.001: assert err<1e-5
np.savetxt('transient.tsv',np.array(data).T,delimiter='\t',fmt='%.7f',
           header='Jt\tLehmann\tamp_0.01\tamp_0.001')
def generators(d):
    V=np.eye(d)
    for i in range(1,d):
        for j in range(i):
            M=np.outer(V[i],V[j])
            yield (M+M.T)/2
            yield 1j*(M-M.T)/2
        yield np.diag([1]*i+[-i]+[0]*(d-i-1))/sqrt(2*i*(i+1))
for d in (2,3):
    # Direct contractions with excited color states, ground averaged equally.
    T=list(generators(d))
    m=len(T)
    G=np.kron(U[:,0,None],np.eye(d))
    observables=np.array([np.kron(x,a) for x in ops for a in T])
    Z=np.zeros((8*m,8*m),complex)
    for i,l in enumerate(links):
        for j,A in enumerate(T):
            for k,C in enumerate(T):
                term=np.kron(l+l.T,(A@C+C@A)/2)
                Z[i*m+j,i*m+k]=np.trace(G.conj().T@term@G)/d
    for col in range(4):
        mat=G.conj().T@observables@np.kron(U[:,col,None],np.eye(d))
        gram=mat.reshape(8*m,-1)@mat.reshape(8*m,-1).conj().T/d
        gap=e[col]-e[0]
        Z+=gram/(.5-gap)-gram.T/(.5+gap)
    assert max(abs((Z-np.kron(kubo(.5),np.eye(m)/(2*d))).ravel()))<1e-10
    print('SU',d,'all',m*m,'generator pairs pass')
print('copies, variance, probability of exact neutrality at one vertex')
for N in (1,2,4,16,64):
    p=comb(12*N,3*N)*3**(9*N)/4**(12*N)
    print(N,9*N/4,'%.9f'%p)
print('U, neutral split exact, leading')
X=np.array([[0,1],[1,0]])
for penalty in (4,16,64,256):
    # |00>,|11> aligned occupancy costs 2U, opposite assignments have zero cost
    H=-np.kron(X,np.eye(2))-np.kron(np.eye(2),X)+np.diag([2*penalty,0,0,2*penalty])
    assert not H[1:3,1:3].any()
    values=np.linalg.eigvalsh(H)
    split=values[1]-values[0]
    assert abs(split-(sqrt(penalty**2+4)-penalty))<1e-10
    print(penalty,'%.10f %.10f'%(split,2/penalty))

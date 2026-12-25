"""Independent fixed-contact tests. No empirical inputs or random seeds."""
from itertools import product, permutations
import numpy as np

def pr(x):
    return np.outer(x, x.conj())

def pack(v):
    return np.kron(v,v)

def near(a,b):
    assert np.max(np.abs(a-b))<1e-11

I = np.eye(3)
S = (np.eye(9)+np.eye(9).reshape((3,)*4).transpose(1,0,2,3).reshape(9,9))/2
W = I.ravel()/np.sqrt(3.)
P = pr(W)
def contact(cols):
    near(sum(pr(v) for v in cols),I)
    return sum(pr(pack(v)) for v in cols)

# All units relative to d=1. Icosahedral axes in a Parseval frame.
t = (1+np.sqrt(5))/2
axes = [np.roll(np.array([0,1,h*t]),r)/np.sqrt(2*(1+t*t))
        for h in [-1,1] for r in range(3)]
near(10*contact(axes)/3, 2*S/3 + P)
print("Six icosahedral addresses at b/d=2/3 reproduce the entire generator")
for b in [0,-1,-1/6,-2/3,2/3,1]:
    M=b*S+P
    pt=M.reshape((3,)*4).transpose(0,3,2,1).reshape(9,9)
    ranks=[np.linalg.matrix_rank(m,tol=1.e-11) for m in (M,pt)]
    assert max(ranks)>=6
    print("b/d %.6f  pair rank %d  transposed rank %d"%(b,*ranks))

# Finite exact rotational quadrature by double cover of icosahedral group.
def rotations():
    qs = [h*x for x in np.eye(4) for h in [-1,1]]
    qs += [np.array(x)/2 for x in product([-1,1],repeat=4)]
    for p in permutations(range(4)):
        if sum(i>j for a,i in enumerate(p) for j in p[a+1:])%2:
            continue
        for u,v,w in product([-1,1],repeat=3):
            qs.append(np.array([0,u,v*t,w/t])[list(p)]/2)
    assert len(qs)==120
    for a,x,y,z in qs:
        cross=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
        R=I+2*cross@(a*I+cross)
        near(R.T@R,I)
        yield R

for b,d in [(1,0.1),(1,0),(1,-0.1)]:
    g=(6*b+d)/3
    p=(b+d)/g
    u=np.arccos(np.sqrt((3*p-1)/2))/2
    c,s=np.cos(u),1j*np.sin(u)
    V=np.array([[c,s,0],[s,c,0],[0,0,1]])
    mean=0
    for R in rotations():
        A=contact((R@V).T)
        mean+=g*A/120
        near(abs(W@(S-2*A)@W)**2,(1-2*p)**2)
    near(mean,b*S+d*P)
    print("Twirl d/b %.1f  generator matched  singlet survival at gt=pi %.8f"%
          (d/b,(1-2*p)**2))

# Convex trace bound at all cube vertices, and saturating real frame.
A=contact(I)
near(np.linalg.norm(A/2-P,ord=2),.5)
near(np.linalg.norm(A/3-P)**2,2/3)
for phi in np.linspace(0,np.pi,257):
    h=np.exp(1j*phi)-1
    r=abs(1+h/3)
    for bits in product([0,1],repeat=3):
        p=np.array(bits)/3
        upper=sum(abs(1+h*p))+abs(3+h*(1-sum(p)))
        assert upper <= 3+3*r+1.e-12
    U=S+((1+h.conjugate()/3)/r-1)*A
    trace=abs(np.trace((S+h*P)@U))
    near(trace,3+3*r)
near((trace**2+6)/42,11/21)
print("257 phases x 8 vertices. Sharp mean fidelity at pi = 11/21")

# Finite pure-state ensemble reproducing Haar second moments on dimension 6.
D=6
roots=np.exp(2j*np.pi*np.arange(3)/3)
M2=sum(pr(pack(e)) for e in np.eye(D))/(D*(D+1))
phase=[np.array((1,)+row)/np.sqrt(D) for row in product(roots,repeat=D-1)]
M2=M2+D*sum(pr(pack(v)) for v in phase)/((D+1)*len(phase))
unit=np.eye(D**2)
swap=unit.reshape((D,)*4).transpose(1,0,2,3).reshape(unit.shape)
near(M2,(unit+swap)/(D*(D+1)))
print("Finite second moment from 6 basis and 243 phase states checked")

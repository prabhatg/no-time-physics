"""Continuous ring controls. Interprets published Wilson external response, not its pole."""
import numpy as np
from math import sqrt,sin,pi
from itertools import combinations
from scipy.optimize import brentq
import z3
def parameters(u):
    R=sqrt(u*u+8)
    L=sqrt(u*u+4)+u
    return 4/L,L,.5/R,8/(R*(u+R)**2),R+u

def exact(u):
    # order LL, LR, RL, RR. Opposite occupations have zero penalty.
    h=np.diag([2*u,0,0,2*u])-np.array([[0,1,1,0],[1,0,0,1],[1,0,0,1],[0,1,1,0]])
    d,l,k,i,gap=parameters(u)
    eigen=np.linalg.eigvalsh(h)
    assert np.allclose(eigen,[-d,0,2*u,l],rtol=0,atol=1.e-11)
    basis=list(combinations(range(4),2))
    def square(flux):
        h=np.zeros((6,6),complex)
        for j,b in enumerate(basis):
            h[j,j]=2*u if b[1]-b[0]!=2 else 0
            for a in b:
                c=(a+1)%4
                if c in b:continue
                other=basis.index(tuple(sorted((set(b)-{a})|{c})))
                h[other,j]=-np.exp(1j*flux/4)
                h[j,other]=h[other,j].conj()
        return np.linalg.eigh(h)
    E,V=square(0.)
    X=np.array([sum(int(t in (1,2)) for t in b) for b in basis])
    ds=V[:,1:].conj().T@(X*V[:,0])
    inertia=4*np.sum(abs(ds)**2/(E[1:]-E[0]))
    assert abs(inertia-i)<1.e-11
    for f in (.125,.75,pi):
        assert abs(square(f)[0][0]-(u-sqrt(u*u+4*(1+abs(np.cos(f/2))))))<1.e-11
    def curvature(step):return 2*(square(step)[0][0]-E[0])/step**2
    rich=(4*curvature(.01)-curvature(.02))/3
    assert abs(rich-k)<1.e-8
    print('U=%g gaps %.8f %.8f k %.8f I %.8f flux_pi %.8f calibration pass'%(u,d,l,k,i,square(pi)[0][0]-E[0]))

def evaluate(u,branch,iw,kw,q=0.):
    d,l,k,i,r=parameters(u)
    I=iw+.5/(d if branch=='D' else l)+i*r*r/(r*r+4*sin(q/2)**2)
    K=k+kw
    return sqrt(I*K),1/(4*pi*I),sqrt(K/I)
grid=[0,.25,.5,1,2,4,8,16,32,64]
for u in grid:exact(u)
for n in (2,4,8,16):
    E=np.diag(np.arange(-n,n+1))
    U=np.eye(len(E),k=-1)
    S=np.diag(np.sqrt([1-e*(e+1)/(n*(n+1)) for e in range(-n,n+1)]))
    Q=U@S
    for X in (U,Q):
        assert abs(E@X-X@E-X).max()<1.e-12
    j=n+1
    print('register',n,'blocked arrow',np.count_nonzero(U.sum(axis=0)==0),
        'comm[shift,shift*] e=1',int((U@U.T-U.T@U)[j,j]),
        'quantum link %.9f'%(Q@Q.T-Q.T@Q)[j,j])

for line in open('wilson.log'):
    bits=line.split()
    m,iw,kw=map(float,[bits[1],bits[6],bits[8]])
    t=sqrt(m)
    packet=(1+m)*sin(t)/sqrt(m*m+4*(1+m)*sin(t/2)**2)
    print('m',m,'carrier 1 massive %.9f packet %.9f'%(sqrt(1+m),packet))
    for tag in ('D','L'):
        print(tag,'U beta_eff static_coefficient speed')
        for u in grid:
            print('%g %.9f %.9f %.9f'%(u,*evaluate(u,tag,iw,kw)))
        mesh=np.arange(0.,64.01,.01)
        speeds=np.array([evaluate(u,tag,iw,kw)[2] for u in mesh])
        for target in (1.,sqrt(1+m),packet):
            roots=[]
            for j in np.where((speeds[1:]-target)*(speeds[:-1]-target)<0)[0]:
                f=lambda x:evaluate(x,tag,iw,kw)[2]-target
                v=brentq(f,mesh[j],mesh[j+1])
                if target==1:
                    print('unit crossing beta %.9f coefficient %.9f speed %.9f'%evaluate(v,tag,iw,kw))
                slope=(f(v+1.e-5)-f(v-1.e-5))/(2.e-5)
                roots.append((v,slope))
            print('target %.10f roots:slope'%target,*('%.9f:%.7f'%r for r in roots))
            if target==1:assert len(roots)==(tag=='L')
        print('mesh range %.8f %.8f'%(speeds.min(),speeds.max()))
        if m==.001:
            for u in (0,2,3,8,64):
                cs=[]
                for r in open('secants.log'):
                    b=r.split()
                    cs.append(evaluate(u,tag,float(b[3]),float(b[5]),float(b[1]))[-1])
                print('q flow',tag,u,*('%.7f'%v for v in cs),'absolute mismatch decreases in',sum(np.diff(abs(np.array(cs)-1))<0),'of 7')

u,r,d,l,c=z3.Reals('u r d l c')
def verify(label,*args,expect=z3.unsat):
    s=z3.SolverFor('QF_NRA')
    s.add(*args)
    status=s.check()
    assert status==expect
    print(label,status)
verify('reciprocal',d>0,l>0,l-d==2*u,d*d+2*u*d==4,d*l!=4)
verify('gap decreases',u>=0,d>0,d*d+2*u*d==4,d>2)
verify('no D crossing',r>0,r*r>=8,d>0,d<=2,c<=z3.Q(12,1000),1/(2*r)+c>=1/(2*d))
verify('equal D and L',u>0,l-d==2*u,d==l)
verify('encoded charging',u>=0, (u+1)**2-u**2!=2*u+1)
verify('same spectrum different assignments',u==1,l-d==2*u,d*d+2*u*d==4,l>d,d>0,expect=z3.sat)

verify('small u monotonic numerator',u>=0,u<=z3.Q(3,4),4-3*u-3*u*u<=0)
verify('large u positive lower bound',u>=z3.Q(31,10),r>0,r*r==u*u+8,5*u*u-8<=3*u*r)

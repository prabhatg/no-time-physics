"""Finite free-strobe countermodels. No forces, temperatures or bare vacuum offset fit."""
import numpy as np
from itertools import product
from flint import ctx,arb
import z3 as z

ctx.prec=160
pi=arb.pi()
th=(arb(3)/5).asin()
levels=[(arb(5)/4+2*j).log() for j in range(4)]

def enclosure(x):
    y=round(float(x)*10**10)
    assert abs(x-arb(y)/10**10)<arb(1)/10**10
    return '%.10f'%(y/10**10)
print('Arb |error| < 1e-10 through pair line. gap, gap-2pi, exp(-gap)')
for i,e in enumerate([th,pi-th]+levels):
    gap=2*e
    assert gap>0 and gap<2*pi
    if i in [0,2,3]: assert gap<pi
    else: assert gap>pi
    print(['W0','W1','T0','T1','T2','T3'][i],enclosure(gap),enclosure(gap-2*pi),enclosure((-gap).exp()))
print('pair work .1',enclosure(2*pi*(arb(1)/10).sin()**2))
print('finite matrices')
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
def kick(A,a):
    return I*np.cos(a)-1j*A*np.sin(a)

def simulate(J,K,E,f,u):
    # H=E*J, ground J=-1, kick generator K
    eig,V=np.linalg.eigh(J)
    assert max(abs(eig-[-1,1]))<1e-12
    Q=np.outer(V[:,1],V[:,1])
    p=V[:,0]
    probs=[]
    for n in [-2,-1,0,1]:
        H=E*J+n*(2*np.pi)*Q
        def U(t):
            return (I-Q)*np.exp(1j*E*t)+Q*np.exp(-1j*(E+2*np.pi*n)*t)
        assert np.linalg.norm(U(1)-u)<1e-11
        assert np.linalg.norm(U(.5)-kick(J,E*.5))<1e-11 if n%2==0 else abs(np.linalg.norm(U(.5)-kick(J,E*.5))-2)<1e-11
        state=p.copy()
        for a in f:
            state=U(1)@kick(K,a)@state
        work=(state.conj()@H@state-p.conj()@H@p).real
        prob=abs(V[:,1].conj()@state)**2
        assert abs(work-prob*(2*E+n*2*np.pi))<1e-11
        probs.append(prob)
    assert np.ptp(probs)<1e-11
    return probs[2]

def trial(name,f):
    total=np.zeros(3)
    by_j={}
    for v in product([0,1],repeat=3):
        j=sum(v)
        if name=='walk':
            E=np.arccos(.8*(-1)**j)
            J=X
            K=Z
            u=.8*(-1)**j*I-.6j*X
        else:
            b=1.25+2*j
            E=np.arccosh(1+(b-1)**2/(2*b))
            assert np.linalg.norm(np.diag([1/b,b])-np.diag(np.exp([-E,E])))<1e-12
            J=Z
            K=X
            u=np.diag(np.exp([-1j*E,1j*E]))
        q=simulate(J,K,E,f,u)
        total+=q*(2*E+2*np.pi*np.array([-1,0,1]))
        by_j[j]=q
        if len(f)==1:assert abs(q-np.sin(f[0])**2)<1e-11
    if name=='walk':
        assert np.ptp(list(by_j.values()))<1e-11
        assert abs(total[1]-8*np.pi*by_j[0])<1e-11
    print(name,len(f),'%.5f'%f[0],' '.join('%.10f'%x if abs(x)>1e-10 else '0' for x in [by_j[0],by_j[1],*total]))
print('name N angle0 prob0 prob1 totalWork(-1,0,+1), 8 modes per spin')
for name in ['walk','transfer']:
    for a in [0,.01,-.01,.1]:trial(name,[a])
    for N in [32,128]:
        f=.001*np.cos(2*(float(th) if name=='walk' else float(levels[0]))*np.arange(N))
        trial(name,f)
        if name=='walk':
            d=2*float(th)
            t=np.arange(N)
            power=[abs(f@np.exp(1j*x*t))**2 for x in [d,2*np.pi-d]]
            assert abs(power[0]-power[1])<1e-11
            print('linear amplitude squared each %.10f'%power[0])

# Gap d measured in turns, integer lift n. Holding the occupied level fixed.
d=z.Real('gap');n=z.Int('lift')
def check(name,conditions,want,witness=None):
    s=z.Solver(); s.add(0<d,d<1,*conditions)
    assert s.check()==want
    if witness is not None:
        s.add(n==witness,d==z.Q(1,4))
        assert s.check()==want
        print('witness gap=1/4 lift=%d'%witness)
    print(name,want)
check('ground inversion',[n==0,d+n<=0],z.unsat)
check('integer alias',[n==-1,d+n<0],z.sat,-1)
check('different passive lift',[n==1,d+n>0],z.sat,1)
check('single half tick removes ±1',[n*n==1,n%2==0],z.unsat)
check('half tick residual',[n!=0,n%2==0,d+n<0],z.sat,-2)
check('alias under fixed transfer order',[d+n>0,n<0],z.unsat)

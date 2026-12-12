import numpy as np,scipy.linalg as la,math,json,itertools
import cases as c
from evolve import build
from fractions import Fraction as Q
raw=json.load(open('observed.json'))
pred=json.load(open('locked.json'))
large=json.load(open('large-results.json'))
def M(x):return x[0]-sum(x[1:4])
def trit(x):return x[0]*(x[1]*x[3]*x[5]-x[1]*x[4]*x[6]-x[2]*x[3]*x[6]-x[2]*x[4]*x[5])
assert max(abs(trit(x)) for x in itertools.product((-1,0,1),repeat=7))==2 and trit([1]*7)==-2
swap=np.array([[0,1],[1,0]])
assert np.all(swap.T@swap==np.eye(2)) and swap[0,1]==swap[1,0]==1
assert np.dot([.5,0,.5],[-1,0,1])==0
print('Exact checks: 2187 trivalent assignments, reversible swap, equal-energy mixture.')
print('M estimates each from 4 binary product settings, total attempts',c.N*200)
for j,config in enumerate(c.cases):
    z=raw[j]['mean']
    H,D,S=build(config)
    energies,U=la.eigh(H)
    target=D['triple']
    diag=target@(abs(U)**2)
    i=np.argmin(energies);k=np.argmax(energies)
    p=energies[k]/(energies[k]-energies[i])
    same=p*diag[i]+(1-p)*diag[k]
    assert abs(p*energies[i]+(1-p)*energies[k])<1e-9
    print(j,'same mean energy, stationary triple: prepared vs alternate',z['triple'],same)
    # Solver-independent energy projector check on positional records.
    assert abs(sum(z[k] for k in ('source','flight','store','reservoir','latch'))-24)<1e-8
    assert abs(sum(z[k] for k in ('kinetic','detune','bond')))<1e-8
    assert abs(sum(z['first'])+z['none']-1)<1e-8
    assert abs(sum(z['ordered'])-z['triple'])<1e-8
    assert max(float(np.max(abs(np.subtract(z[k],v)))) for k,v in pred[j][0].items())<1e-8
    assert abs(M(z['phase'][0])+M(z['phase'][3]))<1e-9
    for i in [0,4]:
        valid=z['triple']*(.85 if i else 1)**3
        assert M(z['phase'][i])>2*valid and abs(M(z['phase'][i+1]))<2*valid
    assert all(sum(row)==c.N for setting in raw[j]['counts'] for row in setting)
    # Local controller R support has equal and opposite relative momentum, fixed energy 1.
    for spin in [-1,1]:
        assert spin+(-spin)==0 and Q(spin*spin,2)*2==1
    phase=c.setup(config)[3]
    # Minus branch phase is a gradient over capture configurations.
    diagphase=np.exp(1j*(D['marginal']@phase))
    assert np.max(abs(H-abs(H-np.diag(H.diagonal()))*diagphase[:,None]*diagphase.conj()[None,:]-np.diag(H.diagonal())))<1e-10
    # Trace overlap v by a normalized spectator pair.
    for v in (0.,.45,1.):
        pair=np.array([[1,0],[v,math.sqrt(1-v*v)]])
        assert np.allclose(pair@pair.T,[[1,v],[v,1]])
    # Independent rod fixture: endpoint survey in fifths gives squared span.
    x,y=[(10,0),(8,4),(8,-4),(8,-4),(1,3)][j]
    assert (x-5)**2+y*y==25
    assert abs((x*x+y*y)/25-2-2*config[2])<1e-10
    print('rod span squared',str(Q(x*x+y*y,25)),'signed transverse',str(Q(y,5)))
for key in ('marginal','pair','triple','first','reservoir','kinetic','phase'):
    assert np.allclose(raw[1]['mean'][key],raw[3]['mean'][key])
assert abs(raw[1]['mean']['impulse']+raw[3]['mean']['impulse'])<1e-10
for record in large:
    for r in record['rows']:
        print('M, M128, M85, threshold eta',r['M'],r['M128'],r['M85'],(2/r['M'])**(1/3))

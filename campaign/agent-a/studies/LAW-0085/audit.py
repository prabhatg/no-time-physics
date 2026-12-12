from fractions import Fraction as Q
from itertools import product
from math import sin,cos
import json
import numpy as np
from boundary_attempt import double as original
from apparatus import ports,gate

def load(name):
    return json.load(open(name+'.json'))

try:
    original(0,'stable',1,1)
except AssertionError:
    print('Retained first negative-charge halt on 11')
else:
    raise RuntimeError('boundary failure missing')
primary = load('results')
assert len(primary['fail'])==48 and all(f[3]=='DC' for f in primary['fail'])
assert not load('support-score')['fail']
dc = []
for i,m,k,l,prob,y,F,raw in load('direct'):
    shift = np.diff(y,axis=1)-np.diff(raw,axis=1)
    dc.append(max(abs(shift.ravel()+(1/12 if k==l==1 else 0))))
assert max(dc)<1e-10
print('Retrospective DC deviation',max(dc))

def energy(n,p):
    assert 0<=n<=9
    internal=8*n+10-Q(p**2,20)-Q(1,5)
    assert internal>=0
    return internal+sum((Q(p,2)+j)**2/10 for j in (-1,1))

shells=legs=0
for start,o,g in product((3,6),(-1,1),(1,2)):
    for n in range(g,10):
        p=o*(n-start)
        assert energy(n,p)==energy(n-g,p-o*g)+8*g
        shells+=1
for j,k,l,h,f,o in product(range(3),range(2),range(2),range(2),range(2),(-1,1)):
    charge=3+j-k-l+2*h
    if charge<2 and f: continue
    a=6-j-2*h
    b=charge-2*f
    pa,pb=o*(a-6),o*(b-3)
    assert energy(a,pa)+energy(b,pb)+8*(k+l+2*f)+1==93
    assert pa+pb+o*(k+l+2*f)==0
    legs+=1
print('Exact resonant shells, oriented detector paths',shells,legs)
# Explicit loan and repayment in basis C,store0,store1,store2.
swap=np.eye(4)[[1,0,2,3]]
def block(M):
    out=np.eye(4,dtype=complex)
    out[1:,1:]=M
    return out
assert np.allclose(swap@swap,np.eye(4))
ledger = {}
for row in load('locked'):
    i,m,n=row['i'],row['mode'],row['power']
    a,b,c=row['counts'][8]
    L=4*row['pilot']/2**n-2
    assert a+b+c==2**n
    probs = ports(i,m,L)[1]
    for j in (6,7,8):
        # Final charge is at C after swapping port zero back, otherwise at the store.
        counts = np.array([0]+row['counts'][j])
        end = swap@counts
        assert end[0]==counts[1] and end.sum()==2**n
    # Rebuild the two contacts including the same transported two-state orientation.
    angle=np.arccos(1/np.sqrt(2+L))+(.001 if m=='skew' else 0)
    theta=np.arctan2(1,np.sqrt(L))
    total=np.zeros((8,8),complex)
    for slot,o in enumerate((1,-1)):
        op=block(gate(3,1,2,theta,-.39*o))@block(gate(3,0,1,angle,.62*o))@swap
        total+=np.kron(np.diag([slot==0,slot==1]).astype(float),op)
    assert np.allclose(total.conj().T@total,np.eye(8),rtol=0,atol=1e-12)
    init=np.eye(8)[4*(i%2)]
    loaded=(total@init).reshape(2,4)
    assert np.linalg.norm(loaded[1-i%2])==0
    assert np.allclose(abs(loaded[i%2,1:])**2,probs[0],rtol=0,atol=1e-12)
    assert np.allclose(total.conj().T@total@init,init,rtol=0,atol=1e-12)
    rec=ledger.setdefault(n,[0,0,0,0])
    for j,x in enumerate([a,b,c,sum(row['lost'])]): rec[j]+=x
print('Test C returned, stores 1 and 2, all-setting failed heralds',ledger)
for n,vals in ledger.items():
    assert vals[-1]==primary['trials'][str(n)][1]
# Distance readout uses only direction cosines and unit rods. No clock data.
for i in range(6):
    eta,beta=.41+.083*i,(-1)**i*(.29+.052*i)
    angles=[0,eta,eta+beta]
    links=np.array([(cos(a),sin(a)) for a in angles])
    read=3+2*sum(cos(angles[a]-angles[b]) for a,b in [(0,1),(1,2),(0,2)])
    def area(arr):
        vs=np.cumsum(arr,axis=0)
        return sum(np.linalg.det(vs[k:k+2]) for k in (0,1))/2
    mirror=links*[1,-1]
    assert abs(area(links)+area(mirror))<1e-10 and abs(area(links))>1e-10
    for vs in (links,mirror):
        assert abs(read-sum(vs.sum(0)**2))<1e-10
    print('Spatial case, squared span, signed areas',i,read,area(links),area(mirror))

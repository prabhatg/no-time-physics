"""Finite material exchanges on a partially ordered network, with no duration argument."""
from dataclasses import dataclass, field
import random
import numpy as np

RING = 8
SX = np.array([[0,1],[1,0]],complex)
SY = np.array([[0,-1j],[1j,0]],complex)
I2 = np.eye(2)
def collision(axis):
    k = .25*({'X':SX,'Y':SY}[axis])
    u = np.eye(3,dtype=complex)
    u[1:,1:] = np.linalg.solve(I2+1j*k, I2-1j*k)
    return u

KICK = {ax:collision(ax) for ax in ('X','Y')}
SWAP = np.eye(3)[[1,0,2]]

@dataclass(frozen=True)
class Case:
    name: str
    axes: str
    probabilities: tuple
    stop: int
    blind_entry: tuple=()
    blind_exit: tuple=()
    def __post_init__(self):
        if not (len(self.axes)==len(self.probabilities)<RING and 0<=self.stop<=len(self.axes)):
            raise ValueError(self)
        if any(not 0<=p<=1 for p in self.probabilities):raise ValueError(self)

def network(c,spectators):
    # The local writer is shared, so successive material interactions are ordered
    # by a completion relay. Transit and independent preparations may interleave.
    nodes={'depart':()}
    for i in range(len(c.axes)):
        nodes[f'prepare{i}']=()
        prior=('depart' if i==0 else f'encounter{i-1}')
        additional=('return',) if i==c.stop else ()
        nodes[f'encounter{i}']=(f'prepare{i}',prior,*additional)
        nodes[f'tag{i}']=(f'encounter{i}',)
        nodes[f'deliver{i}']=(f'tag{i}',)
    nodes['return']=('depart',*(f'deliver{i}' for i in range(c.stop)))
    for i in range(spectators):
        nodes[f'spectator{i}']=()
    return nodes

def schedule(graph,seed):
    left=list(graph);done=set();order=[];rng=random.Random(seed)
    while left:
        possible=[v for v in left if all(p in done for p in graph[v])]
        if not possible:raise ValueError('cycle')
        v=rng.choice(possible);order.append(v);done.add(v);left.remove(v)
    return tuple(order)

def all_schedules(graph):
    def walk(order,done):
        if len(done)==len(graph):yield tuple(order);return
        for v in graph:
            if v not in done and all(p in done for p in graph[v]):
                yield from walk(order+[v],done|{v})
    yield from walk([],set())

@dataclass
class History:
    route:int
    amp:np.ndarray
    pointer:int=0
    tagged:int=0
    delivered:int=0
    a_at_return:int=-1
    b_at_return:int=-1
    truth_at_return:int=-1
    aux:int=0

    def routed(self,i,hit,coefficient):
        return History(self.route|(hit<<i),self.amp*coefficient,self.pointer,self.tagged,
                       self.delivered,self.a_at_return,self.b_at_return,self.truth_at_return,self.aux)

def evaluate(case,order):
    initial=np.zeros((3,2),complex)
    initial[0,0]=1.
    hist=[History(0,initial)]
    for v in order:
        if v.startswith('prepare'):
            i=int(v[7:]);p=case.probabilities[i]
            # A lossless two-port splitter. The other input is vacuum.
            hist=[a.routed(i,bit,coeff) for a in hist for bit,coeff in ((0,np.sqrt(1-p)),(1,np.sqrt(p))) if coeff]
            continue
        for a in hist:
            if v=='depart':
                a.amp=SWAP@a.amp
            elif v=='return':
                a.amp=SWAP@a.amp
                # Local CNOT records a=1 or 2 into a fresh receipt, basis order
                # (receiver, receipt); copying the clear/marked reading is reversible.
                a.amp[1:]=a.amp[1:,::-1]
                a.a_at_return=a.pointer
                a.b_at_return=a.delivered.bit_count()
                a.truth_at_return=(a.route&((1<<case.stop)-1)).bit_count()
            elif v.startswith('encounter'):
                i=int(v[9:])
                if (a.route>>i)&1:
                    a.amp=KICK[case.axes[i]]@a.amp
                    if i not in case.blind_entry:a.pointer=(a.pointer+1)%RING
            elif v.startswith('tag'):
                i=int(v[3:])
                if (a.route>>i)&1 and i not in case.blind_exit:a.tagged ^= 1<<i
            elif v.startswith('deliver'):
                i=int(v[7:])
                if (a.tagged>>i)&1:a.delivered ^= 1<<i
            elif v.startswith('spectator'):
                # Separate degenerate auxiliary bit, toggled by a disconnected encounter.
                a.aux ^= 1 << int(v[9:])
            else:raise ValueError(v)
    return hist

def joint(hist):
    result={}
    for a in hist:
        p=(abs(a.amp)**2).sum(axis=0)
        for bit,mass in enumerate(p):
            k=(a.a_at_return,a.b_at_return,bit)
            result[k]=result.get(k,0.)+float(mass)
    return result

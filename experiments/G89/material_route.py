"""Coordinate-free reciprocal routing and two finite registers carried by a probe."""
from dataclasses import dataclass
import numpy as np

CAPACITY = 80
SPECIES = ('light','matter')

@dataclass
class Device:
    name: str
    graph: dict
    switches: dict
    source: str
    target: str
    port: str | None
    bank: tuple
    hidden_links: int

def edge(a,b):
    return frozenset((a,b))

def wire(name,graph,walk,waits,kind='ordinary'):
    # The switch table is a physical preparation accessible to the apparatus builder.
    # The estimator never gets this table or the selected list of vertices.
    sw={}
    for a,b,c in zip(walk[:-2],walk[1:-1],walk[2:]):
        sw[b,a]=c;sw[b,c]=a
    return Device(name,graph,sw,walk[0],walk[-1],walk[1] if len(walk)>1 else None,
                  (kind,)*waits,len(walk)-1)

def chain(name,n,d,kind='ordinary',double=None):
    vertices=[f'port{i}' for i in range(n+1)]
    g={edge(a,b):1 for a,b in zip(vertices,vertices[1:])}
    if double is not None:g[edge(vertices[double],vertices[double+1])]=2
    return wire(name,g,vertices,d,kind)

def devices():
    ab=['A','P','B'];bc=['B','Q','R','C'];adc=['A','S','D','T','C']
    g={edge(a,b):1 for path in (ab,bc,adc) for a,b in zip(path,path[1:])}
    choices=[chain('reference',1,3),chain('L3_wait0',3,0),chain('L3_wait7',3,7),
             chain('L3_wait4',3,4),chain('L4_wait2',4,2),chain('zero',0,3),
             wire('AB',g,ab,3),wire('BC',g,bc,1),wire('ADC',g,adc,5),
             wire('ABC',g,ab+bc[1:],2),wire('CBA',g,list(reversed(ab+bc[1:])),2),
             chain('imitator_L3',3,4,'linklike'),chain('imitator_L4',4,2,'linklike'),
             chain('ordinary_micro',3,2),chain('double_micro',2,2,double=0)]
    names={x:'v'+str(39-3*i) for i,x in enumerate(sorted({x for pair in g for x in pair}))}
    g2={edge(*(names[x] for x in pair)):v for pair,v in g.items()}
    choices.append(wire('ABC_relabelled',g2,[names[x] for x in ab+bc[1:]],2))
    return choices

def stage_stream(apparatus):
    # A carrier has the port it just entered on and its current direction.
    # Its physical contact selects the subsequent live wire. No length or clock enters.
    if apparatus.port is None:
        yield from apparatus.bank
        return
    previous,where=apparatus.source,apparatus.port
    inbound=False
    while True:
        for _ in range(apparatus.graph[edge(previous,where)]):yield 'link'
        if not inbound and where==apparatus.target:
            yield from apparatus.bank
            following=previous;inbound=True
        elif inbound and where==apparatus.source:
            return
        else:
            following=apparatus.switches[where,previous]
        previous,where=where,following

def clock_exchange(rho,u):
    # Mechanical pointer advances by a reversible cyclic shift while the second clock
    # undergoes its independent material rotation. Fuel required by a branch equals
    # its number of accepted exchanges. The route flag remains outside this subsystem.
    rotated=(u@rho)@u.conj().T
    return np.roll(rotated,1,axis=0)

def fly(apparatus,species,theta):
    u=np.array([[np.cos(theta),-1j*np.sin(theta)],[-1j*np.sin(theta),np.cos(theta)]])
    rho=np.zeros((CAPACITY,2,2),complex);rho[0,0,0]=1.
    upper=0
    for stage in stage_stream(apparatus):
        mandatory=2 if species=='matter' and stage in ('link','linklike') else 1
        upper+=mandatory+1
        if upper>=CAPACITY:raise ValueError('insufficient finite clock or fuel capacity')
        for _ in range(mandatory):rho=clock_exchange(rho,u)
        # Optional contact splits to distinguishable physical ports. Trace its
        # persistent detour bit after its return to the outgoing local connector.
        rho=.5*(rho+clock_exchange(rho,u))
    out=rho.diagonal(axis1=1,axis2=2).real
    assert abs(out.sum()-1)<1e-11 and np.min(out)>-1e-12
    return out

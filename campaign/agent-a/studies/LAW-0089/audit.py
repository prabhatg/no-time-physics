import json,itertools
from fractions import Fraction as Q
import numpy as np
import cases as c
import timed
from balance import modes,pooled
from extension import calibration
data=json.load(open('direct.json'))
for i,case in enumerate(c.fixtures):
    ref=data[i]['rows']
    e=timed.error(ref,timed.run(case,False,True,order=(2,0,1)))
    s=timed.error(ref,pooled([modes(j,case,scale=3.7) for j in range(3)]))
    assert max(e,s)<1e-7
    for j,r in enumerate(ref):
        assert abs(r['store']+r['heat']+r['kinetic']-8*c.q[j])<1e-7
        assert abs(r['hit']+sum(r['loss'])-1)<1e-7
        assert all(0<=x<=r['hit'] for x in r['ports'])
    assert abs(np.prod([complex(*r['F']) for r in ref]))>.01
    assert all(abs(r['impulse'])>.01 for r in ref)
    print('global unit, permutation and gauge errors',i,s,e)
for o in [-1,1]:
    straight=timed.run((0,o,0,1),False,straight=True)
    null=timed.run((0,o,0,1),False,null=True)
    assert max(abs(complex(*r['F'])-r['hit']) for r in null)<1e-7
    for r,q in zip(straight,c.q):
        assert abs(complex(*r['F'])/r['hit']-np.exp(1j*o*q*.8*c.angle))<1e-7
    print('straight signed, null checked',o)
# Physical phase pilot separately sets area 1. Same link strengths, unit-area phase.
old=c.geometry[0]
c.geometry[0]=(0.,1.,*old[2:])
t=timed.run((0,1,0,1),True,straight=True)[2]
c.geometry[0]=old
assert abs(complex(*t['F'])/t['hit']-complex(*c.pilot))<1e-10
print('phase pilot',complex(*t['F'])/t['hit'])
# Separate coordinate survey. Scale fixed by the horizontal 5 subdivisions.
for j,(dx,dy) in enumerate([(8,4),(1,3)]):
    assert (dx-5)**2+dy**2==25
    for o in (-1,1):
        span=Q(dx**2+dy**2,25)
        area=Q(o*dy,5)
        assert abs(float(span)-2-2*c.geometry[j][0])<1e-10
        assert abs(float(area)-o*c.geometry[j][1])<1e-10
        print('rod squared, signed area',j,o,span,area)
# All source permutations preserve probabilities exactly at common rescaling.
def perm(r):
    return [r[i]/sum(r)*r[j]/(r[j]+r[k]) for i,j,k in itertools.permutations(range(3))]
base=list(map(Q,['0.16','1.47','0.54']))
assert perm(base)==perm([12*x for x in base]) and sum(perm(base))==1
print('source rank',*[str(u) for u in perm(base)])
for i in range(8):
    a,b=[v['rows'] for v in data[2*i:2*i+2]]
    assert max(abs(x['first']-y['first']) for x,y in zip(a,b))>.02
    assert timed.error(a,b,[k for k in a[0] if k not in ('first','ordered','residual')])<1e-9
# Exploratory replicated comparison: variance using source factor shared over two pilot copies.
pilots,weights,_=json.load(open('future.json'))
for j,w in enumerate(weights,1):
    var=w*pilots[0]**2+(1-w)*pilots[-1]**2-pilots[j]**2
    assert abs(var-w*(1-w)*(pilots[0]-pilots[-1])**2)<1e-12
    print('second pilot excess',j,var)
# Replay an exact solver degeneracy with source launch proportions (1,2,3) vs (2,4,6).
assert perm([Q(1),Q(2),Q(3)])==perm([Q(2),Q(4),Q(6)])
print('solver scaling replay passed')
for speed,expected in [(1,Q(1,8)),(2,Q(1,12))]:
    x,y,z=Q(speed),Q(3*speed),Q(3)
    assert x/(x+y)*z/(z+y)==expected
assert (Q(1,8)+Q(1,12))/2==Q(5,48)
assert (Q(1,8)**2+Q(1,12)**2)/2-Q(5,48)**2==Q(1,2304)
print('solver controls 1/8,1/12, mixture pilot 5/48, variance 1/2304')
for p in pilots:
    print('trials for >=99% probability of at least one W-before-T',int(np.ceil(np.log(.01)/np.log1p(-p))))
# Repeat full time calculation without decimal serialization for the precision audit.
for n in (0,7,15):
    x=timed.run(c.fixtures[n],False)
    y=timed.run(c.fixtures[n],True)
    print('unrounded refinement and residual',n,timed.error(x,y),max(abs(r['residual']) for r in y))
assert data[6]['rows'][1]['first']>=.57618 and data[7]['rows'][1]['first']<=.495954
check=json.load(open('challenge.json'))
assert min(m['first'] for a in check['result'] for m in a['mix'])>.042378
for j,r in enumerate(check['result']):
    for k,m in enumerate(r['mix'],1):
        print('matched',j,k,'max first',m['first'],'max ordered',m['ordered'])

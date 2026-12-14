import json,numpy as np,hashlib
from itertools import product
from pathlib import Path
from design import design
from apparatus import experiment
from network import readings
from issue import digest
rows=json.load(open('records.json'))
with np.load('frequencies.npz') as data:
    for i,row in enumerate(rows):
        assert row['sha256']==[digest(data[f'r{i}_{j}']) for j in range(4)]
        # Explicit independent old/new memory registers for both reset pulses.
        if i%5==0:
            p=data[f'r{i}_0']
            w=np.arange(2)
            charge=np.indices(p.shape[1:]).sum(0)
            assert np.max(abs(np.einsum('iabk,abk->i',p,charge)-row['initial']))<1e-10
            factor=p.sum((1,2))
            both=np.einsum('ik,jl->ijkl',factor,factor)
            assert abs((both*(w[:,None]+w)).sum((2,3)).mean()-row['resetHeat'])<1e-10
            # Offloaded energy includes the retained banks and both counters.
            assert abs(2*(p*(charge-w)).sum((1,2,3)).mean()+row['resetHeat']-2*row['initial'])<1e-10
print('Primary probability hashes and reset control verified')
for a,b in zip(json.load(open('predictions.json')),json.load(open('bridge-records.json')),strict=True):
    assert a['case']==b['case']
    for g,z in [(1,a),(2,b)]:assert digest(readings(a['case'],g)[0])==z['hash']
print('All bridge unit and double probability hashes verified')
# Independent spatial trial. Reader knows only the local step and change
# between adjacent frames. The unknown starting orientation drops out.
def reader(tags):
    z=0j
    for delta,turn in reversed(tags):z=1j**delta+1j**turn*z
    return int(round(z.real**2+z.imag**2))
for route in ('EEN','EWN'):
    answer=sum(({'E':1,'W':-1,'N':1j}[r] for r in route),0j)
    truth=round(abs(answer)**2)
    misses=0
    for frames in product(range(4),repeat=3):
        tags=[(('ENWS'.index(r)-frames[i])%4,(frames[(i+1)%3]-frames[i])%4)
              for i,r in enumerate(route)]
        assert reader(tags)==truth
        misses+=reader([(d,0) for d,t in tags])!=truth
    print('route, unsigned length, span squared, uncorrected misses/64',route,len(route),truth,misses)
    assert misses

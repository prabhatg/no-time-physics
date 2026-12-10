"""Score isolated gauge histograms, audit all lower marginals, keep failures."""
import csv
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter
from predict import from_stage

def read(name):
    with open(name) as f:
        return list(csv.DictReader(f))
masks=read('masks.csv')
gauges=read('stage.csv')
pred=read('forecast.csv')
def select(d,a,n):
    return [x for x in d if x['arm']==a and int(x['n'])==n]
result=[]
marginals=0
for y in pred:
    a,n=y['arm'],int(y['n'])
    data=select(masks,a,n)
    assert sum(Q(x['mass']) for x in data)==1
    hit=sum(Q(x['mass'])*Q(x['hit']) for x in data)
    assert hit==Q(y['actual_expected'])
    for x in data:
        assert Q(x['hit'])+Q(x['miss'])==1
        assert Q(x['silent'])+Q(x['hit'])==Q(x['admitA'])*Q(x['admitB'])
        assert Q(x['unused'])+Q(x['waste'])==n+15
    for k in range(1,4):
        for sites in combinations(range(4),k):
            dist=Counter()
            for x in data:
                dist[tuple(x['mask'][i] for i in sites)]+=Q(x['mass'])
            assert len(dist)==2**k and set(dist.values())=={Q(1,2**k)}
            marginals+=1
    for power,target in enumerate((1,46,46**2+9,46**3+3*46*9)):
        assert sum(Q(x['mass'])*int(x['span'])**power for x in data)==target
    if a!='fair':assert hit!=Q(y['independent'])
    for e,reader in product((-1,0,1),('fine','coarse')):
        records={int(x['mark']):Q(x['mass']) for x in select(gauges,a,n)
                 if int(x['offset'])==e and x['reader']==reader}
        transfer=from_stage(n,records,reader=='coarse')
        assert transfer==Q(y['ideal_from_stage'])
        assert (transfer!=hit)==a.endswith('_slip')
        ambiguous=1-records.get(2,0) if reader=='coarse' else Q(0)
        if reader=='coarse':
            assert ambiguous=={'even':Q(7,8),'odd':1,'fair':Q(15,16)}[a.split('_')[0]]
        result.append(dict(arm=a,n=n,offset=e,reader=reader,ambiguous=ambiguous,
                           stage_prediction=transfer,hit=hit,observed_minus_stage=hit-transfer,
                           observed_minus_independent=hit-Q(y['independent'])))
    print(a,n,'per 18432:',hit*18432,'residual:',(hit-transfer)*18432)
assert len(result)==60 and marginals==140
print('All 140 subset checks passed with repetitions across n and settings.')
print(sum(r['observed_minus_stage']!=0 for r in result),'expected stage failures across 60 correlated comparisons')
with open('results.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(result)

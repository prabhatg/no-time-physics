"""Check the independent packet ledger, reading losses, balance residuals, and competing identifications."""
import csv
from pathlib import Path
def rows(name):
    with open(name+'.csv') as src:return list(csv.DictReader(src))
def index(name):
    return {r['id']:r for r in rows(name)}
def iv(row,*keys):return sum(int(row[k]) for k in keys)
cases,records,dump,results=map(index,['cases','records','dump','results'])
led={(r['id'],r['stage']):r for r in rows('ledger')}
assert len(led)==336 and len(dump)==168 and set(dump)==set(cases)==set(results)==set(records)
count=0
for i,c in cases.items():
    rec,report,d=records[i],results[i],dump[i]
    l,m=led[i,'M'],led[i,'F']
    for row,stage in [(l,1),(m,2)]:
        assert iv(row,'input')==180004*stage==iv(row,'material','reader','remote','heat','work','reset')
        assert iv(row,'reset')==4*stage
        assert all(0<=iv(row,k)<=v for k,v in [('material',1800),('reader',300),('remote',300)])
        t='m' if stage==1 else 'f'
        if stage==1 and int(c['lost']):
            assert all(rec[t+k]=='' for k in 'xyhk')
            continue
        bias=3 if c['kind']=='turn_Y' else 0
        assert iv(row,'work')==12*iv(rec,t+'x')+20*(iv(rec,t+'y')+bias)+15*iv(rec,t+'h')
        assert iv(rec,t+'k')==iv(row,'material')+int(c['zero'])+(c['boundary']=='inclusive')*iv(row,'reader')
    assert iv(d,'dump')==iv(m,'reader','material','remote')==iv(d,'reader','material','remote')
    assert iv(d,'dump','heat','work','reset')==iv(d,'input')==360008
    if int(c['lost']):
        assert report['error']==report['actual_dy']==''
    else:
        # The unseen energy change fixes the signed error, independently of the predictor.
        unobserved=['remote','heat']+(['reader'] if c['boundary']=='material' else [])
        assert 20*int(report['error'])==iv(l,*unobserved)-iv(m,*unobserved)
        count+=1
assert count==84

def case(kind,b='material',z=0):
    return next(records[i] for i,c in cases.items() if c['kind']==kind and c['boundary']==b and
                int(c['zero'])==z and c['lost']=='0')
def equal(a,b,keys=('mx','my','mh','mk','fx','fy','fh','fk')):
    return all(a[k]==b[k] for k in keys)
assert equal(case('steady_Y'),case('late_Y'),['fx','fy','fh','fk'])
assert not equal(case('steady_Y'),case('late_Y'))
assert equal(case('turn_Y',z=30),case('retain_Y',z=-30))
assert equal(case('reader_Y'),case('remote_Y'))
assert not equal(case('reader_Y'),case('return_Y'))
assert equal(case('reader_Y','inclusive'),case('return_Y','inclusive'))
for b in ('material','inclusive'):
    for z in range(-30,31,30):
        assert equal(case('heat_Y',b,z),case('turn_Y',b,z))
# The common fractional change cannot be inferred from any ratio alone.
for t in 'mf':
    a,b=case('global_XYH'),case('quiet')
    assert all(int(a[t+j])*200==int(b[t+j])*199 for j in 'xyh')
# Allow independent additive zeros at both contacts, and quantify their worst effect.
assert max(abs(i-j) for i in range(-30,31) for j in range(-30,31))==60
assert all(abs(i-j)<60 for i in range(-29,30) for j in range(-29,30))
print('336 ledgers, 168 resets, 84 hidden-flow identities, boundary and origin counterexamples verified.')

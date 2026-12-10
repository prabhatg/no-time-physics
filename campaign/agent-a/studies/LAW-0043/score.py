"""Check frozen forecasts and issued ledgers. Report any failures explicitly."""
import csv
def rows(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def near(x,y):return abs(float(x)-float(y))<=1e-10
def key(row):return row['truth'],row['reach'],row['policy']
actual={key(a):a for a in rows('results')}
expected={key(a):a for a in rows('forecast')}
assert len(actual)==18 and actual.keys()==expected.keys()
miss=[];n=0
for k,r in actual.items():
    for col in ['I','S','D','abstain','survival']:
        p=expected[k][col]
        if not p:
            print('Exploratory',k,col,r[col]);continue
        n+=1
        if not near(r[col],p):miss.append([k,col,p,r[col]])
def total(r,fields):return sum(float(r[f]) for f in fields.split())
out=rows('outcomes')
assert len(out)==72
for (k,reach,p),a in actual.items():
    obs=[r for r in out if r['truth']==k and r['policy']==p]
    assert len(obs)==4 and near(sum(float(r['issued']) for r in obs),5/16)
    assert near(sum(float(r['joint_return']) for r in obs),a['survival'])
    assert near(sum(float(r['issued_return']) for r in obs),float(a['survival'])*5/16)
ledger=rows('issued')
assert len(ledger)==36
for r in ledger:
    assert near(total(r,'reject correct false_call abstain unwritten'),1)
    assert near(total(r,'reject recovered failed'),1)
    assert near(total(r,'spent unused'),r['reserved'])
    if r['mode']=='undo':assert near(total(r,'blanks failed'),0)
arms=rows('reach')
assert len(arms)==54
for r in arms:
    assert int(r['reading'])==int(r['zero'])+{'short':10,'long':13}[r['reach']]
    assert int(r['sites'])=={'short':5,'long':6}[r['reach']]
for p in sorted({r['policy'] for r in ledger}):
    select=[r for r in ledger if r['policy']==p and r['mode']=='retain']
    worst=max(float(r['false_call']) for r in select)
    least=min(float(r['correct']) for r in select)
    print(p,'max wrong, min right per issue','%.9f'%abs(worst),'%.9f'%abs(least))
print('Scored',n,'predictions. Mismatches:',miss)
assert n==89 and not miss

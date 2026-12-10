"""Score precommitted forecasts and log all missed and ambiguous cases."""
import csv
from collections import Counter
from infer import forecast, infer


def read(name):
    with open(name+'.csv',newline='') as f:
        rows = list(csv.DictReader(f))
    data = {r.pop('id'):r for r in rows}
    assert len(data)==len(rows)==2016 and all(data)
    return data


def write(name, rows):
    with open(name+'.csv','w',newline='') as f:
        writer = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


rec = read('records')
out = {}
for i, record in rec.items():
    assert list(record) == ['D','R','L']
    d = int(record['D'])
    predicted = forecast(d)
    row = {k+law: str(predicted[law][pos]) for pos,k in enumerate(('r','l')) for law in 'FSD'}
    r, h = (int(record[k]) if record[k] else None for k in ('R','L'))
    row['fitR'], row['fitL'], row['fit'] = infer(d,r,h)
    out[i] = row

truth, cases, frozen = map(read, ('truth','cases','forecast'))
assert rec.keys()==truth.keys()==cases.keys()==frozen.keys()
results, scores = [], []
for i, row in out.items():
    got = {**rec[i], **truth[i], **row}
    expected = frozen[i]
    assert list(got)==list(expected) and len(got)==23
    fields = [k for k in got if got[k] != expected[k]]
    results.append(dict(id=i,**got))
    scores.append(dict(id=i,compared=len(got),differences=len(fields),
                       fields='|'.join(fields),expected='|'.join(expected[k] for k in fields),
                       observed='|'.join(got[k] for k in fields)))
write('results', results)
write('scores', scores)
print('Compared', sum(x['compared'] for x in scores), 'fields.',
      sum(x['differences'] for x in scores), 'differences.')
for law in ['follow','share','drag','mask']:
    for lost in '0123':
        rows = [out[i] for i,c in cases.items() if c['law']==law and c['lost']==lost]
        print(law, 'lost',lost, 'issued',len(rows),'remaining models',
              sorted(Counter(r['fit'] or 'abstain' for r in rows).items()))
for col in ('fitR','fitL','fit'):
    counts = Counter(out[i][col] for i,c in cases.items() if c['lost']=='0')
    print('complete', col, sorted(counts.items()))
assert not any(s['differences'] for s in scores)

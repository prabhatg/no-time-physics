"""Apply the registered instruments to records, then open truth and compare."""
import csv
from fractions import Fraction as F
from infer import infer


def read(name):
    with open(name + '.csv', newline='') as f:
        rows = list(csv.DictReader(f))
    data = {r.pop('id'): r for r in rows}
    assert len(rows) == len(data) == 315 and all(data)
    return data


def write(name, rows):
    with open(name + '.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


fields = 'q x h inlet outlet k0 k1 b j'.split()
methods = ('old', 'gross', 'split')
records = read('records')
pred = {}
for i, rec in records.items():
    assert list(rec) == fields
    pred[i] = infer(**{k: int(v) if v else None for k, v in rec.items()})

truth, design, expected = map(read, ('truth', 'cases', 'forecast'))
assert records.keys() == design.keys() == truth.keys() == expected.keys()
results, scores = [], []
for i, (*points, lo, hi) in pred.items():
    y = int(truth[i]['y'])
    case = design[i]
    out = dict(**records[i], y=y)
    for name, point in zip(methods, points, strict=True):
        out[name] = point
        err = None if point is None else y - point
        out[name+'_err'] = err
        out[name+'_in'] = None if err is None else int(abs(err) <= 3)
    out.update(lo=lo, hi=hi)
    out = {k: '' if v is None else str(v) for k, v in out.items()}
    assert len(out) == 21 and out.keys() == expected[i].keys()
    bad = [k for k, v in out.items() if expected[i][k] != v]
    scores.append(dict(id=i, compared=len(out), differences=len(bad),
                       fields='|'.join(bad), predicted='|'.join(expected[i][k] for k in bad),
                       observed='|'.join(out[k] for k in bad)))
    valid = all(int(case[k]) == 0 for k in ('parasitic', 'misroute', 'bypass'))
    results.append(dict(id=i, **out, kind=case['kind'], lost=case['lost'],
                        interval_in='' if lo is None else int(lo <= y <= hi),
                        conditional=int(valid)))
write('results', results)
write('scores', scores)
print('compared', sum(r['compared'] for r in scores),
      'fields, differences', sum(r['differences'] for r in scores))
complete = [r for r in results if r['lost'] == 'none']
eligible = [r for r in complete if r['conditional']]
for label, group in [('all', results), ('matched', complete), ('conditional', eligible)]:
    for method in methods:
        errors = [F(r[method+'_err']) for r in group if r[method] != '']
        print(label, method, 'exact', errors.count(0), 'within', sum(abs(e) <= 3 for e in errors),
              'available', len(errors), 'issued', len(group))
    hits = [r['interval_in'] for r in group if r['interval_in'] != '']
    print(label, 'interval hits', sum(hits), 'of', len(hits))
for kind in dict.fromkeys(r['kind'] for r in complete):
    rows = [r for r in complete if r['kind'] == kind]
    counts = [sum(int(r[m+'_in']) for r in rows) for m in (*methods, 'interval')]
    print(kind, *counts, 'of', len(rows))
assert not any(r['differences'] for r in scores)

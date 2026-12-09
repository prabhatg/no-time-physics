"""Print B138–B157 accounting from a checkout or a local per-batch release tree."""
import csv
from collections import Counter
import json
from pathlib import Path
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
def read_csv(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))
def read_json(path):
    return json.loads(path.read_text())

def add_receipts(rows, result):
    status_map = {'observed':'returned', 'read':'returned', 'missed':'missed_return',
                  'exhausted':'exhausted_record'}
    for row in rows:
        raw = row['status'].replace(' ', '_')
        status = status_map.get(raw, raw)
        assert status in ('returned', 'missed_return', 'exhausted_record')
        result['issued_configurations'] += 1
        result[status + '_configurations'] += 1

def quantify_ledger(path, result, label):
    records = read_csv(path)
    for r in records:
        for name in ('issued','returned','missed_return','exhausted','positive','negative_accepted','vetoed'):
            result[label + name] += int(r[name])
        assert int(r['issued']) == sum(int(r[k]) for k in ('returned','missed_return','exhausted'))
        assert int(r['returned']) == sum(int(r[k]) for k in ('positive','negative_accepted','vetoed'))
    result[label + 'profile_settings'] += len(records)

def count_batch(b, ids):
    folder = root/'experiments'
    if not folder.is_dir():
        folder = root/f'B{b}'/'files'/'experiments'
    out = Counter()
    weights = {}
    for identifier in ids:
        d = folder/identifier
        if b <= 140:
            receipts = read_csv(d/'records.csv')
            scores = read_csv(d/'scores.csv')
            assert {r['trial'] for r in receipts if r['status']=='observed'} == {r['trial'] for r in scores}
            add_receipts(receipts,out)
            out['scored_channel_rows'] += len(scores)
        elif b <= 144:
            rows = read_csv(d/'measurements.csv')
            add_receipts(rows,out)
            for r in rows:
                if r['status']=='read':
                    out['scored_channel_rows'] += 1
                    if r['role']=='held out':
                        out['returned_heldout'] += 1
        elif b <= 147:
            rows = read_csv(d/'readings.csv')
            add_receipts(rows,out)
            out['scored_channel_rows'] += sum(bool(r['observed']) for r in rows)
        elif b <= 150:
            out['score_settings'] += len(read_csv(d/'scores.csv'))
            quantify_ledger(d/'trial-ledger.csv',out,'shots_')
            extra = d/'initial'
            if extra.is_dir():
                out['extra_score_settings'] += len(read_csv(extra/'scores.csv'))
                quantify_ledger(extra/'trial-ledger.csv',out,'extra_shots_')
        elif b <= 153:
            rows = read_csv(d/'scores.csv')
            out['scored_channel_rows'] += len(rows)
            out['returned_heldout'] += sum(not c['control'] for c in read_json(d/'protocol.json')['cases'])
            for r in rows:
                w = tuple(float(r[k]) for k in ('issued_mass','returned_mass','missed_mass','exhausted_mass','terminal_paths'))
                assert abs(w[0]-sum(w[1:4]))<1e-10 and abs(w[0]-1)<1e-12
                if r['case'] in weights:
                    assert weights[r['case']]==w, 'A channel uses a distinct population'
                weights[r['case']] = w
        else:
            rows = read_csv(d/'scores.csv')
            add_receipts(rows,out)
            out['scored_channel_rows'] += sum(bool(r['measured']) for r in rows)
            extra = d/'extension'/'scores.csv'
            if extra.is_file():
                extra_rows = read_csv(extra)
                extra_counts = Counter()
                add_receipts(extra_rows,extra_counts)
                extra_counts['scored_channel_rows'] = sum(bool(r['measured']) for r in extra_rows)
                out.update({'extension_' + k:v for k,v in extra_counts.items()})
    if weights:
        out['distinct_weighted_preparations'] = len(weights)
        out['terminal_paths_once_per_preparation'] = int(sum(w[4] for w in weights.values()))
        out['max_preparation_exhaustion_mass'] = max(w[3] for w in weights.values())
        out['max_preparation_missed_mass'] = max(w[2] for w in weights.values())
    if b == 149:
        datasets = []
        for sub, profile in [('T398','0'),('T399/initial','0'),('G461/initial','0'),('G462','1')]:
            records = read_csv(folder/sub/'trial-ledger.csv')
            datasets.append([{k:v for k,v in r.items() if k!='profile'} for r in records if r['profile']==profile])
        assert all(x==datasets[0] for x in datasets)
    if b == 150:
        old = 'T402/initial' if (folder/'T402'/'initial').is_dir() else 'T402'
        cohorts = [read_csv(folder/name/'trial-ledger.csv') for name in [old,'G463','G464']]
        for conditional, selected, joint in zip(*cohorts, strict=True):
            assert conditional['case'] == selected['case'] == joint['case']
            assert conditional['returned'] == selected['returned'] == joint['returned']
            assert conditional['positive'] == joint['positive']
            assert int(conditional['returned']) - int(conditional['vetoed']) == int(selected['positive'])
    if b == 157:
        rows = [read_csv(folder/name/'scores.csv') for name in ['T418','T419','G480','G482']]
        assert [(r['status'],r['instrument']) for r in rows[0]] == [(r['status'],r['instrument']) for r in rows[1]]
        assert [(r['status'],r['measured']) for r in rows[2]] == [(r['status'],r['measured']) for r in rows[3]]
    return dict(out)

t, g = 370, 433
for batch in range(138,158):
    nt = 3 if batch%2==0 else 2
    ids = [f'T{i}' for i in range(t,t+nt)] + [f'G{i}' for i in range(g,g+5-nt)]
    print(json.dumps({'batch':batch, **count_batch(batch, ids)}, sort_keys=True))
    t += nt
    g += 5-nt

from pathlib import Path
from itertools import combinations, permutations
from fractions import Fraction
from collections import defaultdict
import csv
import hashlib
import json
import platform
import numpy as np
import scipy
from scipy.special import j0, eval_laguerre

ROOT = Path(__file__).resolve().parent
SEED = 870219
STRENGTHS = np.array([.015, .045])

def response(order, coupling):
    """Calculate the chain sum by a prefix sum over earlier comparable events."""
    values = np.zeros((len(order)+1, len(coupling)))
    total = np.zeros(len(coupling))
    for label in order:
        at = int(label)
        past = np.zeros(len(coupling))
        while at:
            past += values[at]
            at -= at & -at
        term = 1 - coupling*past
        total += term
        at = int(label)+1
        while at < len(values):
            values[at] += term
            at += at & -at
    return .5*(1-coupling*total)

def histogram(order):
    return tuple(sum(all(seq[j]<seq[j+1] for j in range(k-1))
                     for seq in combinations(order,k)) for k in range(len(order)+1))

def polynomial(hist, a):
    return sum(Fraction(h,2)*(-a)**i for i,h in enumerate(hist))

def exact_event_recurrence(order, event_ids, a):
    first = list(event_ids)
    second = {event: rank for event,rank in zip(first,order)}
    candidates = {}
    for j,target in enumerate(first):
        candidates[target] = 1 - a*sum(candidates[p] for p in first[:j] if second[p]<second[target])
    return (1-a*sum(candidates.values()))/2

def write_csv(name, header, rows):
    with (ROOT/name).open('w', newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)

def controls():
    a = Fraction(1,4)
    for perm in permutations(range(5)):
        known = polynomial(histogram(perm),a)
        assert known == exact_event_recurrence(perm,[89,2,71,4,53],a)
        assert abs(response(perm,np.array([float(a)]))[0]-float(known))<1e-13
    groups = defaultdict(list)
    for p in permutations(range(6)):
        hist = histogram(p)
        groups[hist[2]].append((polynomial(hist,Fraction(1,2)),p,hist))
    pairs = []
    for group in groups.values():
        best = max(row[0] for row in group)
        least = min(row[0] for row in group)
        hi = min(row for row in group if row[0]==best)
        lo = min(row for row in group if row[0]==least)
        pairs.append((best-least,lo,hi))
    width = max(p[0] for p in pairs)
    _,lo,hi = min(row for row in pairs if row[0]==width)
    assert width>0 and lo[2][:3]==hi[2][:3]
    data={'orders_checked_at_n5':120,'orders_examined_at_n6':720,'coupling':'1/2',
          'lower':{'order':lo[1],'chains':lo[2],'response':str(lo[0])},
          'upper':{'order':hi[1],'chains':hi[2],'response':str(hi[0])},'gap':str(width)}
    (ROOT/'exact_controls.json').write_text(json.dumps(data,indent=2)+'\n')

def main():
    rng = np.random.default_rng(SEED)
    raw, summary = [], []
    for mean in (12,48,108):
        values = []
        for sample in range(1600):
            n = int(rng.poisson(mean))
            order = rng.permutation(n)
            k = response(order, STRENGTHS)
            raw.append((mean,sample,n,*k))
            values.append((n,*k))
        data = np.array(values)
        for col,a in enumerate(STRENGTHS,start=1):
            observed = data[:,col]
            exact = .5*j0(2*np.sqrt(a*mean))
            se = observed.std(ddof=1)/np.sqrt(len(observed))
            resid = observed - .5*eval_laguerre(data[:,0].astype(int),a)
            cond_se = resid.std(ddof=1)/np.sqrt(len(resid))
            passed = abs(observed.mean()-exact)<=4.5*se+2e-12 and abs(resid.mean())<=4.5*cond_se+2e-12
            summary.append((mean,a,observed.mean(),exact,se,(observed.mean()-exact)/se,resid.mean(),cond_se,passed))
    write_csv('samples.csv',['mean_n','sample','n','response_0.015','response_0.045'],raw)
    write_csv('ensemble.csv',['mean_n','a','observed','bessel_prediction','standard_error','z','laguerre_residual','laguerre_se','pass'],summary)
    controls()
    assert all(row[-1] for row in summary),summary
    print('six ensemble cells and exact controls passed')

if __name__ == '__main__':
    main()


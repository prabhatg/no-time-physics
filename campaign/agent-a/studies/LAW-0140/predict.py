"""Record-only predictor. Refuse malformed records. No access to B, C, N or truth."""
from fractions import Fraction as Q
from collections import defaultdict
import csv
err=Q(1,1000)
def decide(lo,hi):
    assert lo<=hi
    return '+' if lo>0 else '-' if hi<0 else '?'
def bracket(rows,t,e=err):
    if len(rows)!=65 or t<=0:return None
    grid=dict(rows)
    if len(grid)!=65 or any(j*t/64 not in grid for j in range(65)):return None
    a=[grid[j*t/64] for j in range(65)]
    if any(a[j]-e>min(a[:j])+e for j in range(1,65)):return None
    # Monotone function bounded by the two endpoint sums even for
    # adversarial, correlated measurement uncertainty.
    low=(1+t)*(a[-1]-e)-(sum(a[:-1])/64+e)
    high=(1+t)*(a[-1]+e)-(sum(a[1:])/64-e)
    return low/t,high/t,decide(low,high)
def origin(a0,ah,h,e=err):
    assert 0<h<Q(1,2)
    # G0=A0−B0 ≤ A0−(A0−Ah)/2h. Use the same A0 in both terms.
    return (a0-e)-(a0-ah-2*e)/(2*h)
def read():
    records=defaultdict(list)
    with open('photons.csv') as f:
        for row in csv.DictReader(f):records[row['sector']].append((Q(row['t']),Q(row['A'])))
    return records
records=read()
with open('predictions.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('sector target lower upper sign'.split())
    for key,rows in records.items():
        t=max(u for u,a in rows)
        if len(rows)==2:
            hi=origin(dict(rows)[0],dict(rows)[t],t)
            w.writerow([key,'origin','',hi,'-' if hi<0 else '?'])
            print(key,'origin upper',float(hi),'-' if hi<0 else '?')
            continue
        res=bracket(rows,t)
        assert res==bracket(rows[::-1],t)==bracket(rows[1::2]+rows[::2],t)
        assert bracket(rows[:-1],t)==bracket(rows[:-1]+rows[:1],t)==bracket(rows[:1],t)==None
        w.writerow([key,'local',*res])
        print(key,*['%.6f'%float(v) for v in res[:2]],res[2])
        if key=='1_large':
            a0,at=dict(rows)[0],dict(rows)[t]
            lower=(at-err)-(a0-at+2*err)/(2*t)
            print('positive channels only, G(1/2) lower',lower)
            assert lower>0
assert bracket([(Q(j,64),Q(9)) for j in range(65)],Q(1),Q(0))==(9,9,'+')
print('constant A=9 gives G=9. Missing and duplicate records rejected.')

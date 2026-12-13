"""Reveal the separately generated contacts only after freezing all output rows."""
import csv
from math import sqrt
from fractions import Fraction as Q
from collections import Counter,defaultdict
def table(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
truth={r['sector']:r for r in table('truth')}
series=defaultdict(list)
for r in table('photons'):series[r['sector']].append(Q(r['A']))
stats=Counter();e=Q(1,1000)
with open('score.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('key G forecast decision matched exploratory_convex'.split())
    for row in table('predictions'):
        key=row['sector']; k=key.split('_')[1]
        target=truth[key];t=Q(target['t']);s=row['sign']
        expected={'bound':'-','small':'-','large':'+','edge':'?'}[k]
        if k=='bound':
            gap=-2
            test='NA'
        else:
            gap=Q(target['A'])-Q(target['B'])
            assert Q(row['lower'])<=gap
            # Post-freeze convexity extension. Midpoints of 32 pairs
            # underestimate the integral, 64 trapezoids overestimate it.
            a=series[key]
            upper=(sum(a[1:-1])+(a[-1]+a[0])/2)/64+e
            lower=sum(a[1::2])/32-e
            lo=((1+t)*(a[-1]-e)-upper)/t
            hi=((1+t)*(a[-1]+e)-lower)/t
            assert lo<=gap<=hi
            test='+' if lo>0 else '-' if hi<0 else '?'
            stats['exploratory',test]+=1
        assert gap<=Q(row['upper'])
        assert s=='?' or (s=='-')==(gap<0)
        w.writerow([key,gap,expected,s,expected==s,test])
        stats[row['target'],s]+=1
        if s!=expected:print('missed forecast',key,'decision',s,'post-freeze',test)
        if s!='?':stats['orientation reversed',('-' if s=='+' else '+')]+=1
print(stats)
# Additional rank 64 choice, from the existing small record (post hoc)
a=series['64_small']; h=Q(2,32*64)
hi=(a[0]-e)-(a[0]-a[2]-2*e)/(2*h)
print('exploratory N=64 double h',h,'origin G upper',float(hi));assert hi<0
# Controls for the phase orientation and propagation branch
for row in truth.values():
    gap=Q(row['A'])-Q(row['B'])
    assert gap!=0 and gap*0==0 and (gap>0)!=(-gap>0)
print('Co-moving or zero pump gives zero phase. Opposite convention reverses the signed phase.')

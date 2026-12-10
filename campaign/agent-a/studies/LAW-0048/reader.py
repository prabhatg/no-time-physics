"""Isolated count instrument. Only the public columns, streamed on stdin."""
import csv,sys
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

def intersect(bands):
    a,b=zip(*bands)
    return max(a),min(b)
def band(r):
    assert [n for n,x in r]==[7,4099,8209,16391]
    n0,x0=r[0]
    assert all(y[1]>x[1] for x,y in zip(r,r[1:]))
    return intersect([(F(x-x0-1,n-n0),F(x-x0+1,n-n0)) for n,x in r[1:]])
def C(d):return (d+1/d)/2
def span(d):return 1000*(d*d-1)/(d*d+1)
def live(k):
    val=F(1)
    for key in ['PB','MB','OB']:
        q=1/(2*k[key])
        val*=((1-q*q)/(1+q*q))**2
    return val
def screen(records):
    assert len(records)==48
    if any(r['reported']=='NA' for r in records):return 'missing',[],[]
    paths=defaultdict(list)
    for r in records:
        a=paths[r['source']+r['target']]
        assert int(r['id'])==len(a)+1
        a.append((int(r['emit']),int(r['reported'])))
    lo,hi={},{}
    for i,j in combinations('OPMB',2):
        L,H=intersect([band(paths[i+j]),band(paths[j+i])])
        if L>H or L<=1:return 'asymmetric',[],[]
        lo[i+j],hi[i+j]=L,H
    if max(lo['OP'],lo['OM'])>min(hi['OP'],hi['OM']):return 'invalid',[],[]
    if lo['PM']>hi['OP']*hi['OM'] or hi['PM']<lo['OP']*lo['OM']:return 'invalid',[],[]
    def residual(a,b):return (C(a['PB'])+C(a['MB']))/2-C(b['OP'])*C(b['OB'])
    x,y=residual(lo,hi),residual(hi,lo)
    if x>0 or y<0:return ('positive' if x>0 else 'negative'),[x,y],[]
    s,t=live(lo),live(hi)
    return 'compatible',[x,y],[span(lo['OP']),span(hi['OP']),1/hi['PB'],1/lo['PB'],s,t,s,t,s*s,t*t]

measurements=defaultdict(list)
for row in csv.DictReader(sys.stdin):
    measurements[row['batch']].append(row)
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['batch','gate','rlo','rhi']+[i+j for i in ['span','recoil','survival','visibility','double'] for j in ['_lo','_hi']])
for batch,r in measurements.items():
    verdict,limits,outputs=screen(r)
    out.writerow([batch,verdict,*(limits or ['NA']*2),*(outputs or ['NA']*10)])

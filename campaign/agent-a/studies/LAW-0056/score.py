"""Score the raw marginals by exact pairing. Decimal CSV is for display."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
import csv

def pair(a,b):
    out=Counter()
    for (h,x),n in a.items():
        for (k,y),m in b.items():
            out[h*k,x+y]+=n*m
    return out

def sums(c):
    return tuple(sum(w*x**i for x,w in c.items()) for i in range(3))

def mse(a,b):
    n,x,y=sums(a)
    m,v,w=sums(b)
    return Q(m*y+n*w-2*x*v,n*m)

def shift(c,j):
    return {x+j:w for x,w in c.items()}

def jitter(c,offset):
    out=Counter()
    for j in [-2,0,0,2]:
        out.update(shift(c,offset+j))
    return out

def mean(c):
    n,x,y=sums(c)
    return Q(x,n)

def avg(c):
    return Q(sum(x*n for (h,x),n in c.items()),sum(c.values()))

data=defaultdict(Counter)
for r in csv.DictReader(open('raw.csv')):
    if r['variable']=='position': continue
    data[r['route'],r['clock'],r['variable']][int(r['hit']),int(r['value'])]+=int(r['integer_mass'])
pre={p['route']:p for p in csv.DictReader(open('forecast.csv'))}
rows={}
for r in csv.DictReader(open('cases.csv')):
    key=r['route']
    L,S,k,ca,cb,p=map(int,list(r.values())[1:])
    full=[]
    for kind in 'AB':
        c=data[key,kind,'reading']
        full.append(c if k==1 else pair(c,c))
    a,b=[{x:w for (hit,x),w in c.items() if hit} for c in full]
    pa,pb=[Q(sum(n for (hit,x),n in c.items() if hit),sum(c.values())) for c in full]
    both=pa*pb
    exact=Q(sum(w*b.get(x,0) for x,w in a.items()),sum(a.values())*sum(b.values()))
    C=mse(a,b)
    va=mse(a,a)/2
    vb=mse(b,b)/2
    H=va+vb
    A,B=mean(a),mean(b)
    assert C-H==(A-B)**2
    ja,jb=jitter(a,0),jitter(b,2)
    H2=(mse(ja,ja)+mse(jb,jb))/2
    common=sum(mse(shift(a,j),shift(b,j+2)) for j in [-2,0,0,2])/4-H2
    split=mse(ja,jb)-H2
    assert split==(A-B-2)**2 and common==split-4
    scale=k*L**2
    tol=Q(scale,100)
    fa,fb=[k*avg(data[key,t,'fuel']) for t in 'AB']
    fields=dict(pa=pa,pb=pb,both=both,A=A,B=B,fuelA=fa,fuelB=fb,varA=va,varB=vb,C=C,H=H,D=C-H,common=common,split=split)
    err=max(abs(float(v)-float(pre[key][name]))/max(1,abs(float(pre[key][name]))) for name,v in fields.items())
    assert err<=1e-10,(key,err)
    onlyA,onlyB,none=pa*(1-pb),pb*(1-pa),(1-pa)*(1-pb)
    assert both+onlyA+onlyB+none==1
    rows[key]=dict(route=key,**fields,onlyA=onlyA,onlyB=onlyB,neither=none,agreement_given_pair=exact,
                   agreement_per_issue=both*exact,heatA=fa+k,heatB=fb+k,unusedA=k*ca-fa,unusedB=k*cb-fb,
                   allA=k*avg(data[key,'A','reading']),allB=k*avg(data[key,'B','reading']),
                   within=abs(A-B)<=tol,hit_target=abs(A-scale)<=tol and abs(B-scale)<=tol,
                   common_appears_equal=abs(common)<=tol**2,split_appears_equal=abs(split)<=tol**2,
                   max_error=err)
with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows['cal'],lineterminator='\n')
    w.writeheader()
    for r in rows.values():
        w.writerow({k:format(float(x),'.12g') if isinstance(x,(float,Q)) else x for k,x in r.items()})
print('case     delivery     delivered A      delivered B    exact | pair    near means / both on target')
for k,r in rows.items():
    print(f"{k:14} {float(r['both']):.7f} {float(r['A']):14.7f} {float(r['B']):14.7f} {float(r['agreement_given_pair']):12.8f}  {r['within']} {r['hit_target']}")
e=rows['eight']
tests=dict(
  mean_transfer=all(rows[k]['within'] and rows[k]['hit_target'] for k in ['six','eight']),
  individual=e['agreement_given_pair']<Q(1,10),
  rivals=all(abs(e['B']-v)>Q(64,10) for v in [32,48]),
  memory=abs(rows['memory_eight']['B']-e['A'])>Q(64,10),
  stretch=all(rows['stretch'][f]==e[f] for f in e if f!='route'),
  join=all(e[t]-rows['joined'][t]>20 for t in ['A','B']),
  masking=rows['cal']['common_appears_equal'] and not rows['cal']['split_appears_equal'])
print('Moment forecasts checked:',len(fields)*len(rows))
for k,v in tests.items(): print(k,'PASS' if v else 'FAIL')

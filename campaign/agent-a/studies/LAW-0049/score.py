"""Combine both quadratures before forming any sign. Audit losses separately."""
import csv
from fractions import Fraction
from collections import defaultdict,Counter

def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def save(name,keys,data):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(keys)
        w.writerows(data)
def parity(x):
    return {'20':1,'02':1,'11':-1}.get(x,0)
def bound(x):
    return '0' if abs(x)<1e-12 else format(x,'.12g')
joint=defaultdict(dict)
for r in read('ports'):
    j=joint[r['case'],r['cartridge'],r['axis']]
    key=r['test'],r['witness']
    assert key not in j
    j[key]=float(r['probability'])
groups=defaultdict(dict)
for r in read('energy'):
    groups[r['case']][r['cartridge'],r['axis']]=r
def results():
    for name,g in groups.items():
        assert len(g)==4
        cor=defaultdict(float)
        missed=0
        for (role,axis),r in g.items():
            cells=joint[name,role,axis]
            assert len(cells)==21 and abs(sum(cells.values())-1)<1e-11
            if role=='active' and axis=='X':
                raw=sum(parity(x)*p for (x,y),p in cells.items())
            cor[role]+=sum(parity(x)*parity(y)*p for (x,y),p in cells.items())
            missed+=int(r['blocked'])/4
        # Full diagnostic truth above is sealed off from decisions on incomplete blocks.
        call,ratio='withhold','NA'
        if not missed and abs(cor['control'])>.1:
            q=cor['active']/cor['control']
            ratio=bound(q)
            if abs(q)>.01:call='positive' if q>0 else 'negative'
        d=g['active','X']
        yield [name,d['survival'],d['double'],d['field'],d['bound'],bound(raw),bound(cor['active']),
               bound(cor['control']),ratio,call,d['mark'],missed,d['latch_heat'],d['detector_energy']]
columns='case survival double field bound raw_X corr control ratio call mark missing latch_heat detector_energy'.split()
save('results',columns,results())
checks=[]
def compare(name,key,u,v):
    if u in ('NA','positive','negative','withhold'):
        ok=u==v
    else:
        ok=v!='NA' and abs(float(Fraction(u))-float(v))<=1e-11
    checks.append([name,key,u,v,'pass' if ok else 'miss'])
truth={r['case']:r for r in read('results')}
for r in read('forecast'):
    for k in columns[1:]:compare(r['case'],k,r[k],truth[r['case']][k])
for t in read('port_forecast'):
    name,role,axis,x,y,p=t.values()
    compare(name,'_'.join([role,axis,x,y]),p,joint[name,role,axis][x,y])
assert len(checks)==1940
save('scores',['case','metric','predicted','actual','status'],checks)
print('Registered comparisons',Counter(r[-1] for r in checks))
for bad in [r for r in checks if r[-1]!='pass'][:10]:print('Mismatch',bad)
for a,b,expect in [('floating','keyed',True),('floating','private',False),('twice','bypass2',True),('three','unwrite',True)]:
    error=max(abs(v-joint[b,g,j][k]) for (n,g,j),d in joint.items() if n==a for k,v in d.items())
    print(a,b,'largest absolute port difference',bound(error))
    assert (error<=1e-11)==expect

import csv,math,sys

def load(path):
    with open(path) as f:return list(csv.DictReader(f))
ref=load('probe.csv')
trial=load(sys.argv[1])
assert len(ref)==96
for a,b in zip(ref,trial,strict=True):
    assert a.keys()==b.keys()
    for k,x in a.items():
        if k=='label' or x=='':
            assert x==b[k]
        else:
            assert math.isclose(float(x),float(b[k]),rel_tol=2e-6,abs_tol=2e-11),(k,a,b)
    assert float(b['error'])<1e-10 and float(b['bareLeak'])<1e-10
    assert float(b['ladderMin'])>-1e-10 and float(b['grad'])>0
    assert float(b['slopeLeak'])>1e-8 and float(b['ladderLeak'])>1e-5
for k in ['wick','ladder','trans']:
    g=[[float(a[k]) for a in trial[j:j+4]] for j in range(0,len(trial),4) if trial[j][k]]
    print(k,len(g),'increasing',sum(a[0]<a[1]<a[2]<a[3] for a in g),
          'decreasing',sum(a[0]>a[1]>a[2]>a[3] for a in g))
print('smooth improvements',*[sum(float(trial[i+step]['smooth'])<float(trial[i]['smooth'])
                                  for i in range(0,96,12)) for step in (4,8)])

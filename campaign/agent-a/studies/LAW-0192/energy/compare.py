from pathlib import Path
import sys,math,csv
d=Path(sys.argv[1])
def read(path):
    with open(path) as f:return list(csv.DictReader(f))
old,new=read('probe.csv'),read(d/'probe.csv')
assert len(old)==len(new)==8
for a,b in zip(old,new):
    for k in a:
        if k in ('N','plane','inner','null'):assert a[k]==b[k]
        elif k=='pure':assert float(b[k])<1e-10
        else:assert math.isclose(float(a[k]),float(b[k]),rel_tol=1e-5,abs_tol=1e-8),(k,a,b)
for A,B in zip(new[::2],new[1::2]):
    ratios=[float(A[key])/float(B[key]) for key in ('full05','inner05','two2')]
    assert all(x>0 and abs(x-1)>.05 for x in ratios)
    stable=all(abs(float(z['full05'])/float(z['full025'])-1)<.05 for z in (A,B))
    assert stable==(int(A['N'])!=1024)
    print(A['N'],'full inner two',' '.join('%.4f'%x for x in ratios),'stable',stable)
old,new=[p.read_text().splitlines() for p in (Path('close.log'),d/'close.log')]
assert len(old)==len(new)==8
for a,b in zip(old,new):
    assert a.split()[:3]==b.split()[:3]
    for i in (3,5): assert math.isclose(float(a.split()[i]),float(b.split()[i]),rel_tol=.002)

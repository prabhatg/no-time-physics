import csv,math,sys
def read(path):
    with open(path) as f:return list(csv.reader(f))
a,b=map(read,sys.argv[1:])
assert len(a)==len(b) and a[0]==b[0]
for x,y in zip(a,b):
    assert len(x)==len(y)
    for l,r in zip(x,y):
        if l!=r:assert math.isclose(float(l),float(r),abs_tol=5e-10,rel_tol=2e-10)

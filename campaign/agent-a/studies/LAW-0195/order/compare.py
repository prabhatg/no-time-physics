from csv import reader
import sys, math
for k,(a,b) in enumerate(zip(reader(open('numbers.csv')),reader(open(sys.argv[1])),strict=True)):
    if k==0:
        assert a==b
        continue
    assert a[:3]==b[:3] and float(b[3])<1e-9
    for x,y in zip(a[4:],b[4:],strict=True):
        assert math.isclose(float(x),float(y),rel_tol=1e-6,abs_tol=1e-11)
assert k==24
print('Replayed 24 numerical contour diagnostics')

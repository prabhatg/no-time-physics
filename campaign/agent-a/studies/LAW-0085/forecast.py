"""No access to matrices, mode labels or direct readings in predict()."""
import json
from math import sqrt,log,expm1
A = log(2*4096/.01)

def upper(k,N):
    if not k: return -expm1(-A/N)
    if k==N: return 1.
    p = lo = k/N
    hi = 1.
    for _ in range(60):
        u = (lo+hi)/2
        if u==1: break
        if p*log(p/u)+(1-p)*log((1-p)/(1-u)) > A/N:
            hi = u
        else:
            lo = u
    return hi

def predict(counts,quad):
    N = sum(counts[0])
    a,b,c = [k/N for k in counts[0]]
    assert a>.1
    z = [2*k/N-1 for k in quad]
    center = (b*complex(*z[:2])-c*complex(*z[2:]))/a
    B = [0]+[upper(N-row[0],N) for row in counts[6:8]]
    D = upper(counts[8][0],N)
    delta,eps = sqrt(A/(2*N)),sqrt(4*A/N)
    return dict(center=[center.real,center.imag],D=D,B=B,
                radii=[(sqrt(D)+sqrt(f)+2*delta+(b+c)*eps)/a for f in B])

if __name__=='__main__':
    import apparatus as lab
    rows = []
    for power in lab.budgets:
        for i in range(6):
            for mode in lab.modes:
                raw = lab.observe(i,mode,power)
                rows.append(dict(i=i,mode=mode,power=power,**raw,
                                 **predict(raw['counts'],raw['quad'])))
    print(json.dumps(rows,separators=(',',':')))

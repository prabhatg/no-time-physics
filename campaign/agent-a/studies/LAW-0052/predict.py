"""Direct forecasts from the scalar difference map. No simulated drives or scorer."""
import csv
from itertools import product
from math import pi, sin
from fractions import Fraction as F


def solve(d, m):
    gap = 200
    for _ in range(m):
        gap += d - 2 * round(24 * sin(2 * pi * gap / 2400))
    return (200 + m*d - gap)//2


def fmt(value):
    return '' if value is None else str(value)


def estimate(law, d, linked, tail, meter):
    ta, tb, tc = tail
    ea, eb, ec, el, lost = meter
    j = solve(d, linked)
    pa, pb, pc = 2400*(100+ta), 200+(2400+d)*(100+tb), 2400*(100+tc)
    da = 0 if law == 'follow' else j
    db = da-2*j
    dc = j if law in ('drag','mask') else 0
    extra = 3*j if law == 'mask' else 0
    D = 2*j+ea-eb
    R = None if lost & 1 else da-dc+ea-ec
    L = None if lost & 2 else extra-da-db-dc+el
    # Independently test integer inequalities, with doubled values for half marks.
    rset = hset = combined = ''
    for code, r2, h2, allow2 in [('F',0,2*D,36), ('S',D,0,12), ('D',0,-D,24)]:
        r_ok = R is None or -24 <= 2*R-r2 <= 24
        h_ok = L is None or -allow2 <= 2*L-h2 <= allow2
        if R is not None and r_ok:
            rset += code
        if L is not None and h_ok:
            hset += code
        if r_ok and h_ok and lost != 3:
            combined += code
    drive = 2600*(300+ta+tb+tc)
    work = pa+pb+pc-200+da+db+dc
    return dict(D=D,R=fmt(R),L=fmt(L),A=pa+da,B=pb+db,C=pc+dc,K=2*j,
                work=work,heat=drive-work,load=100*linked+extra,
                reserve=20000-100*linked-extra,switch=2,reset=3,total=drive+20005,
                rF=0,rS=F(D,2),rD=0,lF=D,lS=0,lD=-F(D,2),
                fitR=rset,fitL=hset,fit=combined)


offsets = [(a,b,c,a*b*c//36,0) for a,b,c in product((-6,6), repeat=3)]
offsets += [(0,0,0,0,lost) for lost in range(4)]
cases, forecasts = [], []
for pos, (d, m, t, law, e) in enumerate(product(
        (-72,-48,-24,0,24,48,72), (0,50,100), ((0,0,0),(1,2,3)),
        ('follow','share','drag','mask'), offsets), 1):
    key = f'e{pos:04d}'
    cases.append(dict(id=key,d=d,linked=m,ta=t[0],tb=t[1],tc=t[2],law=law,
                      ea=e[0],eb=e[1],ec=e[2],el=e[3],lost=e[4]))
    forecasts.append(dict(id=key,**estimate(law,d,m,t,e)))
for name, rows in [('cases',cases), ('forecast',forecasts)]:
    with open(name+'.csv','w',newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

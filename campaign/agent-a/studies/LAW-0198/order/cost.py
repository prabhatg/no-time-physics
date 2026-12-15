"""Independent rational envelopes from certified energies and scored counts."""
import csv
from fractions import Fraction as F
rows={int(s[3]):list(map(int,s[4:])) for s in csv.reader(open('cert.csv'))
          if s[:3]==['768','face','1.0']}
def beat(i):
    def gap(k):
        y=rows[k]
        return y[0]-y[i+1], y[1]-y[i]
    l,h=gap(2)
    a,b=gap(0)
    assert l>0 and a>0
    return F(l,b),F(h,a)
linear=beat(4)
forward=beat(2)
diff=max(abs(x-y) for x in linear for y in forward)
print('crossing difference at most ppb',1+int(diff*10**9))
def click(n,A):
    def resp(r):
        q=F(n-1)/(n-1+r*r)
        return 1-q**A
    return resp
seen=[]
for row in open('meter.log'):
    if not row.startswith('d n A'):continue
    d,n,A,B,_,C=map(int,row.split()[-6:])
    seen.append((d,n))
    R=click(n,A)
    l,h=linear
    # Independent interval upper bound on nonlinear rival
    upper=h*(1-3*(1-h)**2)
    assert F(4,5)<l<h<1
    delta=R(l)-R(upper)
    assert delta>F(33,10000)
    # Joint click over all 4 independent arms (positive orientation).
    p=R(h)*R(1)*click(n,B)(1)*click(n,C)(1)
    assert p<F(18,100000)
    # Equiprobable distinguishing TV² bound for the full transcript.
    tv2=10**9*A*diff**2/(n-1)
    print(d,n,'TV² upper ppm',int(tv2*10**6)+1,'contrast lower ppm',int(delta*10**6))
    assert tv2<F(8120,10**6)
assert len(set(seen))==len(seen)==8
assert 2_000_000*F(33,10000)**2>20

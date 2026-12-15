"""Exact physical challenge. Python 3.12, z3-solver 4.15.4."""
from fractions import Fraction as R
from itertools import product
from collections import Counter
import z3 as z

print("Z3", z.get_version_string())
costs = [R(1), R(3,4), R(4,3)]
for c in costs:
    m = 3*c/2
    defects = [4*c - (2*(m+d)+c) for d in (0,R(1,10))]
    print("C m H0 delta(F-M) tuned detuned",c,m,4*c,*defects)
    assert defects == [0,R(-1,5)]
    for target in costs:
        d = 4*target-(2*m+target)
        print("  C held out",target,"delta",d)
        assert (d==0) == (target==c)

def loop(x):
    v = [(x,0),(x+1,0),(x+1,1),(x,1)]
    return list(zip(v,v[1:]+v[:1]))

for x in (1,2):
    for sign in (1,-1):
        flux = Counter()
        for edges,q in [(loop(0),1),(loop(x),sign)]:
            for a,b in edges:
                flux[min(a,b),max(a,b)] += q if a<b else -q
        div = Counter()
        for (a,b),q in flux.items():
            div[a] += q
            div[b] -= q
        energy = sum(q*q for q in flux.values())
        print("x sign flows(sorted edges) max|div| energy",x,sign,
              *[flux[k] for k in sorted(flux)],max(map(abs,div.values())),energy)
        assert not any(div.values()) and energy == (8-2*sign if x==1 else 8)

# Sorted local edge order [bottom,right,top,left] for each face.
outer = (3,1)
def support(i,token):
    if token == '-':
        return set()
    if token == 'F':
        return set(sum(loop(i),()))
    return set(loop(i)[outer[i]])
def valid(t):
    return support(0,t[0]).isdisjoint(support(1,t[1]))

def exchange(t,i,veto):
    if t[i]=='-' or (veto and t[1-i]!='-'):
        return t
    u = list(t)
    u[i] = 'F' if t[i]=='M' else 'M'
    return tuple(u) if valid(u) else t

def sweep(t,order,veto):
    for i in order:
        t = exchange(t,i,veto)
    return t

states = [t for t in product('-MF', repeat=2) if valid(t)]
orders = [(0,1),(1,0)]
s = [1,1,-1,-1]
def refl(i,j,edge=False):
    return R(1,2)-int(i==j) if edge else int(i==j)-R(s[i]*s[j],2)
for edge,i,j in product((False,True),range(4),range(4)):
    assert sum(refl(i,k,edge)*refl(j,k,edge) for k in range(4)) == int(i==j)
for veto,order in product((False,True),orders):
    for t in states:
        u = sweep(t,order,veto)
        print("veto",int(veto),"order",order,''.join(t),"->",''.join(u))
        assert sweep(u,order[::-1],veto) == t and valid(u)
        assert u.count('-') == t.count('-')
        if veto or '-' in t:
            assert u == sweep(t,order[::-1],veto)
    assert sweep(('M','-'),order,veto)==('F','-')
    assert sweep(('-','M'),order,veto)==('-','F')
    mid = sweep(('M','M'),order,veto)
    record = Counter()
    for i,j in product(range(4),repeat=2):
        a,b = (refl(k,outer[h]) if mid[h]=='F' else int(k==outer[h])
               for h,k in enumerate((i,j)))
        if not a*b:
            continue
        # In reverse priority, loser remains blocked until winner returns.
        assert set(loop(0)[i]).isdisjoint(set(loop(1)[j]))
        print("  M edges",i,j,"amplitude before edge coin",a*b)
        for p,q in product(range(4),repeat=2):
            record[(int(i==outer[0]),int(j==outer[1]))] += (
                a*b*refl(p,0,True)*refl(q,0,True))**2
    print("  distribution",[(k,str(record[k])) for k in sorted(record)])
    assert sum(record.values())==1
    assert record[1,1] == (1 if veto else R(1,4))
    assert veto or record[order] == R(3,4)

def check(label,expected,*constraints,show=()):
    solver = z.Solver()
    solver.add(*constraints)
    status = solver.check()
    print(label,status,*([f"{v}={solver.model().eval(v)}" for v in show]
                          if status==z.sat else []))
    assert status == expected

m,c,d,e,b,w = z.Reals('m c d e b w')
check("unequal costs",z.unsat,2*m+c==4*c,2*m+d==4*d,c!=d)
check("vacuum no work",z.unsat,c>0,b==w,b==w+4*c)
check("one-shot battery",z.sat,c==1,b==w+4*c,w==0,show=(b,w))
n = z.Int('n')
check("shared link integer repair",z.unsat,6+n*n==8)
# H0 evolution gives a diagonal map, so forbidden off-diagonal
# weight vs 3/4 on the isolated face after summing neutral tags.
check("scalar generator",z.unsat,e==0,4*e==3)
check("partial records",z.unsat,4*(c+d)<3,4*b<=1+4*c,1<=b+d)
check("sharp common error",z.sat,c==d,4*(c+d)==3,4*b<=1+4*c,1<=b+d,show=(c,d,b))

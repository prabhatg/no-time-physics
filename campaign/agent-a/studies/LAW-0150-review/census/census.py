"""Direct rank-seven support test on 0111. Run from this directory."""
import csv, hashlib, os, subprocess, sys, tempfile
from pathlib import Path
from sympy import symbols, zeros, Rational, Matrix, Poly, expand, cancel, factor, sympify
import z3

X = symbols('u0:26')
p = zeros(26,1)
with open('cubic0111.csv') as f:
    for row in f:
        i,j,k,l,c = row.split()
        p[int(i)] += X[int(j)]*X[int(k)]*X[int(l)]*Rational(c)
mass = [zeros(14,23) for _ in range(3)]
with open('couplings.csv') as f:
    for row in csv.DictReader(f):
        if row['f']=='0111':
            mass[int(row['sector'])][int(row['row']),int(row['col'])] += int(row['entry'])*X[int(row['eta'])]
assert [m.todok() for m in mass] == [
 {(1,10):X[12], (1,5):X[13], (8,10):X[17], (0,17):X[18], (0,15):X[19],
  (2,17):X[22], (7,22):X[24], (13,22):X[25]},
 {(9,13):-X[16], (9,9):-X[25], (4,19):X[23], (4,18):-X[24]},
 {(10,12):X[16], (10,11):-X[25], (3,20):-X[23], (3,16):-X[24]}]
ex = [6,7,8,9,10,11,0,1,2,3,4,5,18,19,20,21,23,22,12,13,14,15,17,16,25,24]
swap = dict(zip(X, [X[i] for i in ex]))
assert all(ex[j]==i and p[i].xreplace(swap)==p[j] for i,j in enumerate(ex))

# Upper bounds on L count each two-by-two block as at most one plus
# its second pivot indicator. Both colors have the same rank.
active = [16,23,17,22,24,25]
def upper(a,b,h,k,y,z):
    return 2 + h + k + (y or z) + 2*((a or z)+(b or y))
def support(n):
    return {j for i,j in enumerate(active) if n>>i&1}
# (nonzero,zero), all remaining variables arbitrary. Also use exchange.
tests = [((16,23),(24,25)), ((24,16,23),(25,)), ((24,16,22),(25,)),
         ((24,25,17),(16,23)), ((24,25),(16,23,17,22)),
         ((17,22,24),(16,25)), ((24,25,16),())]
def covered(s):
    return any(set(o)<=a and not set(z)&a for o,z in tests for a in (s,{ex[j] for j in s}))
candidates = [n for n in range(64) if upper(*(j in support(n) for j in active))>=7]
assert [n for n in candidates if not covered(support(n))]==[17,21,34,42]
print('VERIFIED support count before unit tests',len(candidates),'uncovered',17,21,34,42)

# Independently allow the two determinant pivots in the rank bound.
flags = [z3.Bool('u'+str(i)) for i in range(26)]
def bit(i): return z3.If(i,1,0)
def rankbound(f):
    return (2+bit(z3.And(f[13],f[17]))+bit(z3.And(f[19],f[22]))+bit(z3.Or(f[24],f[25]))
            +2*bit(z3.Or(f[16],f[25]))+2*bit(z3.Or(f[23],f[24])))
def chart(f):
    return z3.And(f[16],f[24],*[z3.Not(f[i]) for i in (22,23,25)])
flip=[flags[i] for i in ex]
s=z3.Solver()
s.add(rankbound(flags)>=7, z3.Not(chart(flags)), z3.Not(chart(flip)))
use = [z3.Bool('use'+str(i)) for i in range(len(tests))]
for a,(o,z) in zip(use,tests):
    for f in (flags,flip):
        s.add(z3.Implies(a,z3.Not(z3.And(*[f[i] for i in o],*[z3.Not(f[i]) for i in z]))))
assert s.check(*use)==z3.unsat
for a in use:
    assert s.check(*[b if b is not a else z3.Not(b) for b in use])==z3.sat
print('VERIFIED dropping any one exclusion admits an extra Boolean support')
print('VERIFIED Z3 rank >=7 outside both charts and all tested opens UNSAT')

# Torus test. Differentiate BEFORE specializing. The basis change is invertible.
W = sum(x*y for x,y in zip(X,p))/4
assert Matrix([W.diff(x) for x in X]).applyfunc(expand)==p
W = expand(W.xreplace({X[3]:X[3]+X[5], X[5]:X[3]-X[5],
                       X[9]:X[9]+X[11], X[11]:X[9]-X[11]}))
idx = [1,3,5,13,7,9,11,19,15,21]+active
wt = Matrix([[1,i,j] for i,j in [(1,2),(-1,0),(2,3),(-1,2),(-1,-2),(1,0),(-2,-3),
             (1,-2),(0,1),(0,-1),(-1,0),(1,0),(-2,-1),(2,1),(0,-1),(0,1)]])
assert all(list(Matrix([m])*wt)==[4,0,0] for m in Poly(W,[X[i] for i in idx]).monoms())
def system(ones,zeroset):
    assert wt[[idx.index(i) for i in ones],:].rank()==len(ones)
    q={X[i]:int(i in ones) for i in ones+zeroset}
    v=','.join(str(X[i]) for i in idx if X[i] not in q)
    eq=',\n'.join(str(expand(6*W.diff(X[i]).xreplace(q))).replace('**','^').replace(' ','')
                   for i in sorted(idx,key=lambda i:str(X[i])))
    return v+'\n0\n'+eq+'\n'
def basis(src):
    with tempfile.TemporaryDirectory() as d:
        inp,out=Path(d)/'in',Path(d)/'out'
        inp.write_text(src)
        subprocess.run([os.getenv('MSOLVE','msolve'),'-f',inp,'-g','2','-o',out],check=True)
        return out.read_text()
full = sys.argv[1:] == ['full']
assert full or sys.argv[1:] in ([], ['certificate'])
replay=''
for o,z in tests:
    src=system(o,z)
    entry=hashlib.sha256(src.encode()).hexdigest()+'\n'
    if full:
        out=basis(src)
    else:
        out=Path('unit.log').read_text().split(entry)[1].split(']:')[0]+']:\n'
    assert '#field characteristic: 0' in out and out.strip().endswith('[1\n]:')
    replay+=entry+out
assert replay==Path('unit.log').read_text()
print('VERIFIED seven normalized systems match stored msolve [1] records')


# Check the surviving chart directly. No factor involving another free variable is divided out.
x,y,z,t=X[16],X[24],X[17],X[21]
sub={X[i]:sympify(0) for i in (22,23,25)}
for i,j,v in [(7,5,X[3]),(13,9,-X[11]),(15,15,0),(19,1,0),(9,13,0),
              (1,19,y*(t-3*y)/(3*x)), (3,7,z*(18*y-t)/(6*x)), (22,3,x*(t-3*y)/t)]:
    g=factor(p[i].xreplace(sub))
    c=factor(g.diff(X[j]))
    assert c and cancel(g-c*(X[j]-v))==0
    assert all(a in ({x,y,t} if j==3 else {x,y}) for a in c.as_powers_dict() if a.free_symbols)
    if j==3: assert factor(g.subs(t,0))==-2*x**2*y
    sub[X[j]]=sympify(v)
    sub={u:a.subs(X[j],v) for u,a in sub.items()}
assert not any(cancel(a) for a in p.xreplace(sub))
print('VERIFIED complete cubic chart pivots and exchange. L <=3 on surviving chart.')

assert sub[X[13]]==0 and sub[X[22]]==0
for h in (0,1):
    pt={u:0 for u in X}
    pt.update({x:1,y:1,z:h,t:3,X[12]:1,X[18]:1})
    for col in (Matrix(X),Matrix(X).xreplace(swap)):
        w=col.xreplace(sub).xreplace(pt)
        q=dict(zip(X,w))
        assert not any(p.xreplace(q))
        assert [m.xreplace(q).rank() for m in mass]==[3,2,2]
print('VERIFIED exact cubic rank (3,2,2) witnesses on each of 17,21,34,42')
m,h,s=z3.Ints('m h s')
q=z3.Solver()
q.add(m>=1,h>=0,s>=0,h<m,2*h==m+s)
assert q.check()==z3.sat
q.add(z3.Or(m+s<=h+s,m+h<=h+s,2*m<=h+s))
assert q.check()==z3.unsat
print('VERIFIED early H valuation SAT without H row, UNSAT with it')

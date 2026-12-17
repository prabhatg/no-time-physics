from z3 import *

print(get_version_string())
# Normalize start to one odd coordinate, and first step +y.
# Inversion of all parity bits exchanges the two roles.
p=[[Int(f'p{i}_{j}') for j in range(3)] for i in range(6)]
d=[[p[(i+1)%6][j]-p[i][j] for j in range(3)] for i in range(6)]
s=Solver()
s.set(timeout=20000)
for q,t in zip(p,[(1,0,0),(1,1,0)]):
    s.add(*[v==c for v,c in zip(q,t)])
for i,((x,y,z),v) in enumerate(zip(p,d)):
    s.add(Or(x%2!=y%2,x%2!=z%2),Sum([Abs(w) for w in v])==1)
    for u in p[:i]:
        s.add(Or([x!=y for x,y in zip(u,p[i])]))
s.add(Or(*[d[i][j]!=-d[i+3][j] for i in range(3) for j in range(3)],
          *[Sum([Abs(d[i][j]) for i in range(3)])!=1 for j in range(3)]))
result=s.check()
print('nonstandard cover hexagon',result)
if result==sat:
    print(s.model())
assert result==unsat
# Unit Gram with only xy off-diagonal. Positive upper minors.
g=Real('g')
s=Solver()
s.add(g==RealVal('1/2'),1-g*g>0,2-2*g!=2)
result=s.check()
print('equal contacts, unequal diagonal',result)
assert result==sat
print('g',s.model()[g],'short diagonal squared',s.model().eval(2-2*g))

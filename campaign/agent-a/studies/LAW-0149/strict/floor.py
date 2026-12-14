"""Extension bound and a saturating central ray. Characters 0,1,2."""
from ambient import basis,Model,char,triples,Span,compute,include
from variation import Base,combine
from obstruction import closed,mul
from z3 import Ints, Solver, sat, unsat, Or
B={1,6,7,8,9,11,12}
A=set(range(13))-B
U=basis(False)
M=Model((0,1,1,1))
def cols(i,L):return [u for u in U[i] if u[1] in L]
def rank(i,L):
 t=Span()
 for u in cols(i,L):
    out={j:r for j,r in M.transfer(u).items() if j[1] in L}
    assert all(char(j)==char(u) for j in out)
    t.push(out,{})
 return triples(t.piv)
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
d0=triples(cols(0,B))
e=rank(-1,B)
a0=triples(cols(0,A))
ar,ad=rank(-1,A),rank(0,A)
assert minus(minus(a0,ar),ad)==(0,0,0)
sections=[u for u in cols(1,{11,12}) if u[2]==0]
assert all(not M.transfer(u) for u in sections)
print('A0',a0,'incoming',ar,'outgoing',ad)
print('B0',d0,'incoming',e,'closed polynomial columns',triples(sections))
floor=minus(triples(sections),minus(d0,e))
pairs=minus(floor,(3,3,3))
print('H1 floor',floor,'pair floor',pairs)
assert e==(1,0,0) and pairs==(4,3,3)
# Independent column test for saturation. Closed polynomial inputs at the split point.
V,dec=compute(M,False)
F=Base('0111')
w=combine(F.A,[int(j in (12,13,16,17)) for j in range(26)])
closed(M,w)
assert not mul(w,w)
images=Span()
for j,(u,r) in enumerate(V[1].items()):
 assert r=={u:1} and u[2]==0
 y=mul(w,include(u))
 closed(M,y)
 rest,z=dec[2].reduce(M.retract(y),{})
 assert not rest and all(char(k)==char(u) for k in z)
 if z: print('column',j,sorted((list(V[2]).index(k),str(c)) for k,c in z.items()))
 images.push(z,{})
print('balanced leading ranks',triples(images.piv))
assert minus(triples(V[1]),triples(images.piv))==floor
# Stress the image bound and its reliance on the injection.
for drop,expect in [(False,unsat),(True,sat)]:
 s=Solver()
 counts=Ints('l q qc')
 for j,h in enumerate(counts):
    s.add(h>=0,h+3>=floor[j]-(int(drop) if j==0 else 0))
 s.add(sum(counts)<10)
 print('allow one lost invariant column',drop,s.check())
 assert s.check()==expect

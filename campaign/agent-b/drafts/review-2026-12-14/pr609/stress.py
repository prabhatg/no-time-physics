import itertools, sympy as sp
# 24-cell vertices (F4/D4 roots): permutations of (+-1,+-1,0,0)
V=set()
for p in itertools.permutations([1,1,0,0]):
  for s in itertools.product([1,-1],repeat=4):
    V.add(tuple(a*b for a,b in zip(p,s)))
V=sorted(V); axes=[v for v in V if v>tuple(-x for x in v)]
def symvec(n): return [n[i]*n[j] for i in range(4) for j in range(i,4)]
M=sp.Matrix([symvec(n) for n in axes])
print('24-cell axes',len(axes),'rank of nn^T span',M.rank())
# traceless part rank
T=sp.Matrix([[r[k] for k in range(10)] for r in M.tolist()])
# four orthogonal spokes star used by A
y=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
sp4=[tuple(sp.Rational(2*a-1,2) for a in yi)+(sp.Rational(-1,2),) for yi in y]
G=sp.Matrix([[sum(a*b for a,b in zip(u,v)) for v in sp4] for u in sp4]); print('A spokes Gram',G)
N=sp.Matrix(sp4).T; print('self-stress dim of 4-spoke star', len(N.nullspace()))
# 8-spoke doubled star (both signs of each line): balanced stresses
sp8=sp4+[tuple(-x for x in v) for v in sp4]
N8=sp.Matrix(sp8).T; ns=N8.nullspace(); print('8-spoke (with antipodes) self-stress dim',len(ns))
S=sp.Matrix([[sum(vec[i]*symvec(sp8[i])[k] for i in range(8)) for k in range(10)] for vec in ns]); print('stress tensors spanned by 8-spoke star',S.rank())

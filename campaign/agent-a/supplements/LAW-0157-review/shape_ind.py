from lift import *
from geometry import v
v[8]=0
R=exact(relations(2,v,None))
B=[m for m in basis(2) if m not in R]
mat=[]
for r in sym():
 p=shape([int(k==r) for k in sym()])
 A=rat({(2,mul(m,n)):w for n,w in p.items() for m in [(0,5)]},R)
 C=rat({(2,mul(m,n)):w for n,w in p.items() for m in [(1,3)]},R)
 D=rat({(2,mul(m,n)):w for n,w in p.items() for m in [(2,4)]},R)
 mat.append([A.get(k,0)+C.get(k,0)+D.get(k,0) for k in B])
T=sp.Matrix(mat).T
print(T.rref()[0][:T.rank(),:])
Y=T.rref()[0][:T.rank(),:];Y=Y*sp.ilcm(*[x.q for x in Y])
U=(Y.T*10**14).row_join(sp.eye(12)).lll()
for r in U.tolist():
 w=r[1:]
 if w[0]*w[2]*w[3]:
  print(w)
  sectors(2,v,shape(w),10009,True)

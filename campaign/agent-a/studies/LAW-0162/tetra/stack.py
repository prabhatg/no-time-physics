import csv, sympy as s, z3
from itertools import product, combinations
from flint import nmod_mat
odd=[''.join(map(str,t)) for t in product(range(3),repeat=4) if t[0]==1 and sum(t)%2==0]
def parse(x):
 v=[0]*13
 for z in x.split():
  coeff,k=z.split('*')
  v[odd.index(k)]=s.Rational(coeff)
 return v
rows=[]
for tag,L,d,r,e,kind,x in list(csv.reader(open('basis.csv')))[1:]:
 if tag=='sharp' and kind=='odd covector' and (L=='--++' or (L=='-+-+' and d=='-1')):
  rows.append(parse(x));print(L,d,e,x)
T=s.Matrix(rows)
piv=T.T.rref()[1]
det=T[list(piv),:].det()
print('pivot rows',piv,'det',det)
assert T.shape==(17,13) and det
for p in (10009,10039):
 A=nmod_mat([[int(x.p)*pow(int(x.q),-1,p)%p for x in L] for L in T.tolist()],p)
 assert A.rank()==13
x=z3.Reals(' '.join('x'+m for m in odd))
def solve(M):
 Z=z3.Solver()
 for row in M.tolist():Z.add(sum(z3.RealVal(str(a))*b for a,b in zip(row,x))==0)
 Z.add(z3.Or([t!=0 for t in x]))
 return Z.check()
assert solve(T)==z3.unsat and solve(T[1:,:])==z3.unsat and solve(T[:8,:].col_join(T[9:,:]))==z3.sat
print('nonzero common odd null unsat, delete redundant unsat, delete plus sat')
J=[10,11,11,11]
c2=[24]*4
for L in ([-1,-1,1,1],)*3+([-1,1,-1,1],)*2:
 slope=sum(2*L[i]*J[j]*J[k] for i,j,k in product(range(4),repeat=3) if len({i,j,k})==3)
 assert -1200<slope<0
 for i in range(4):
  c2[i]+=sum(4*L[j]*L[k] for j,k in combinations(range(4),2) if i not in (j,k))
 print('L',L,'slope',slope,'remaining c2',c2)
assert c2==[4]*4

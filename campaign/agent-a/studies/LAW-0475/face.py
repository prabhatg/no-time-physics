"""Independent endpoint construction, exact Z3 exclusion of the rest of the reduced face."""
from fractions import Fraction as F
from matrix import mat
from itertools import product
from pathlib import Path
import z3

def zq(x):return z3.RealVal(str(x))
def endpoints(n,e,cols,kind):
    lam=(4*n*e-1)/(2*n-1)
    # kind = number of distinct spectator labels
    def spec(a):
        if 0 in a or len(set(a))!=kind:return F(0)
        return F(1,3 if kind==1 else 6)
    def coefficient(k,z,i,j,l):
        a=[0]*z+[1]*i+[2]*j+[3]*l
        if k:
            L=F((-1)**k,3*2**n) if not j+l else F(0)
            X=-spec(a)/(4*n) if k==1 else F(0)
        else:
            L=F(sum(all(x==0 or x==r for x in a) for r in (1,2,3)),3*2**n)
            X=sum(spec(a[:s]+a[s+1:]) for s in range(n))/(4*n)
        return lam*L+(1-lam)*X
    return [coefficient(*key) for key in cols]

rows=['N\te\tspectator_colors\tvector_in_matrix_column_order']
for n in (2,3):
    A,D,cols=mat(n)
    X=z3.RealVector('x',len(cols))
    def dot(row):return z3.Sum([int(y)*x for x,y in zip(X,row) if y])
    for e in [F(1,8),F(1,4),F(3,8)]:
        p=F(2,3)+2*(1-2*e)/(3*(2*n-1))
        beta=(1-e)/3-p/2
        S=z3.Solver()
        S.add(*[dot(row)>=0 for row in A.toarray()])
        S.add(*[dot(row)==zq(y) for row,y in zip(D,[1,n*e,beta])])
        V=[]
        for kind in range(1,n):
            v=endpoints(n,e,cols,kind)
            S.push()
            S.add(*[x==zq(y) for x,y in zip(X,v)])
            assert S.check()==z3.sat
            S.pop()
            rows.append(f"{n}\t{e}\t{kind}\t"+' '.join(map(str,v)))
            V.append(v)
        if n==2:
            S.add(z3.Or([x!=zq(y) for x,y in zip(X,V[0])]))
        else:
            a,b=V
            i=next(i for i in range(len(a)) if a[i]!=b[i])
            t=(X[i]-zq(a[i]))/zq(b[i]-a[i])
            S.add(z3.Or([t<0,t>1]+[x!=zq(y)+t*zq(w-y) for x,y,w in zip(X,a,b)]))
        assert S.check()==z3.unsat
        print('N',n,'e',e,'p',p,'vertices sat',len(V),'outside hull unsat')
Path("vertices.tsv").write_text('\n'.join(rows)+'\n')

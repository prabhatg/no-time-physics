"""Finite witness and exact maps for an even tetraquadric. No dependence on other studies."""
from itertools import product,combinations
from random import Random
import os, subprocess, sympy as s
ijk=list(product(range(3),repeat=4))
def smooth(M,p):
    terms={m:M[m[2]*3+m[3],m[0]*3+m[1]] for m in ijk}
    code=[f'ring R={p},(a,b,c,d),dp; ideal I; poly P;']
    for h in product(range(2),repeat=4):
        poly=[]
        for m,k in terms.items():
            if k:
                poly.append(str(k)+''.join(f'*{z}^{2-u if t else u}' for t,z,u in zip(h,'abcd',m)))
        code.append('P='+('+'.join(poly).replace('+-','-'))+';I=std(ideal(P)+jacob(P));print(I[1]);')
    task=subprocess.run([os.environ.get("SINGULAR","Singular"),'-q'],input='\n'.join(code+['quit;'])+'\n',text=True,capture_output=True,check=True)
    ans=[l for l in task.stdout.splitlines() if l and not l.startswith('//')]
    print('smoothness',p,ans,flush=True)
    assert ans==['1']*16
def generators():
    return [s.Matrix([[0,1],[0,0]]),s.Matrix([[0,0],[1,0]]),s.diag(1,-1)]
def orbit(M):
    # derivative of homogeneous coordinate substitution.
    def vec(N): return s.Matrix(81,1,list(N))
    col=[vec(M)]
    for i in range(4):
        for g in generators():
            C=s.zeros(9,9)
            for x in ijk:
                def inds(m):return m[2]*3+m[3],m[0]*3+m[1]
                for a,b in product(range(2),repeat=2):
                    exp=x[i] if a else 2-x[i]
                    if not exp or not g[a,b]:continue
                    y=list(x); y[i]+=b-a
                    C[inds(y)] += exp*g[a,b]*M[inds(x)]
            col.append(vec(C))
    return col
def cover():
 R=Random(160)
 M=s.Matrix(9,9,lambda i,j:0 if j//3==1 else R.randint(-20,20))
 print('P rows kl, columns ij, lexicographic 00,01,...,22')
 print(*M.tolist(),sep='\n')
 assert M.rank()==6 and all(M[:,i].is_zero_matrix for i in range(3,6))
 print('rank',M.rank(),'kernel basis columns 3 4 5')
 for p in (10009,10039):smooth(M,p)
 U=s.Matrix.hstack(*M.T.nullspace())
 e=s.eye(9)[:,3]
 print('coker dual basis by columns',U)
 print('selected minor',M[:6,[0,1,2,6,7,8]].det())
 print('extension vector',list(e))
 def psi(v):return U.T*s.Matrix(9,9,list(v))*e
 cols=orbit(M)
 assert all(psi(c).is_zero_matrix for c in cols)
 odd=[s.eye(81)[:,9*i+j] for i,j in product(range(9),range(3,6))]
 coords=s.Matrix.hstack(*cols)
 rank=coords.to_DM().rank(); od=s.Matrix.hstack(*odd)
 assert rank==13 and coords.row_join(od).to_DM().rank()==38
 print('coordinate orbit plus scale',rank,'odd shape dimension',38-rank,'even shape dimension',81-38)
 D=s.Matrix.hstack(*[psi(o) for o in odd])
 print('odd obstruction rank',D.rank())
 assert D.rank()==3
 T=D[:,[18,21,24]]
 assert T==s.eye(3)
 print('test normals delta P at rows (6,7,8), column 3',T)
 for r in (2,3):
    t=T[:r,:r]
    Hess=s.zeros(r).row_join(t.T).col_join(t.row_join(s.zeros(r)))
    print('block',2*r,'rank',Hess.rank(),'det',Hess.det())
    assert Hess.det()==(-1)**r
 def intersection(a,b,c):
    return sum(2*a[i]*b[j]*c[k] for i,j,k in product(range(4),repeat=3) if len({i,j,k})==3)
 L=(-1,-1,1,1);J=(10,10,11,11);H=(1,)*4
 print('slope L',intersection(L,J,J),'H2.Hi',intersection(H,H,(1,0,0,0)))
 assert intersection(L,J,J)==-168
 for i,j in combinations(range(4),2):
    print('pair',i,j,'ambient c2 gap coefficient',4+2*L[i]*L[j])
 print('H^3',intersection(H,H,H),'L^3',intersection(L,L,L))
if __name__=='__main__':cover()

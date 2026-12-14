"""Classical Fermat Jacobian-ring computation. Two independent basis conventions."""
from itertools import combinations,product
from collections import Counter
import sympy as s
import csv
w=[0,0,1,-1]
idx=range(4)
def basis(d):return list(combinations(idx,d))
def multiply(d,i):
    # Multiplication by x_i on the square-free ring.
    return s.Matrix(len(basis(d+1)),len(basis(d)),lambda a,b:
                    int(set(basis(d+1)[a])==set(basis(d)[b])|{i}))
def pair(d):
    return s.Matrix(len(basis(4-d)),len(basis(d)),lambda a,b:
                    int(not set(basis(4-d)[a]).intersection(basis(d)[b])))
def jac(F):
    def term(i,j):
        return F[i,j]*s.kronecker_product(multiply(1,i),multiply(2,j))
    U=sum((term(i,j) for i,j in product(idx,repeat=2)),s.zeros(24))
    # Dual map without Gorenstein identification.
    V=sum((F[i,j]*s.kronecker_product(multiply(2,i).T,multiply(2,j))
        for i,j in product(idx,repeat=2)),s.zeros(24))
    assert V*s.kronecker_product(pair(1),s.eye(6))==s.kronecker_product(pair(2),s.eye(4))*U
    return U
def chars(i,j):return [(sum(w[t] for t in a)-sum(w[t] for t in b))%3
                            for a,b in product(basis(i),basis(j))]
def blocks(U):
    rows,cols=chars(2,3),chars(1,2)
    assert all(rows[i]==cols[j] for i,j in sparse(U))
    return [U.extract([i for i in range(24) if rows[i]==k],
                      [i for i in range(24) if cols[i]==k]) for k in range(3)]
def sparse(U):
    return [(i,j) for i,j in product(range(U.rows),range(U.cols)) if U[i,j]!=0]
def diagonalProof():
    f=s.symbols('f0:4')
    U=jac(s.diag(*f))
    d=s.factor(U.det(method='domain-ge'))
    assert s.expand(d**2-256*s.prod(f)**12)==0
    print('diagonal determinant',d)
    print('character block determinants',[s.factor(t.det()) for t in blocks(U)])
    # weights 1,1,c,c in literature up to permutation
    c=s.Symbol('c')
    print('one-parameter det',d.subs(dict(zip(f,[c,c,1,1]))))
    for p in ([1,1,1,1],[2,2,1,1],[1,1,1,0],[1,1,0,0],[1,0,0,0],[0]*4):
        M=U.subs(dict(zip(f,p)))
        assert M.rank()==M.T.rank()
        if all(p):
            assert M.rank()==24
            # Necessary singularity condition: some nonempty sum of active cubes is zero.
            assert all(sum(p[i]**3 for i in J)!=0 for n in range(1,5) for J in basis(n))
            # Two fixed-point loci on Fermat surfaces: F=0 would require opposite cubes.
            assert p[0]**3+p[1]**3!=0
        print('diagonal',p,'rank',M.rank(),'block ranks',[t.rank() for t in blocks(M)])
    with open('primitive.csv','w') as out:
        wr=csv.writer(out,lineterminator='\n')
        wr.writerow(['target_index','source_index','entry'])
        for i,j in sparse(U):wr.writerow([i,j,U[i,j]])
if __name__=='__main__':
    diagonalProof()
    # Matrix controls, without claiming smoothness or freeness for the controls.
    for b in (1,2,-1):
        F=s.eye(4);F[0,1]=b;F[1,0]=2
        for M in (F,F.T):
            U=jac(M)
            print('off-diagonal',M[0,1],M[1,0],'det F',M.det(),'rank',U.rank(),'block ranks',[x.rank() for x in blocks(U)])
    # Euler quotients: R2 injection into R3^4, H1(Omega) has one extra zero column.
    P=s.Matrix.vstack(*[multiply(2,i) for i in idx])
    assert P.rank()==6
    print('Euler multiplication codomain',P.rows,'rank',P.rank(),'cokernel',P.rows-P.rank())
    # Cross term H^1(O(2,-1)) = wedge^2 via Koszul. d1 precomposes with y_i.
    K=[]
    for i,j in basis(2):
        e=s.eye(4)
        A=e[:,i]*e[:,j].T-e[:,j]*e[:,i].T
        K.append(A.reshape(16,1))
    D=s.Matrix.hstack(*K)
    assert D.rank()==6
    print('mixed normal wedge candidates',D.cols,'invariant',sum((w[i]+w[j])%3==0 for i,j in basis(2)),'d1 rank',D.rank())

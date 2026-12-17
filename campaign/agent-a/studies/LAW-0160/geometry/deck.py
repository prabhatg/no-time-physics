from tetra import *
def test(typ):
 swap=typ=='swap'
 R=Random(160)
 M=s.zeros(9)
 for i,j,k,l in ijk:
  if i==1:continue
  if swap and i==2:
   M[3*k+l,6+j]=(-1)**(j+k+l)*M[3*k+l,j]
  elif swap or (j+k+l)%2==0:
   M[3*k+l,3*i+j]=R.randint(-20,20)
 print('type',typ,'matrix')
 print(*M.tolist(),sep='\n')
 print('rank',M.rank())
 fixed=[(M[3*k+l,3*i+j] if not swap else 2*M[3*k+l,j]) for i,j,k,l in product([0,2],repeat=4)]
 print('P on fixed',fixed)
 for p in (10009,10039):smooth(M,p)
 assert all(fixed) and M.rank()==6
 A=s.zeros(9)
 for i,j in product(range(3),repeat=2):
  A[3*(2-i if swap else i)+j,3*i+j]=(-1)**((0 if swap else i)+j)
 B=s.diag(*[(-1)**(k+l) for k,l in product(range(3),repeat=2)])
 assert B*M==M*A and A**2==B**2==s.eye(9)
 for phase in ([1] if swap else [1,-1]):
  U=s.Matrix.hstack(*(M.T.col_join(B-phase*s.eye(9))).nullspace())
  E=s.Matrix.hstack(*(M.col_join(A-phase*s.eye(9))).nullspace())
  e=E[:,0]
  # delta P odd in first coordinate, invariant under deck
  vals=[];piv=[]
  for r in range(9):
   for j in range(3,6):
    C=s.zeros(9);C[r,j]=1
    if B*C==C*A:
     vals.append(U.T*C*e)
     piv.append((r,j))
  D=s.Matrix.hstack(*vals);selected=D.rref()[1]
  T=D[:,list(selected)]
  print('phase',phase,'kernel',E.cols,'coker',U.cols,'e',list(e),'odd rank',D.rank())
  print('dual basis',U.T,'normals',[piv[k] for k in selected],'block',T,'det',T.det())
  assert D.rank()==E.cols==U.cols==(1 if phase==1 and not swap else 2)
  assert all((U.T*s.Matrix(9,9,list(c))*e).is_zero_matrix for c in orbit(M))
for t in ('sign','swap'):test(t)

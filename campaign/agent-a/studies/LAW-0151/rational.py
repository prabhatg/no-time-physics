"""Second audit. Compute the two F45 nullspaces over Q. Check the dual multiplications."""
from koszul import *
import sympy as s
for seed in [1,2]:
 b,A=page(plus(L[3],L[4]),0,seed)
 for parity in [0,1]:
  cols=[k for k in b if b[k]==(1,parity)]
  rows=[k for k in b if b[k]==(2,parity)]
  M=s.Matrix([[A[k].get(i,0) for k in cols] for i in rows])
  N=M.to_DM().nullspace().to_Matrix().T
  assert N.shape==(len(cols),2) and not any(M*N) and N.rank()==2
  d=[(-3,-1),(-1,-3)] if parity==0 else [(-2,-2)]
  R=N.extract([next(i for i,(J,m) in enumerate(cols) if J==(4,5) and m[6:8]==w) for w in d],[0,1])
  assert R.rank()==2-parity
  print('seed',seed,'parity',parity,'kernel',N.cols,'projected image',R.T.rref()[0].tolist())

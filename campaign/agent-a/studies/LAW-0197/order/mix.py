from dual import *
from itertools import combinations
from scipy import sparse
cols=[]; matrices=[]
for args,idx in list(zip(cases(),open('columns'),strict=True))[-3:]:
    d,n,name,row=args
    P,Y=setup(d,n,row,list(map(int,idx.split())))
    cols.append(form(P).sum(0))
    matrices.append(form(Y))
for k in [2,3]:
    for pair in combinations(range(3),k):
        M=np.column_stack([matrices[i] for i in pair])
        A=np.hstack([cols[i] for i in pair])
        h=np.array([np.eye(20)[np.triu_indices(20)]]*k).flatten()
        s=linprog(A,A_ub=-(M.T/(M@h)).T,b_ub=np.zeros(len(M)),bounds=(-1,1))
        print(pair,s.success,s.fun,flush=True)
        if s.fun<-0.001:
            Q=np.rint((s.x+1e-4*h)*10**7).astype(int)
            print(A@Q,min(M@Q),flush=True)
            np.savetxt('mix'+''.join(map(str,pair)),Q,fmt='%i')

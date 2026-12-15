from seek import *
def pair(X,a): return [np.rint(Y*a).astype('int64').tolist() for Y in [X.real,X.imag]]
for spec in sys.argv[2:]:
    n,k,t=map(int,spec.split(','))
    X,h,rows,L,b=solve(n,k,t)
    U,s,V=np.linalg.svd(L,full_matrices=False)
    v=s>.98
    a=np.sqrt(s[v]-.98)
    B=U[:,v]*a
    D=a[:,None]*V[v]
    Y=B@D
    S=10**9
    coeff=[]
    for i,(_,idx,M,T,_) in enumerate(rows):
        R=Y[2*i:2*i+2,(idx[:,None]*2+np.arange(2)).ravel()].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
        coeff.append(pair(R@np.linalg.pinv(M.T),S*S))
    with open(sys.argv[1]+'/dual%d_%d.json'%(n,k),'w') as f:dump([n,k,[pair(B,S),pair(D,S),coeff]],f)

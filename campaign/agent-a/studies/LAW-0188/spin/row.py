from weyl import *
def test(X,R):
    n,d=X.shape
    h=(shared.volume(d)/n)**(1/d)
    S=sigma(d)
    values=[]
    for j in range(n):
        ids=np.flatnonzero(R[:,j])
        if len(ids)<2*d+2:continue
        A=np.column_stack([np.ones(len(ids)),X[ids]-X[j]])
        U,e,V=np.linalg.svd(A,full_matrices=False)
        if e[-1]<1e-9*e[0]:continue
        B=V.T@(U.T/e[:,None])
        assert abs(B@A-np.eye(d+1)).max()<1e-7
        C=-B[0,:,None,None]*S[0]
        F=np.einsum('ai,abc->ibc',B[1:],S)
        norm=lambda x:np.sum(abs(x)**2,axis=(0,2))
        a,b,c=norm(F),np.sum((F.conj()*C).real,axis=(0,2)),norm(C)
        assert np.max(abs(norm(C+h*F)-(c+2*h*b+h*h*a)))<1e-6
        values.append([np.max(norm(C+h*F)),np.max(c-np.minimum(b,0)**2/a)])
    return np.array(values)
for d in shared.D:
    for n in shared.Ns:
        rows=[[],[]]
        for r in shared.reps:
            P,R=shared.get(d,n,r)
            for f,X in enumerate([countframe(R,d),P]):
                scores=test(X,R)
                rows[f].append([len(scores),*(scores>1.0001).sum(axis=0),*scores.max(axis=0)])
        for name,table in zip(['counts','given'],rows):
            A=np.array(table)
            print(d,n,name,'tested',int(A[:,0].sum()),'fixed/free rows',*A[:,1:3].sum(0).astype(int),
                  'histories',*(A[:,1:3]>0).sum(0),'worst bounds',*[f'{u:.6g}' for u in A[:,3:].max(0)])

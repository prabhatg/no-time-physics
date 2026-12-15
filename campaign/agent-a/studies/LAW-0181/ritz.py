from square import *
for extra,M,k in [(1,6,10),(0,8,4)]:
    root,q,apply=physical(M,extra)
    H=LinearOperator((root.size,)*2,matvec=apply,dtype=complex)
    z=np.random.default_rng(181).standard_normal(root.size)
    lam,U=eigsh(H,k=k,which='LA',v0=z,tol=1.e-9,ncv=22)
    U=np.linalg.qr(U)[0]
    R=U.conj().T@np.stack([apply(v) for v in U.T],axis=1)
    w=np.linalg.eigvalsh(R)[::-1]
    print('sector',extra,'Ritz',*('%.9g'%x for x in w))
    assert np.max(abs(U.conj().T@U-np.eye(k)))<1.e-9
    # orthogonal complement of a leading eigenvector in this trial span
    h=[.044142,.012128][extra]
    print('remainder bound (lambda_2)^2 %.8g vs lambda_1^2 %.8g'%(h-w[0]**2-(w[2:]**2).sum(),w[0]**2))

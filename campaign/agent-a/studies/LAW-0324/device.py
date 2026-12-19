from order import *
for layers in ([3,18,3],[4,18,18,4],[2,6],[5,9]):
    x=np.repeat(np.arange(len(layers)),layers)
    C=(x[:,None]<x).astype(float)
    K=solve_triangular(np.eye(len(C))+C/12,C*.5)
    A=abs(K)
    B=np.linalg.norm(K,2)**2
    u,s,v=np.linalg.svd(A,full_matrices=False)
    # square root splitting and recombining amplitudes
    row=abs(u[:,0]);col=abs(v[0])
    a=np.sqrt(A*col[None,:]/s[0]/row.clip(1e-15)[:,None])
    b=np.sign(K)*np.sqrt(A*row[:,None]/s[0]/col.clip(1e-15)[None,:])
    assert max((a*a).sum(1))<1+1e-10 and max((b*b).sum(0))<1+1e-10
    assert np.allclose(a*b*s[0],K)
    print(layers,'global direct ratio',fmt(B,s[0]**2,s[0]**2/B))
for p in [0,.25,.5]:
    k=np.arange(1,150)
    r=.5+np.where(k==3,.5,np.where(k==2,-.125,0))
    z=(1-p)*p**k
    print('calibration prob blind rival',fmt(p,.5*p,z@r))
# A passive metric dilation x2 with the same rank labels and spectral phase
for N,L,m,T in [(2,3,1,1),(4,6,.5,1),(4,6,1,.5)]:
    E=np.hypot(m*N,np.arange(3)*N/L)
    print('N a m duration phases',fmt(N,L,m,T,*(E*T)))

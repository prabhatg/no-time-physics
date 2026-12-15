import numpy as np
M=np.loadtxt('late.dat')
A=np.loadtxt('mc.dat')
def fmt(v):return ' '.join('%.8g'%x for x in np.atleast_1d(v))
def score(K):
    i=10+2*K
    for h in [0,1]:
        B=Y[Y[:,4]==h]
        print('identity' if h==0 else 'Haar',len(B),int(B[0,5+K]),'accept',fmt(B[:,9].mean()),
            'f a SE(64)',fmt(np.r_[B[:,i:i+2].mean(0),B[:,i:i+2].reshape(-1,4,2).mean(1).std(0,ddof=1)/np.sqrt(len(B)/4)]))
for d in [2,4]:
    Y=M[(M[:,0]==d)&(M[:,1]==-256)]
    print('grid',d)
    score(int(d==2))
X=M[M[:,1]==512]
assert np.array_equal(X[X[:,8]<16],A[(A[:,1]==512)&(A[:,3]==1)])
for early in [True,False]:
    Y=X[(X[:,8]<16)==early]
    print('sprinkle early',early)
    for k in range(3):score(k)

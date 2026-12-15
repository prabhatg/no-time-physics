import numpy as np
P=2000003
def proposal(H,v):
    # Separate path recursion for the odd moments. Untrusted generator.
    n=len(H)
    A=H.astype(float)
    U=-np.eye(n)
    for i in range(n-2,-1,-1):
        J=np.flatnonzero(H[i])
        U[i]=(U[i]+A[i,J]@U[J])%P
    W=U-U.T
    W2=(W@W)%P
    y=W[:,v]
    x=A[:,v]+A[v]
    m=[]
    for j in range(n):
        m.append(int(x@y)%P)
        y=(W2@y)%P
    from hashlib import sha256
    return sha256(str(m).encode()).hexdigest()

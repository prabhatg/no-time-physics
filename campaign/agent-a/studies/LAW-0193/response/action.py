import numpy as np
from base import geometry,transport,inverse,sorkin
from scipy.linalg import eigh
def compute(n,e,r,c,fields):
    b=sorkin(r,c,e)
    I=np.eye(n)
    G=inverse(b-I)
    A=G-G.T
    H=G+G.T
    q,U=eigh(-A@A,driver='evd')
    jets=[]
    for M,V in fields:
        g=-G@(b*M)@G
        d=G@(b*V)@G+2*g@(b*M)@G
        C=g+g.T
        D=d-d.T
        jets.append((U.T@(-A@C-C@A)@U,U.T@(-A@D-D@A+2*C@C)@U,U.T@(g-g.T)@U,U.T@(d+d.T)@U))
    T=U.T@H@U
    for reg in (.1,.03,.01):
        unreliable=max(abs(min(q[0],0)),np.finfo(float).eps*n*abs(q[-1]))/reg**2
        y=np.sqrt(np.maximum(q,0)+reg**2)
        Y=y[:,None]+y[None,:]
        J=[]
        for a,b,g,d in jets:
            Z=a/Y
            J.append((g+1j*Z,(b+2*Z@Z)/Y-1j*d))
        for shift in (0,1):
            F=np.diag(y)-1j*(T+2*shift*I)
            L=np.linalg.inv(F)
            phase=[]
            for m,t in J:
                X=L@m
                phase.append((np.sum(L*t.T)-np.sum(X*X.T)).imag)
            print(n,e,reg,shift,'%.3g'%unreliable,*['%.10g'%x for x in phase],flush=True)
if __name__=='__main__':
    print('N eps delta shift roundscale E B')
    for n in (128,256,512,1024):
        x,r,c=geometry(n)
        v=list(transport(x,r,c))
        for e in (1,.3,.1,.03): compute(n,e,r,c,v)

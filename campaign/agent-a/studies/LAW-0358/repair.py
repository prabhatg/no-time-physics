"""Exploratory. Subtraction-invariant bands and their precision cost."""
from predict import calibration,odds,I,fmt
from math import sqrt
import numpy as np
def inter(d,B,F,G,delta):
    if d==0:
        P,D,c,err,esc=B,(B-F)/4,4,1,.5
        lower,upper=68/60,20/12
    if d==1:
        P,D,c,err,esc=2*B-F,(B-2*G+F)/8,32,3,.5
        lower,upper=66/60,18/12
    return P+c*lower*D-(err+c*lower*esc)*delta*I,P+c*upper*D+(err+c*upper*esc)*delta*I
def score(n,B,F,G,t):
    for d in [0,1]:
        L,U=inter(d,B,F,G,0)
        for delta in [0,.0001,.001,.01]:
            J,K=inter(d,B,F,G,delta)
            print(n,d,delta,fmt(*odds(J,K,t)[0]))
        s=odds(L,U,t)[1]
        # Construct sharp endpoints with masses only 4 and 8 plus polynomial
        for sig,r in zip([-1,1],s):
            q=I[2]-r*I[1]; W=U-L
            f=I[0]/sqrt(W[0,0])+sig*q/sqrt(q@W@q)
            H=np.outer(W@f,W@f)/(f@W@f)
            R=(B-F)/4 if d==0 else (B-2*G+F)/8
            # decompose the measured divided difference into endpoint contributions
            R16=H/((4*(20/12-68/60)) if d==0 else 32*(18/12-66/60))
            R64=R-R16
            assert min(np.linalg.eigvalsh(R16)[0],np.linalg.eigvalsh(R64)[0])>-1e-9
            def raw(x):
                return sum(Rm*(m+4)*((m+2) if d==1 else 1)*m/(m-x)
                           for m,Rm in [(16,R16),(64,R64)])
            c0=B-raw(0)
            c1=(raw(-4)+c0-F)/4 if d==1 else 0
            def T(x):return raw(x)+c0+x*c1
            for x,X in [(0,B),(-4,F),(4,L+H)]+([(-2,G)] if d==1 else []):
                assert np.max(abs(T(x)-X))<1e-8
            assert abs(T(4)[0,2]/T(4)[0,1]-r)<1e-8
    print(n,'endpoint completions verified both degrees')
h=np.arange(1,7)*(-1.)**np.arange(6)
O=I-2*np.outer(h,h)/(h@h)
for name,B,F,t in calibration():
    V=np.linalg.cholesky(B)@np.hstack([I,O])/sqrt(2)
    m=np.array([4,5,6,7,8,5,8,7,6,5,4,7]) if name!='single' else np.full(12,6.)
    def C(s):return (V/(1-s/m**2))@V.T
    assert np.max(abs(F-C(-4)))<1e-8
    score(name,B,F,C(-2),t)
    # same B,F with a linear contact and different mass support
    for scale in [0.,1.,2.]:
        def fake(x): return C(x)+scale*x*(I[:,0,None]@I[None,2]+I[:,2,None]@I[None,0])
        J,K=inter(1,fake(0),fake(-4),fake(-2),0)
        assert min(np.linalg.eigvalsh(v)[0] for v in (fake(4)-J,K-fake(4)))>-1e-8

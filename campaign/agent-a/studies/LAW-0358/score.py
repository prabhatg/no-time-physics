"""Held-out checker. Extreme spectra constructed by independent comp.py."""
from pathlib import Path
import contextlib,io
import numpy as np
from predict import bounds,calibration,odds,project,fmt,I
with contextlib.redirect_stdout(io.StringIO()):
    from comp import completion,response
from math import sqrt,log
from scipy.stats import binom
def witness(B,F,L,U,u,d):
    # extremize q=e0^t C u. d is the desired polarity
    W=U-L
    e=I[:,0]
    f=e/sqrt(W[0,0])+d*u/sqrt(u@W@u)
    if f@W@f<1e-14: Y=L
    else:Y=L+np.outer(W@f,W@f)/(f@W@f)
    m,V=completion(B,2*F-B,2*Y-B)
    assert len(m)<=7
    assert max(np.max(abs(response(t,m,V)-A)) for t,A in [(0,B),(-4,F),(4,Y)])<1e-8
    return Y,m,V
def trial(p,q,n):
    if q<p:return trial(1-p,1-q,n)
    j=int(binom.ppf(.95,n,p)+1)
    size,power=binom.sf(j-1,n,p),binom.sf(j-1,n,q)
    return j,size,power
def power(p,q,N):
    for n in N:
        j,r,s=trial(p,q,n)
        if n==100 or (s>=.8 and ok[0]==0):
            print('n critical size power',n,j,fmt(r,s))
            if s>=.8:ok[0]=1
    if ok[0]==0:print('no pass')
held=iter(Path('held.dat').read_text().splitlines())
out=[];records=[]
for name,B,F,t in calibration():
    lab,r=next(held).split();assert name==lab
    Y=np.array([list(map(float,next(held).split())) for i in range(6)])
    L,U=bounds(B,F,0)
    lo,hi=project(L,U)
    assert all(np.linalg.eigvalsh(X)[0]>-1e-8 for X in [Y-L,U-Y])
    assert all(lo-1e-8<Y[0]) and all(Y[0]<hi+1e-8)
    br,s=odds(L,U,t);actual=t*Y[0,2]**2/(Y[0,1]**2+t*Y[0,2]**2)
    assert abs(actual-float(r))<1e-8 and br[0]<=actual<=br[1]
    print(name,'actual row and fraction',fmt(*Y[0],actual))
    print('commutator norm, matrix rank over 1e-8',fmt(np.linalg.norm(B@F-F@B)),np.linalg.matrix_rank(np.block([[2*Y-B,B],[B,2*F-B]]),tol=1e-8))
    for i,d in enumerate([-1,1]):
        el=[]
        for j in range(6):
            A,m,V=witness(B,F,L,U,I[:,j],d)
            el.append(len(m))
            assert abs(A[0,j]-[lo,hi][i][j])<1e-8
        A,m,V=witness(B,F,L,U,I[:,2]-s[i]*I[:,1],d)
        assert abs(A[0,2]/A[0,1]-s[i])<1e-8
        print('extreme',d,'channel counts',*el,'slope',fmt(s[i]),'slope channels',len(m))
        for j,p in enumerate(m):
            V[:,j]*=np.sign(V[np.argmax(abs(V[:,j])),j])
            out.append(name+' '+str(d)+' '+fmt(p,*V[:,j]))
    records.append(odds(*bounds(B,F,1e-4),t)[0])
Path('extreme.dat').write_text('\n'.join(out)+'\n')
# Separate equal-efficiency primary comparisons. Critical count of mixed
# events if alternative is larger, otherwise count of unmixed events.
for q in [records[1][0],.76404]:
    p=records[0][1];ok=[0];print('exchange null vs rival',fmt(p,q))
    power(p,q,[10,20,50,100,200,500,1000,2000,5000])
    print('relative gain matching',fmt(q*(1-p)/(p*(1-q))))
loop=[float(s.split()[2]) for s in Path('loop.log').read_text().splitlines() if s.startswith('tree,strict')]
for l in [0,3]:
    p=loop[l]
    for q in [loop[l+1],loop[l+2],.764038]:
        ok=[0];print('one loop null vs rival',fmt(p,q),'2n KL at n=100',fmt(200*(q*log(q/p)+(1-q)*log((1-q)/(1-p)))))
        power(p,q,[10,20,50,100,200,500,1000,2000,5000])

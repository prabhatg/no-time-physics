"""Exploratory comparison using Chebyshev interpolation, with no required phase slope."""
from fringes import *
from math import factorial
from itertools import chain
B=2.589e9 # conservative outward rounding
def sub(u,q):
    a=dot(u,q)
    return [x-a*y for x,y in zip(u,q)]
def test(data,freq,m,weighted=False,J=B):
    n=len(data)
    ts,ys,es=zip(*data)
    mid=(max(ts)+min(ts))/2; h=(max(ts)-min(ts))/2
    u=[(t-mid)/h for t in ts]
    w=[1/e if weighted else 1. for e in es]
    rows=[[x**i for x in u] for i in range(m)]
    for trig in cos,sin: rows.append([trig(2*pi*freq*h*x) for x in u])
    rows.append(ys)
    Q=[]; proj=[]
    for row in rows:
        v=[x*y for x,y in zip(row,w)]
        for _ in range(2):
            for q in Q: v=sub(v,q)
        norm=sqrt(dot(v,v))
        Q.append([x/norm for x in v])
    assert max(abs(dot(q,j)) for i,q in enumerate(Q) for j in Q[:i])<1e-10
    y=[x*v for x,v in zip(ys,w)]
    numer=hypot(dot(y,Q[-3]),dot(y,Q[-2]))
    # amplitude bounded by 1; exact worst case over disk |g|² <= 2 J Gamma.
    delta=2*(h*sqrt(m*J/(exp(1)*min(ts)))/2)**m/factorial(m)
    eps=delta*sqrt(dot(w,w))
    df=n-m-2
    p=(1+(max(numer-eps,0)/(norm+eps))**2)**(-df/2)
    return p,delta,numer,norm
if __name__=='__main__':
    # Number of scans, degrees and weightings, including weak/negative controls
    trials=14*9*2
    for name,series in scans().items():
        freq=12700 if name=='Xu' else 38700/(2*pi)
        for data in series:
            for weighted in (False,True):
                results=[test(data,freq,m,weighted) for m in range(2,11)]
                p,m=min((r[0],m) for m,r in enumerate(results,2))
                x=results[m-2]
                print('%s %.3fs %s m %2d residual cap %.6g projection %.7g residual %.7g p %.6g corrected %.6g'%(name,data[0][0],'W' if weighted else 'U',m,*x[1:],p,min(1,trials*p)))
    # At test level .025, an upper bound on p below .025 rejects. Invert using same search family.
    data=scans()['Xu'][3]
    for w in [False,True]:
        for m in (5,6,7,8):
            lo,hi=1,1e12
            for _ in range(60):
                a=(lo+hi)/2
                if test(data,12700,m,w,a)[0]*trials<.025: lo=a
                else: hi=a
            print('Xu 10 s weight=%d m=%d Jlower %.6g'%(w,m,lo))
    # Second fixed template derived from nominal SI inputs. Count both in this sensitivity analysis.
    for name,series in scans().items():
        nominal=2.207e-25*9.8*(3.9e-6 if name=='Xu' else 1.9e-6)/6.62607015e-34
        for data in series:
            for w in (False,True):
                p,m=min((test(data,nominal,m,w)[0],m) for m in range(2,11))
                if 2*trials*p<.025:
                    lo,hi=1,1e12
                    for _ in range(60):
                        j=(lo+hi)/2
                        if test(data,nominal,m,w,j)[0]*2*trials<.025: lo=j
                        else: hi=j
                    print('Nominal %s %.4fs w=%d m=%d corrected504 %.7g Jlower %.7g'%(name,data[0][0],w,m,p*2*trials,lo))

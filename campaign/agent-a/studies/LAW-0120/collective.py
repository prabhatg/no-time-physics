"""Exact combinatorics plus 55-digit square roots for the simultaneous sign problem."""
from decimal import Decimal as N, getcontext
from fractions import Fraction as F
from math import factorial
from stations import *
getcontext().prec=55

def decimal(q):return N(q.numerator)/N(q.denominator)
def score(d,m,kind):
    if kind=='sine':
        p=[F(float(x*x)) for x in state(d+1)]
        p=[q/sum(p) for q in p]
    elif kind=='flat':p=[F(1,d+1)]*(d+1)
    else:p=[F(comb(d,n),2**d) for n in range(d+1)]
    even=sum(p[::2]);ceiling=2*decimal(even*(1-even)).sqrt()
    cells=[[F(),F()] for k in range(d+m+1)]
    for n,value in enumerate(p):
        for j in range(m+1):cells[n+j][n%2]+=value*F(comb(m,j),2**m)
    assert sum(sum(t) for t in cells)==1
    B=sum(2*decimal(x*y).sqrt() for x,y in cells)
    z2=sum((x-y)**2/(x+y) for x,y in cells)
    L=sum(comb(m,d-i)*comb(d,i)**2 for i in range(d+1))
    assert z2>=F(1,L)
    if kind=='binomial':assert z2==F(1,comb(m+d,d))
    err=N('1e-48')
    assert decimal(z2)/2-err<=1-B<=decimal(z2)+err and B<=ceiling+err
    if m==1:check(float(B),sum(sqrt(p[n]*p[n+1]) for n in range(d)))
    # For small m verify trace distance by diagonalizing each local total sector.
    if m<=8:
        trace=0.
        for pairs in cells:
            u=np.sqrt(np.array(pairs,float))
            v=u*np.array([1,-1])
            trace+=sum(abs(np.linalg.eigvalsh(np.outer(u,u)-np.outer(v,v))))/2
        check(trace,float(B))
    return dict(D=d+1,m=m,kind=kind,bias=B,parityCap=ceiling,error=(1-B)/2,
        universalFloor=N(1)/(4*L),secondMoment=str(z2) if kind=='binomial' else decimal(z2),
        scaled=(1-B)*2*m**d/factorial(d))
def lifetime():
    # Exploratory design for total integrated correlation instead of first-pair performance.
    rows=[]
    for D in [2,3,4,6,8,16,32]:
        d=D-1
        a=state(D)
        weights=[sum(comb(m,k)*2.**(-m) for m in range(d) for k in range(m+1)
                     if m-k<=n<=d-1-k) for n in range(d)]
        M=np.diag(weights,1)/2+np.diag(weights,-1)/2
        lam,e=np.linalg.eigh(M);c=abs(e[:,-1])
        check(c@M@c,lam[-1]);check(sum(closed(c,m)[0] for m in range(d)),lam[-1])
        assert lam[-1]<=d+1e-10
        rows.append(dict(D=D,firstSine=closed(a,0)[0],firstLong=closed(c,0)[0],
            sumSine=a@M@a,sumLong=lam[-1],amplitudes=' '.join(map(str,c))))
    write('lifetime',rows)
if __name__=='__main__':
    rows=[]
    for d in range(7):
        for name in ['binomial','flat','sine']:
            v=N(-1)
            for m in [1,2,4,8,16,64,256]:
                r=score(d,m,name);rows.append(r)
                assert r['bias']+N('1e-48')>=v
                v=r['bias']
            if name=='binomial':print(d+1,'levels at 256, error',r['error'],'asymptotic ratio',r['scaled'])
    print(len(rows),'cases')
    write('collective',rows);lifetime()

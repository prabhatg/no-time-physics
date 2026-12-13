"""Exact finite majority bounds and a family of parameter-free conditional forecasts."""
import csv
from fractions import Fraction as F
from math import comb
from itertools import product
import sympy as sp
import mpmath as mp
mp.mp.dps=80
V=(1+mp.sqrt(5))/4
P=(1+V*mp.mpf(9)/25)/2
def table(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def check(x,y=0,tol=1e-9):
    err=abs(x-y)
    assert err<tol,(x,y,err)
    return float(err)
def binom(n,k,p):return comb(n,k)*p**k*(1-p)**(n-k)
def tail(n,p):
    h=n//2
    return sum(binom(n,k,p) for k in range(h+1,n+1))
def sharp(n,p):
    h=n//2;M=n*p;W=n*p*(1-p);Z=M+W/(M-h)
    a=int(Z)
    if a>=n:
        S=[0,h,n]
        def minor(k):return F(k*(k-h),n*(n-h))
    else:
        S=[h,a,a+1]
        def minor(k):return 1-F((k-a)*(k-a-1),(h-a)*(h-a-1))
    assert all(minor(i)<=int(i>h) for i in range(n+1))
    assert all(minor(i)==int(i>h) for i in S)
    weights=[]
    for i in S:
        j,k=[t for t in S if i!=t]
        weights.append(((M-j)*(M-k)+W)/((i-j)*(i-k)))
    assert min(weights)>=0
    for r,e in enumerate((1,M,W+M*M)):check(sum(t**r*q for t,q in zip(S,weights)),e,1e-60)
    return S,weights,sum(q for i,q in zip(S,weights) if i>h)
def exact_small():
    v=(1+sp.sqrt(5))/4;p=(1+v*sp.Rational(9,25))/2
    for n in (2,4,6,8,10,12):
        M=n*p;W=n*p*(1-p);h=n//2
        blind=(1-sp.Rational(comb(n,h),2**n))/2
        gap=sp.simplify((M-h)**2/((M-h)**2+W)-(blind if n<12 else sp.Rational(1,2)))
        if n>=6:assert gap.is_positive
        S,_,_=sharp(n,P)
        ws=[]
        for i in S:
            j,k=[t for t in S if i!=t]
            y=sp.simplify(((M-j)*(M-k)+W)/((i-j)*(i-k)))
            assert y.is_nonnegative
            ws.append(y)
        diff=sp.simplify(sum(y for i,y in zip(S,ws) if i>h)-blind)
        assert diff.is_negative==(n==4)
        print('r, support, sharp excess over blind',n,S,diff)
    # Conditional independent comparator errors, arbitrary correlated parities.
    u=(1+v)/2;x=sp.Symbol('x')
    t=[]
    for j in range(5):
        f=sp.expand((1-u+u*x)**j*(u+(1-u)*x)**(4-j))
        t.append(sp.simplify(f.coeff(x,3)+f.coeff(x,4)))
    slack=[sp.simplify(t[j]-t[2]-(j-2)*(t[4]-t[2])/2) for j in range(5)]
    assert all(a.is_nonnegative for a in slack) and slack[2]==slack[4]==0
    print('support line slack',slack)
    E=sp.simplify((16*t[2]+9*t[4])/25)
    print('sharp conditional-noise guarantee',E,float(E))
    assert E>sp.Rational(5,16)

def run():
    exact_small()
    rows=[]
    fmt=lambda a:mp.nstr(a,24)
    for n in [*range(2,65,2),128,512,1024]:
        S,w,low=sharp(n,P)
        h=n//2;fixed=(1-mp.mpf(comb(n,h))/2**n)/2
        q=tail(n,P);failure=tail(n,1-P)+binom(n,h,1-P)
        check(q+failure,1,1e-60)
        cant=n*(P-.5)**2/(n*(P-.5)**2+P*(1-P))
        assert low>=cant-mp.mpf('1e-60') and (low<fixed)==(n==4)
        rows.append(dict(r=n,copy=fmt(q),nonqualifying=fmt(failure),blind=fmt(fixed),
            reverse=fmt(tail(n,1-P)),sharpPair=fmt(low),cantelli=fmt(cant),
            support=' '.join(map(str,S)),weights=' '.join(map(fmt,w)),
            motorCopy=fmt(q/2),motorBlind=fmt(fixed/2),motorPairMin=fmt(low/2),
            tagWordsLog2=4*n))
    table('counts',rows)
    print('all counts',len(rows),'r=4',rows[1],'largest',rows[-1])
if __name__=='__main__':run()

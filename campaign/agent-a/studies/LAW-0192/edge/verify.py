"""Read proposed lags, verify every comparison with rationals, no search import."""
from fractions import Fraction as Q
from itertools import product
import csv
def recheck(d):
    # Direct central return ratios with lower and upper roundings.
    J=100000
    S=10**40
    p=r=w=P=R=S
    z=b=f=0
    A=3*d*d
    for j in range(J+1):
        w=w*A//(A+2)
        z+=P**4
        f+=P**4*(S-w)
        b+=p**4*w*(j+1)
        r=((4*j+2)*r-j*S)*S//((3*j+3)*r)
        R=-(-((4*j+2)*R-j*S)*S//((3*j+3)*R))
        p=p*r//S
        P=-(-P*R//S)
        assert 0<p<=P and 0<r<=R
    D=Q(2*z,3*S**4)+Q(1,6*J)
    F=Q(2*f*d*d,3*S**5)+Q(d*d,6*J)
    B=Q(4*d*d*b,3*(A+2)*S**5)
    return D,F,B
from functools import lru_cache
@lru_cache(None)
def expUp(x):
    assert 0<x<8
    # On x<8, geometric domination of the omitted tail starting at degree 30.
    y=Q(1);z=1
    for j in range(1,30):
        y=y*x/j
        z+=y
    return z+y*x/30*Q(31,23)
def up(x):return -(-x.numerator//x.denominator)
from fine import radial,lags
from math import isqrt
Z={d:lags(d) for d in [10,20]}
constants={d:recheck(d) for d in (10,20,40,80)}
def test(tight):
    print(["Primary","Tightened","Variance"][tight])
    print('d N cut20 | cap permille [.5,2], [1,2] | first covered hundredth through 2')
    with open('data.csv') as fh:
        src=csv.reader(fh)
        next(src)

        for d,n,c in product(constants,(1,2,4,8),(38,40,45)):
            k=Q(c,20)
            rows=[]
            for j in range(50,200):
                a,u,v,w,b,r,l,h,t=map(int,next(src))
                assert (a,b,r,l,h)==(d,n,c,j,j+1) and t>0
                D,F,B=[Q(e,1000) for e in (u,v,w)]
                C,I,J=constants[d]
                assert D>=C and F>=I>=J>=B>0
                m=Q(1,d)
                A=2*m-m**3/3
                U=2*m
                # Verify endpoints over an enlarged interval using log-convexity.
                lower=Q(l,100)*A
                upper=Q(h,100)*U
                def tail(t):return Q(100,27*314*t**4)
                rho=m*m*F
                mass=tail(t)+n*m**4*((D*(F-B)+n*rho*F)*rho+4*F*tail((t+1)//2)+rho*rho*F)
                if tight:
                    tau=radial(n)
                    line=tail(t)
                    day=tail((t+1)//2)
                    if d==10 or (d==20 and tight==2):
                        K=Z[d]
                        D1,A1=K[t]
                        line=min(line,D1**2,A1**2+tau*m*m*(3*D+2*n*rho)*D1**2)
                        day=min(day,K[(t+1)//2][0]**2)
                    q=rho
                    if tight==2:
                        h2=tau*m**4*((D*(F-B)+n*rho*F)*rho+F*D**2)
                        q=min(rho,Q(isqrt(int(h2*10**24))+1,10**12))
                        assert q==rho or q**2>=h2
                    mass=line+tau*n*m**4*((D*(F-B)+n*q*F)*q+4*F*day+rho*rho*F)
                C0=mass*(12*k*Q(22,7)**2)/(15*B*B*Q(7,8))
                ratio=max(C0*expUp(k*x*t)/x**4 for x in (lower,upper))
                rows.append((j,ratio))
            print(d,n,c,'|',up(1000*max(r for j,r in rows)),up(1000*max(r for j,r in rows if j>=100)),'|',max([50]+[j+1 for j,r in rows if r>=1]))
        assert next(src,None) is None
test(0)
test(1)
test(2)

from fractions import Fraction as Q
from math import factorial
def radial(n):
    # integral of (1-s)^n exp(ns), each term a beta integral.
    t=Q(1,n+1)
    s=t
    for j in range(1,49):
        t*=Q(n,j+n+1)
        s+=t
    u=s+t*Q(n,50+n)/(1-Q(n,51+n))
    b=Q({1:719,2:598,4:475,8:365}[n],1000)
    assert u<b
    return b
def lags(d0):
    # direct return-ratio and positive kernel estimate by (D-A) switches
    S=10**36
    J=60000
    D=[];A=[]
    G=3*d0*d0
    w=-(-2*d0*d0*S//(G+2))
    u=v=S
    for j in range(J+1):
        D.append(v**3)
        A.append(v**3*w)
        u=-(-((4*j+2)*u-j*S)*S//((3*j+3)*u))
        v=-(-u*v//S)
        w=-(-w*G//(G+2))
    assert G**8000*100000 < (G+2)**8000 and J>8000
    result={}
    for t in range(1,15 if d0==10 else 35):
        u=0;v=-(-S//6**t)
        d=a=0
        for j in range(t,J+1):
            d+=D[j]*v
            a+=A[j]*v
            i=j+1
            q=3*(i*i-t*t)
            z=2*i*(2*j+1)
            # ratio recurrence uses the previous upper ratio
            u=-(-z*S//q) if j==t else -(-(z*u-j*i*S)*S//(q*u))
            v=-(-u*v//S)
        tail=Q(1,6*J)
        d=Q(2*d,3*S**4)+tail
        # q_j <= 2/3 q^j
        a=Q(a,S**5)+tail*Q(1,100000)
        result[t]=d,a
    return result

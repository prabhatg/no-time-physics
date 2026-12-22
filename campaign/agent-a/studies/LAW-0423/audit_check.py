"""Exact integer certification of fresh independent challenges, finite and infinite caps."""
from math import isqrt,comb
from fractions import Fraction as F
S=10**25
def up(a,b):return (a+b-1)//b
def root(x,h):
    r=isqrt(x)
    return r+int(h and r*r<x)
def rnd(a,b,h):return up(a,b) if h else a//b
def display(a,b):
    assert a<=b
    u=10**13
    def fmt(n):return '%d.%013d'%divmod(n,u)
    return '[%s,%s]'%(fmt(a*u//S),fmt(up(b*u,S)))
def infinite(p,h,k=17):
    # p=P/Q, h=True for upper bound. a,b are integer-scaled failure and success values.
    P,Q=p.numerator,p.denominator
    V=[S*int(j>=k) for j in range(25)]
    for _ in range(24):
        V=[rnd((a+b)*(Q+P)+root(((a+b)*(Q-P))**2+4*P*Q*(b-a)**2,h),4*Q,h)
           for a,b in zip(V,V[1:])]
    return V[0]
def finite(p,h,caps):
    P,Q=p.numerator,p.denominator
    V=[[0]*(i+1) for i in range(24)]+[[S*int(j>=17) for j in range(25)]]
    result=[]
    for n in range(1,max(caps)+1):
        # Ascending i leaves V[i+1] from the previous horizon.
        for i in range(max(0,24-n),24):
            nxt=V[i+1]
            for j,c in enumerate(V[i]):
                a,b=nxt[j],nxt[j+1]
                L=(Q-P)*c
                V[i][j]=rnd(P*(a+b)+L+root(L*L+(P*(b-a))**2,h),2*Q,h)
        if n in caps:result.append(V[0][0])
    return result
def shortfall(p,n):
    P,Q=p.numerator,p.denominator
    return up(S*sum(comb(n,j)*P**j*(Q-P)**(n-j) for j in range(24)),Q**n)
for P in [F(1,100),F(1,20),F(1,10)]:
    L,U=infinite(P,False),infinite(P,True)
    assert U-L<10**8
    print('p',P,'uncapped',display(L,U))
    caps=[int(n/P) for n in [24,40]]
    for n,a,b in zip(caps,finite(P,False,caps),finite(P,True,caps)):
        c=shortfall(P,n)
        assert b-a<10**8 and b<=U and L-b<=c
        print('cap',n,'tail',display(a,b),'binomial shortfall upper',display(c,c))
    x=F(1,10000) # per source false positive
    keep=(P/(P+(1-P)*(1-(1-x)**5)))**24
    sig=sum(F(comb(24,i)*4**i,5**24) for i in range(17,25))
    print('ideal ground false_positive=.0001 keep and .8 power','%.10g %.10g'%(float(keep),float(keep*sig)))
    eta=F(9,10)
    q=P/(P+eta*(1-P))
    print('effective p detection=.9',q,'conservative envelope',display(infinite(q,False),infinite(q,True)))
for alpha in [F(1,20),F(1,25)]:
    a,b=0,10**14
    while b-a>1:
        m=(a+b)//2
        if infinite(F(m,10**14),True)<=alpha*S:a=m
        else:b=m
    assert infinite(F(b,10**14),False)>alpha*S
    print('size',alpha,'largest independent p',display(a*10**11,b*10**11))

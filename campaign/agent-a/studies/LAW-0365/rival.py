"""Exact polynomial challenge. Standard library only."""
from fractions import Fraction as Q
from math import sqrt
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for j,u in enumerate(a):
        for k,v in enumerate(b):
            c[j+k]+=u*v
    return c
def power(a,n):
    b=[1]
    for _ in range(n):
        b=mul(a,b)
    return b
def integral(a):
    return sum(Q(u,j+1) for j,u in enumerate(a))
def moment(a,j):
    return integral([0]*j+a)
f=power([0,4,-4],4)
g=power([1,0,-1],4)
Q0=integral(f)
assert Q0==4**4*Q(24**2,362880)
print('bump area',Q0)
R=10**12
d=Q(1,10**7)
upperpi=Q(22,7)
def hazard(j,L):
    P=power(f,j)
    G=power(g,j)
    return upperpi*L*(2*(Q(3,4)*integral(P)-L*moment(P,1))*moment(G,1)*d*d+
                      integral(P)*moment(G,2)*d**3)
for L in (Q(1,2),Q(1,4)):
    beta=[Q(9,8),3*L,-6*L*L] # 6 x (1-x) at x=1/4 + L r
    B=L*integral(mul(f,beta))
    assert 1+B>Q(101,99)**2
    h2=1/(1+B)
    # TV <= probability of any extra point <= expected extra count
    tv=R*hazard(1,L)
    assert (1+tv)/2<Q(51,100)
    assert hazard(2,L)<=hazard(1,L)
    # C^p sequence: delta^(2p+2) R = 1
    affinity_bound=hazard(2,L)/(4*d*d) # for d=1e-7 ONLY
    smooth=upperpi*L*(2*(Q(3,4)*integral(mul(f,f))-L*moment(mul(f,f),1))*
                        moment(mul(g,g),1)+integral(mul(f,f))*moment(mul(g,g),2))/4
    assert affinity_bound<=smooth<Q(1,16)
    print('length',L,'beta moment',B,'H2',h2,'H %.10f'%sqrt(h2))
    print('added count upper %.10g success ceiling %.10g smooth TV^2 ceiling %.10g'%(
        tv,(1+tv)/2,smooth))
    print('constant fractional minimax error %.9f'%((1-sqrt(h2))/(1+sqrt(h2))))
k=Q0/4
for pieces in ((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1)):
    dt=[(1+s*k)/4 for s in pieces]
    T=sum(dt)
    radar=sum(dt[:2])/(2*T)
    print('quarter signs',pieces,'T',T,'radar_ratio',radar,'quarter',dt[0])
    assert dt[0]>Q(101,99)*Q(1,4)
    if len(set(pieces))==1:
        assert T>Q(101,99) and radar==Q(1,4)
    else:
        assert T==1
        if pieces[1]==1:
            assert radar>Q(101,99)*Q(1,4)
        else:
            assert radar==Q(1,4)

# Exploratory refinement after the pulse design, for signed estimators.
def centered(a,b,c):
    # a+b*X+c*(X^2-1/12), X=u-1/2
    return [a-b*Q(1,2)+c*Q(1,6),b-c,c]
def check(K,shift,p):
    for j in range(p):
        assert integral(mul(K,power([shift,1],j)))==int(j==0)
    return integral(mul(K,K))
for p in range(1,4):
    Kt=centered(1,-18 if p>=2 else 0,390 if p==3 else 0)
    Kx=centered(1,0,-15 if p==3 else 0)
    sq=check(Kt,1,p)*check(Kx,-Q(1,2),p)**2
    tvsq=upperpi*Q(1,2)*integral(mul(f,f))*integral(mul(g,g))/36
    assert tvsq<Q(1,16)
    print('p',p,'squared kernel norm',sq,'exponent',Q(p,2*p+3),'TV^2 upper %.9f'%tvsq)

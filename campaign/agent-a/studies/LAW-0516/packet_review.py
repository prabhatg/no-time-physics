"""Independent all-orders rival and heralded inversion tests. No survey inputs."""
from fractions import Fraction as R
from math import ceil,log,sqrt

def check(q,a,b):
    k=q-1
    def f(s):return s/(q-k*s)
    A=1-f(1-a)
    B=1-f(1-b)
    S=1-f(1-a-b)
    C=A+B-S
    r=k/q
    assert C==A*B*(2*r-r*r*S)
    assert C==q*k*a*b*(2+k*(a+b))/((1+k*a)*(1+k*b)*(1+k*(a+b)))
    recovered=1/(1-(1-sqrt(1-float(S*C/(A*B))))/float(S))
    assert abs(recovered-float(q))<1e-11
    for j in range(21):
        x=R(j,20)
        # Equal Poisson-seed and classical mixture cumulant generators divided by mean
        assert f(1-x)-1 == q/k*(1/(1+k*x)-1)
        # Thermal mixture rival
        for mu in [R(1,1000),R(1,10),R(1),R(10)]:
            h=k+q*mu
            assert 1/(1+mu*(1-f(1-x))) == k/h + q*mu/h/(1+h*x)
    return A,B,S,C
n=0
for q in [R(1001,1000),R(53,50),R(3,2),R(2),R(10)]:
    for j in range(1,20):
        for l in range(1,21-j):
            check(q,R(j,20),R(l,20))
            n+=1
print('rational splitter controls',n)
A,B,S,C=check(R(53,50),R(3,20),R(3,20))
print('q=1.06 a=b=.15 verified singleton')
print('A B S C C/(AB)',*['%.10f'%float(z) for z in (A,B,S,C,C/(A*B))])
print('ideal zero-background seeds at 90 percent power',ceil(log(.1)/log(float(1-C))))

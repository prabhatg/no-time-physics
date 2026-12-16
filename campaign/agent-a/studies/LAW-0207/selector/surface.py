from itertools import product
from fractions import Fraction as F
from math import factorial
# Compare the winner and symmetric local closed action in a fixed path frame.
# Compute every class-count vector up to k=29 (LAW-0207/color held-out max).
for k in range(2,30):
    z=0
    for i in range(k+1):
        for j in range(k+1-i):
            n=(i,j,k-i-j)
            h=[v for v,m in enumerate(n) for _ in range(m)]
            a=sum(30**sum(x==y for l,y in enumerate(h) if r!=l) for r,x in enumerate(h))
            closed=sum(m*30**(m-1) for m in n if m)
            assert a==closed
            z+=closed*factorial(k)//(factorial(i)*factorial(j)*factorial(n[2]))
    assert z==3*k*32**(k-1)
print('k=2..29 every occupation class and closed-action normalizer verified')
# A fixed winner at the local sink changes the predicted loop if
# the alternative has no register and ignores the intervention.
w=F(29,32)
print('k=3 choose path 1 as winner, conditional pair 12 vs no register',w,(2*w+w*w)/3)

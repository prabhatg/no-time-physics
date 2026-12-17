"""Propose strict outward rational steps, never used by the exact checker."""
from math import exp, acos, log, asinh, acosh, floor, ceil, factorial as fac, comb
from itertools import permutations

N = 256
α = .0003*N
d = 1.51
gain0 = sum(comb(4,k)/fac(k) for k in range(5))/54
normal = sum(comb(3,k-1)/fac(k) for k in range(1,5))/54
area = lambda z: sum(x>y for i,x in enumerate(z) for y in z[i+1:])
x = (1+.08*.281)/N/.0783
solo = 1.01*exp(α/2)*x
pair = 1.01*x**.5
print('floor millionths', *(floor(2e6*asinh(.1*(1-q)**.5)) for q in (solo,pair)))
print('wall ceiling millionths', ceil(1e6*acosh(6*(d-normal)-2)))
for M in (16,32):
    total=0
    for a in range(1,5):
        gain=0
        for k in range(a,5):
            s=0
            for u in permutations(range(k)):
                for v in permutations(range(k)):
                    t={j:k+u.index(j) if j>=a else j for j in u}
                    r=area([t[j] for j in u])+area([t[j] for j in v])
                    s+=max(0,1-4*r*r/M)
            gain+=s*comb(4-a,k-a)*2**(k-a)/(54*2**k*fac(k)**2)
        total+=comb(3,a-1)*2**(a-1)*(gain/(d-gain0))**2
    print(M, floor(total*1e10),ceil(-1e6*log(total)))

"""Port-count descent and shape degeneracy. No observational fit."""
from fractions import Fraction as Q
from math import sin,pi,log
import numpy as np
def cost(m,rank=2,c=Q(1),l=Q(1,25)):
    return 1-c+c*(Q(2*rank,m)-1)**2+l*m
for rank in [1,2,3,4]:
    for price in [Q(1,1000),Q(1,25),Q(1,8)]:
        k=min(range(rank,50),key=lambda m:cost(m,rank,l=price))
        print('rank',rank,'price',price,'ports',k,'dimension',k-1)
cnt=0
for c in [Q(1,4),Q(1,2),Q(3,4),Q(1)]:
    for j in range(1,11):
        l=c*j/100
        for start in range(2,41):
            m=start
            while True:
                k=min([i for i in [m,m+1,m-1] if i>=2],key=lambda i:cost(i,c=c,l=l))
                if k==m:break
                m=k
            assert m==4
            cnt+=1
print('converged local searches',cnt)
# Explicit parameter margin at representative lambda,h
l=Q(1,25);h=Q(1,50)
base=4*l+h/3
print('collision price',h,'four cost',base,'other lower margin',min(5*l,Q(1,9)+3*l,1+2*l)-base)
# Vary asymmetric coins. Axis weights are squared moduli.
rng=np.random.default_rng(431010)
x=rng.dirichlet(np.ones(3),size=10000)
assert np.allclose((x**2).sum(1)-1/3,((x-1/3)**2).sum(1))
print('checked second penalty on',len(x),'devices')
# redrawing local frames independently, first matching test
print('8-tip structural information bits %.6f'%(log(105,2)))

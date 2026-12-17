"""Exact arithmetic, phase in quarter-turns. Complete the shift cyclically on each energy shell."""
from math import isqrt
def shift(n,w,s):
    e=w+2*n*n
    r=isqrt(e//2)
    m=(n+s+r)%(2*r+1)-r
    return m,e-2*m*m
def run(n,w,q,k):
    m,b=shift(n,w,q)
    assert m==n+q and b>=0 and 2*m*m+b==2*n*n+w
    assert shift(m,b,-q)==(n,w)
    return (k*m-k*n)%4
for k in (0,1,-1):
    print('electric kick',k,'quarter-turns')
    for q in range(6):
        turns={run(n,w,q,k) for w in range(100,201) for n in (-2,-1,1,2)}
        assert turns=={(k*q)%4}
        print('charge',q,'restored states',404,'relative quarter-turns',turns.pop())

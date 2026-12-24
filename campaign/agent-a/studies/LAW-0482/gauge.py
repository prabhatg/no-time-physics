"""Supplementary gauge checks. Bits on four matter sites and four links."""
from itertools import product
from math import prod
def valid(n,x):
    return all((n[i]+x[i-1]+x[i])%2==0 for i in range(4))
physical=steps=0
for bits in product((0,1),repeat=8):
    n,x=bits[:4],bits[4:]
    if not valid(n,x):continue
    physical+=1
    assert sum(n)%2==0
    for i in range(4):
        m,y=list(n),list(x)
        j=(i+1)%4
        m[i]^=1
        m[j]^=1
        assert not valid(m,x)
        y[i]^=1
        assert valid(m,y)
        steps+=1
assert (physical,steps)==(16,64)
for links in product((-1,1),repeat=3):
    assert prod(links)==prod(reversed(links))
print(physical,'allowed of 256,',steps,'dressed pair toggles, 8 static star links')
q=-.4e-21
s=1.1e-21
assert abs(q)+2.576*s<1
print('neutron 99%% envelope %.5g null residual %.4g'%(abs(q)+2.576*s,abs(q)/s))
print('inner charge residual %.4g'%((.2-.17)/.02))

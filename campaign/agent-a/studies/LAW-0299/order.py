from collections import Counter
from itertools import combinations
from flint import arb as A,ctx
ctx.prec=140
quartics=[1234,5678,1256,3478,-2367,-1458,1357,3456,1278,-2358,-1467,2468,-1368,-2457]
def mul(x,y):
    a,s=x;b,t=y
    inv=sum((b&((1<<i)-1)).bit_count() for i in range(8) if (a>>i)&1)
    return a^b,s*t*(-1)**inv
gen=[(sum(1<<(int(i)-1) for i in str(abs(v))),-1 if v>0 else 1) for v in quartics]
group={(0,1):0}
for u in gen:
    assert mul(u,u)==(0,1) and all(mul(u,v)==mul(v,u) for v in gen)
    if u not in group:
        group.update({mul(u,v):j+len(group) for v,j in list(group.items())})
assert len(group)==len(set(a for a,s in group))==16
weights=Counter(a.bit_count() for a,s in group)
energies=Counter(-sum((-1)**((group[u]&k).bit_count()) for u in gen) for k in range(16))
assert weights=={0:1,4:14,8:1} and energies=={-14:1,0:8,2:7}
print('signed stabilizers and spectrum',sorted(weights.items()),sorted(energies.items()))
# Finite periodic transverse Ising ring. Energy difference of the parity sectors
# with h=1. Include the parity-enforcing unpaired k=0 particle when h>J.
for ratio in (A(1)/2,A(1),A(2)):
    for n in (4,8,16,32):
        def sector(d):
            e=A(0)
            for l in range(n):
                if l==0 and d==0:e-=abs(1-ratio)
                else:e-=(1+ratio**2-2*ratio*(A.pi()*(2*l+d)/n).cos()).sqrt()
            return e+(2*(1-ratio) if d==0 and ratio<1 else A(0))
        gap=sector(0)-sector(1)
        assert gap>0
        print('J/h, sites, parity splitting/h',ratio.str(3),n,gap.str(13))
print('unit action and reduced convention', (8*A.pi()/3).str(14),(A(1)/3).str(14))
print('action rms allowed under baseline and log priors',*( (3*A(v)/(8*A.pi())).str(12) for v in ['.14162','.0080265']))

"""Held-out stress checks after discovering the row test. No empirical data."""
from fractions import Fraction as F
from itertools import product
from math import comb

def cdf(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
n=3
x=F(3,5)
L=1-x
K=[L*comb(n,k)/8+x*[F(3,4),F(1,4),0,0][k] for k in range(4)]
assert K==[F(1,2),F(3,10),F(3,20),F(1,20)]
print('N=3 K=0..3',*K)
# Each spectator tuple is arbitrary. At uniform words listener flags vanish
# and the ideal junction is empty. Early mimic gives a fair empty bit there.
# Independently reconstruct by summing each 3-slot face from the Krawtchouk matrix.
from matrix import mat
from pathlib import Path
_,_,cols=mat(n)
for row in Path('vertices.tsv').read_text().splitlines()[1:]:
    size,e,kind,v=row.split('\t')
    if size!='3':continue
    vec=list(map(F,v.split()))
    def W(a):
        f=[a.count(i) for i in range(4)]
        val=vec[cols[0,f[0],*sorted(f[1:])]]
        for i in (1,2,3):
            others=sorted(f[j] for j in (1,2,3) if j!=i)
            for k in range(f[i]+1):
                for l in range(f[0]+1):
                    if k+l:
                        val+=(-1)**l*comb(f[i],k)*comb(f[0],l)*vec[cols[k+l,f[0]-l,f[i]-k,*others]]
        return val
    q=[F(0)]*4
    for a in product(range(4),repeat=n):
        w=W(a)
        assert w>=0
        q[a.count(0)]+=w
    lam=(12*F(e)-1)/5
    assert q==[0,1-lam,0,lam]
    print('uniform N=3 e',e,'colors',kind,'K=0..3',*q)
for k in [2,3]:
    print('cutoff <=',k,'of 40: size %.10f ideal-near %.10f contaminated %.10f'%(
        cdf(40,k,F(3,10)),cdf(40,k,F(3,400)),cdf(40,k,F(3,400)+F(1,100))))

print('Expected raw blocks for 40 uniform triples:',40*4**n)

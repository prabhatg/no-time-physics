from flint import arb as A,ctx
from itertools import product
ctx.prec=192
print('L k W visible lower free mirror weight invisible rival visible')
for L in [5,7,9,15,17,31,63,127,255,511,1023]:
    p=2*A.pi()/L
    k=p.sin();w=1-p.cos()
    bound=1-5*(w/k)**2
    free=(1-k/(k*k+w*w).sqrt())/2
    rival=9/(9+w*w)
    print(L,*[x.str(11) for x in [k,w,bound,free,rival]])
    if L>=17: assert bound>A('0.8')
    if L>=127: assert bound>A('.99')
    if L==1023: assert free>A('1e-6')
assert (A.pi()/17).tan()<A('.2') and (A.pi()/32).tan()<A('.1')
print('zero mode: k=W=0, no transfer')
for L in (5,25,125):
    # 2 generates units modulo 5^r. Represent F2[X]/Phi_L using bits.
    h=L//5
    assert len({pow(2,i,L) for i in range(4*h)})==4*h
    phi=sum(1<<(h*j) for j in range(5))
    def reduce(a):
        while a.bit_length()>4*h:
            a^=phi<<(a.bit_length()-4*h-1)
        return a
    s=[reduce((1<<j)^(1<<(-j%L))) for j in range(L)]
    n0=n1=0
    for a,b,c in product(s,repeat=3):
        z=a^b^c
        n0+=z==0;n1+=z==1
    assert n0==6*L-5 and n1==24
    assert all(a^b^c not in (0,1) for a,b,c in product(s[1:L//32+1],repeat=3))
    print('L total zero one safe octant',L,L**3,n0,n1,L**3-n0-n1,(L//32)**3)

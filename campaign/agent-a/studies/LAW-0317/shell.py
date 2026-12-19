from math import isqrt
from itertools import combinations_with_replacement as pairs
from fractions import Fraction as F
def counts(n,rounding=True):
    k=n*n
    box=range(2*n+1,4*n)
    ports=[(d,k//d) for d in range(1,4*n) if k%d==0 and k//d<4*n]
    on={(d+e,y+z) for (d,y),(e,z) in pairs(ports,2) if d+e in box and y+z in box}
    rational=set()
    for h in range(1,2*k+1):
        if (4*k*k)%h:continue
        j=4*k*k//h
        if (j+h)%2:continue
        prod=2*k+(j+h)//2
        for a in box:
            if prod%a==0 and prod//a in box:rational.add((a,prod//a))
    assert on<=rational
    total=len(box)**2
    print(n,total,len(on),len(rational),2*(total-len(rational)),end=' ')
    if not rounding:
        print('- - -');return
    rounded=set();exact=set();wide=0;peak=0
    for a in box:
        for b in box:
            D=a*b*(a*b-4*k)
            root=isqrt(D)
            assert (root*root==D)==((a,b) in rational)
            if root*root==D:
                roots=[F(a*b+r,2*b) for r in (root,-root)]
                assert all(d*(a-d)*b==a*k for d in roots)
                assert ((a,b) in on)==all(d.denominator==1 and (k/d).denominator==1 for d in roots)
                exact.update(roots)
            # Round d=(ab+sqrt(D))/(2b), y=(ab-sqrt(D))/(2a)
            # Half up. Negative radical requires -ceil(sqrt(D)).
            d=(a*b+root+b)//(2*b)
            y=(a*b-root-int(root*root<D)+a)//(2*a)
            for p,q in [(d,y),(a-d,b-y)]:
                assert p>0 and q>0 and abs(p*q-k)<=2*n
                peak=max(peak,abs(p*q-k))
                rounded.add((p,q))
            wide+=int(d*y!=k or (a-d)*(b-y)!=k)
    assert wide>=total-len(on)
    print(len(rounded),str(F(peak,k)),len(exact)+2*(total-len(rational)))
print('n inputs integer rational minIrrational roundedLabels maxRelativeError exactLabels')
for n in [3,5,8,16,24,30,31,32,60,64,120,128,256,512,1024]:counts(n,n<=256)
# No field shift, boost changes support. Giving either sign of charge to
# the particle with the larger plus momentum does not affect the test.
def integer(a,b):
    return [(d,y) for d in range(1,a) for y in range(1,b)
            if d*y==(a-d)*(b-y)==4]
for a,b in [(3,3),(4,4),(5,5),(25,1)]:
    print('m=2',a,b,integer(a,b))
assert integer(5,5)==[(1,4),(4,1)] and not integer(25,1)

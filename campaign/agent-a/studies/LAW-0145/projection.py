"""Cyclic character ring, index, and spectrum without any Yukawa fits."""
from itertools import product,combinations_with_replacement
from collections import Counter
def rep(weights):
    a=Counter(x%3 for x in weights)
    return tuple(a[i] for i in range(3))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(x,y):return rep(i+j for i in range(3) for j in range(3) for _ in range(x[i]*y[j]))
one=(1,0,0); reg=(1,1,1)
p=[0,0,1,2]
lin=rep(p)
pic=add(one,add(reg,reg))
# Fixed points give trace H² = 1 on a cubic, hence two nontrivial copies each.
assert sum(pic)==7 and pic[0]-pic[1]==1
cubs=rep(map(sum,combinations_with_replacement(p,3)))
quad=rep(map(sum,combinations_with_replacement(p,2)))
endom=mul(lin,lin)
shape=sub(cubs,endom)
assert shape==(2,1,1)
mixed=sub(endom,one)
fam=add(mixed,add(shape,shape));bar=add(pic,pic)
assert sub(fam,bar)==(3,3,3)
# Separate normal-sequence count: subtract two projective Lie algebras
normal=add(mixed,add(sub(cubs,one),sub(cubs,one)))
assert sub(normal,add(mixed,mixed))==fam
print('Pic, cubic polynomials, cubic shape, mixed',pic,cubs,shape,mixed)
print('27, anti, net',fam,bar,sub(fam,bar))
assert sum(fam)==23 and sum(bar)==14
corners=[]
for a,b,c in product(range(3),repeat=3):
    charges=((b-c)%3,(a-b)%3,(c-a)%3)
    triple=(a+b+c)%3
    assert sum(charges)%3==0 and (triple==0)==(len(set(charges))==1)
    if charges==(0,0,0):corners.append((a,b,c))
    if (a,b,c)==(1,0,0):
        counts=[(fam[-i%3],bar[i]) for i in charges]
        assert counts==[(9,6),(7,4),(7,4)] and triple==1
        print('L Q Qc Wilson phases',charges,'multiplicities',counts,'gauge generators',78-2*27)
assert corners==[(0,0,0),(1,1,1),(2,2,2)]
print('central kernel triples',corners)
# Independent character arithmetic for the candidate tangent-space dimension.
tsEnd=(10,10,10) # holomorphic Lefschetz input, 3 fixed points
primitive=sub(pic,one)
target=sub(mul(shape,lin),primitive)
poly=sub(mul(quad,lin),cubs)
assert poly==sub(tsEnd,target)
singlets=tuple(2*(a+b) for a,b in zip(poly,shape))
print('End TS, Hom obstruction, diagonal kernel, cross',tsEnd,target,poly,shape)
print('cover End V characters',singlets,'invariant',singlets[0])
assert singlets==(16,16,16)
print('cover H0(B), H0(C), monad lower bound',2*4*4,2*(20-1)+15,53-32+2)

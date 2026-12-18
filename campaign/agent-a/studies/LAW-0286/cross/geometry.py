"""Exploratory geometry counts after obtaining signed contractions independently."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
# Coordinates are doubled. Quotient modulo 4 and (2,2,2,2).
def rays(c):
    for d in product(range(-2,3),repeat=4):
        if sum(i*i for i in d)!=4:continue
        p=[a+b for a,b in zip(c,d)]
        if any(x%2 for x in p) or sum(p)%4!=2:continue
        w=[x//2%2 for x in p]
        yield w.index(1 if sum(w)==1 else 0),d

def chord(row,a,b):
    return (min(a,b),max(a,b),
            tuple(x-y for x,y in zip(row[min(a,b)],row[max(a,b)])))

centers=[tuple(2*x+r for x in b) for b in product((0,1),repeat=4)
         for r in (0,1) if not b[0] and (r or sum(b)%2==0)]
assert len(centers)==12
facets=[]
for c in centers:
    z=list(rays(c))
    for row in product(*[[y for x,y in z if x==k] for k in range(4)]):
        assert all(sum(x*y for x,y in zip(a,b))==0 for a in row for b in row if a!=b)
        facets.append((c,row))
assert len(facets)==12*16
a=b=c=d=0
for j in [1,2,3]:
    first,second=Counter(),Counter()
    common=Counter()
    k,l=sorted({1,2,3}-{j})
    for site,row in facets:
        u,v=chord(row,0,j),chord(row,k,l)
        first[site,u]+=1
        second[site,v]+=1
        common[site,u,v]+=1
    assert set(common.values())=={1}
    for entries in (first,second):
        assert set(entries.values())=={4}
        grouped=Counter(edge for site,edge in entries)
        assert len(grouped)==8 and set(grouped.values())=={6}
    shared=Counter((u,v) for site,u,v in common)
    assert len(shared)==48 and set(shared.values())=={4}
    print('partition',0,j,k,l,'complementary pair multiplicities',
          sorted(Counter(shared.values()).items()))
    # Two direct terms with each class pair specified, same or distinct centers.
    a+=12*16**2
    b+=12*11*16**2
    # Either class pair can supply the two volume-curvature centers.
    c+=2*8*comb(6,2)*4**2*10*16
    for site,u,v in common:
        # Count two different VR partners, excluding the shared root.
        d+=sum(first[t,u]*second[z,v] for t in centers for z in centers
               if t!=site and z!=site and t!=z)
assert d==3*12*16*(25-3)*16
counts=[a,b,c,d]
print('before ordinary backgrounds',*counts)
G=comb(12,4)*16**4*2106
assert G==68319313920
total=0
# full four-curvature weights have five inverse factors of 75, including
# two at a single four-curvature center. Zero contractions omitted.
for name,n,open_sites,background,factor,weight in zip(
        ['one four-curvature','two direct','one direct two mixed','one shared two mixed'],
        counts,[11,10,9,9],[3,3,2,2],[16,16,4,1],[2106,1326,-276,408]):
    value=n*comb(open_sites,background)*16**background*factor*weight
    print(name,'scaled numerator',value,'relative',F(value,75*G))
    total+=value
assert total==1249043615318016
print('sum',total,'absolute',F(total,75**5),'relative',F(total,75*G))

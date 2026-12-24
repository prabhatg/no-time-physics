import itertools, collections
from fractions import Fraction as Fr
def F(X,Y,Z): return ((1-Y)*Z,(1-Z)*X,(1-X)*Y)
rule=collections.Counter(); shared=collections.Counter(); win_shared=Fr(0)
for x,y,z,ra,rb,rc in itertools.product((0,1),repeat=6):
    X=x^rb^rc; Y=y^rc^ra; Z=z^ra^rb
    a,b,c=F(X,Y,Z)
    rule[((ra,x,a),(rb,y,b),(rc,z,c))]+=Fr(1,64)
    for f in [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]:
        shared[((ra,x,f[0]),(rb,y,f[1]),(rc,z,f[2]))]+=Fr(1,256)
        if f==(a,b,c): win_shared+=Fr(1,256)
def marg(D,idx):
    m=collections.Counter()
    for k,p in D.items(): m[tuple(k[i] for i in idx)]+=p
    return m
ok=all(marg(rule,s)==marg(shared,s) for s in [(0,),(1,),(2,),(0,1),(1,2),(0,2)])
print("single-site and pairwise record marginals identical:",ok, "; full distributions equal:",rule==shared)
print("rule wins: 1 ; shared source win prob:",win_shared)
print("uniform configs give no flag, mixed give exactly one:",all(sum(F(*u))==(0 if len(set(u))==1 else 1) for u in itertools.product((0,1),repeat=3)))
print("frontier crossing delta=(5/8-5/9)*27/20 =",(Fr(5,8)-Fr(5,9))*Fr(27,20),"=",float((Fr(5,8)-Fr(5,9))*Fr(27,20)))
print("score at v=5/9: (1+3v)/4 =",(1+3*Fr(5,9))/4," at v=5/8:",(1+3*Fr(5,8))/4, " at 3/7:",(1+3*Fr(3,7))/4)

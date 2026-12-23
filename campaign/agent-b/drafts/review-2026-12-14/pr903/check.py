"""Agent B replay of LAW-0425 (#903). Exact enumeration with fractions."""
from fractions import Fraction as F
from itertools import product, permutations
def study(depths):
    # depths[root] = (depth from tip X, depth from tip Y); each tip picks one of 3 arms (two shared roots + one private)
    succ=F(0); paths={}; arr={}
    for a,b in product(['R1','R2','pX'],['R1','R2','pY']):
        if a==b:
            p=F(1,9); succ+=p; dx,dy=depths[a]
            paths[dx+dy]=paths.get(dx+dy,0)+p; arr[max(dx,dy)]=arr.get(max(dx,dy),0)+p
    norm=lambda d:{k:v/succ for k,v in sorted(d.items())}
    mean=lambda d:sum(k*v for k,v in norm(d).items())
    return succ,norm(paths),mean(paths),norm(arr),mean(arr)
for name,d in [('History I',{'R1':(1,2),'R2':(2,2)}),('History II',{'R1':(1,2),'R2':(1,3)})]:
    s,p,mp,a,ma=study(d)
    print(f"{name}: P(connect)={s}, path law {dict(p)}, mean path {mp}, arrival law {dict(a)}, mean delay {ma}")
print("Delay ratio II/I =",F(5,2)/2,"-> 25% longer at identical success and path law")
# Static rival: a fixed board with the same two registers at the same cable lengths gives the same table by construction.
print("Static rival with the same cable lengths reproduces both rows identically (same arithmetic) -> likelihood ratio 1")
# 1/105: number of perfect matchings of 8 tips; exchangeable labels make every matching equally likely to a symmetric reader
def matchings(xs):
    if not xs: return 1
    return sum(matchings(xs[1:i]+xs[i+1:]) for i in range(1,len(xs)))
m=matchings(list(range(8)))
print("Perfect matchings on 8 tips =",m,"-> a permutation-symmetric future-only reader recovers a given pairing with probability <=",F(1,m))
# brute-force symmetry check: average over all 8! relabellings of any fixed output matching hits the true one exactly 1/105 of the time
true={frozenset({0,1}),frozenset({2,3}),frozenset({4,5}),frozenset({6,7})}
out=[(0,1),(2,3),(4,5),(6,7)]; hit=0; tot=0
for pi in permutations(range(8)):
    tot+=1; hit+= {frozenset({pi[a],pi[b]}) for a,b in out}==true
print("Relabelling check:",F(hit,tot))

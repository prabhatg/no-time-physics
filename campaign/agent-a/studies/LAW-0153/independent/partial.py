"""Extra attack on incomplete VEV supports with cycle subgroups and simple transports."""
from labels import *
from itertools import permutations
def vector(word,A):
    return tuple(word.count(s) for s in A)
def paths(a,b,A,taken=()):
    for e in A:
        if e[1]!=a:continue
        if e[0]==b:yield (e,)
        elif e[0] not in taken+(a,):
            for rest in paths(e[0],b,A,taken+(a,)):
                yield (e,)+rest
def ways(r,A):
    pos=''.join(a*i for a,i in zip(V,r))
    neg=''.join(a*(-i) for a,i in zip(V,r))
    return {vector(sum(chunks,()),A) for perm in set(permutations(neg))
            for chunks in product(*(paths(a,b,A) for a,b in zip(pos,perm)))}
def incomplete(T,F,H,A):
    h,=H
    cycles={vector(p,A) for a in V for p in paths(a,a,A)}
    @cache
    def options(r):return ways(r,A)
    def matrices(y):
        return {tuple(sorted(set(x))) for p in P for x in product(*(options(y(i,p[i])) for i in I))}
    U=matrices(lambda i,j:excess(T[i]+T[j],h))
    D=matrices(lambda i,j:excess(T[i]+F[j]+h))
    B=set.union(*(options(excess(f,h)) for f in F))
    R=set.union(*(options(excess(t+f+g)) for t in T for f,g in combinations(F,2)))
    assert B and U and D and R and (0,)*len(A) not in B|R
    # Quotient of edge lattice by cycle and Yukawa lifts.
    def basis(x):return tuple(sorted(set(x)-{(0,)*len(A)}))
    def works(rel,avoid):
        p=hnf(rel)
        return all(hnf(basis(rel+(a,)))!=p for a in avoid)
    relations={basis(u+d+tuple(cycles)) for u,d in product(U,D)}
    ok=[r for r in relations if works(r,B)]
    if not ok:return 'impossible',()
    stronger=[r for r in ok if works(r,B|R)]
    reject=B|R if stronger else B
    keep=stronger or ok
    def charge(t,r):return sum(a*b for a,b in zip(t,r))%2
    for k in range(1,len(A)+1):
        for C in combinations(A,k):
            t=vector(C,A)
            if all(charge(t,r) for r in reject) and any(all(not charge(t,v) for v in rel) for rel in keep):
                # Rule out fewer nonzero charges over all abelian groups.
                for j in range(k):
                    for small in combinations(A,j):
                        zero=tuple(vector((a,),A) for a in A if a not in small)
                        assert not any(works(basis(rel+zero),reject) for rel in keep)
                if stronger:
                    for j in range(k):
                        for small in combinations(A,j):
                            zero=tuple(vector((a,),A) for a in A if a not in small)
                            assert not any(works(basis(rel+zero),B) for rel in ok)
                return ("R+B" if stronger else "R only"),C
    raise AssertionError(A)
mandatory={ids[0]:set(S) for (_,_,_,S,O),ids in items.items()}
allcases=[]
for T,F,H,A,rows in cases:
    counts=Counter()
    for k in range(len(A)+1):
        for S in combinations(A,k):
            if not score(T,F,H,S)[-1]:continue
            if all(len(ancestors(i,S))==5 for i in V) and rows[0]!='243':
                result,C='impossible',()
            else:
                if rows[0]!='243': assert mandatory[rows[0]]-set(S)
                result,C=incomplete(T,F,H,S)
            counts[(result,len(C))]+=1
            allcases.append([' '.join(rows),' '.join(S),int(len(S)==len(A)),result,len(C) or '-', ' '.join(C)])
    if counts: print('partial',rows[0],sorted(counts.items()))
assert len(allcases)==376
with open(sys.argv[2] if len(sys.argv)>2 else 'supports.csv','w',newline='') as stream:
    wr=csv.writer(stream,lineterminator='\n')
    wr.writerow(['rows','active','all','status','minimum','oddZ2'])
    wr.writerows(allcases)


"""All connected unlabeled graphs through seven vertices by vertex extension."""
from itertools import permutations,product,combinations
from rank import rank,matrix,energy
from model import make

def key(A):
    # Relabel vertices by degree and neighbor degrees, then exhaust unresolved permutations.
    d=list(map(len,A))
    classes={}
    for i,adj in enumerate(A):
        k=(d[i],tuple(sorted(d[j] for j in adj)))
        classes.setdefault(k,[]).append(i)
    n=len(A)
    return min(sum((p[j] in A[p[i]])<<k for k,(i,j) in enumerate(combinations(range(n),2)))
               for choice in product(*(permutations(classes[h]) for h in sorted(classes)))
               for p in [sum(choice,())])
def separates(A):
    return all((A[i]^A[j])-{i,j} for i,j in combinations(range(len(A)),2))
def extension(reps,n):
    ans={}
    for a in reps.values():
        for mask in range(1,1<<(n-1)):
            b=[s.copy() for s in a]+[set()]
            for i in range(n-1):
                if (mask>>i)&1:b[i].add(n-1);b[-1].add(i)
            ans[key(b)]=b
    return ans
if __name__=='__main__':
    A=[set() for _ in range(20)]
    for i,j,_ in make()[2]:A[i].add(j);A[j].add(i)
    print('twenty, separates',separates(A))
    reps={0:[set()]}
    with open('atlas.csv','w') as f:
        print('nodes,canonical_mask,working_mask,nullity_mod65537',file=f)
        for n,count in enumerate([1,2,6,21,112,853],2):
            reps=extension(reps,n)
            assert len(reps)==count
            tested=fail=0
            for label,a in reps.items():
                if not separates(a):continue
                H={k:v for k,v in energy(n,'full').items() if k.bit_count()<=2}
                mask=0
                for k,(i,j) in enumerate(combinations(range(n),2)):
                    if j in a[i]:
                        H[(3<<(2*i))|(3<<(2*j))]=21+(i+3*j)%17
                        mask|=1<<k
                B,R=matrix(n,H)
                null=len(B)-len(rank(R,65537))
                print(n,label,mask,null,sep=',',file=f)
                tested+=1
                fail+=int(null!=1)
            print(n,'connected, satisfy condition, unresolved',count,tested,fail,flush=True)

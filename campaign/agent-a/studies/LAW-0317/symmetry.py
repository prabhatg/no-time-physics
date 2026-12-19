from itertools import permutations
from collections import Counter
from capacity import graph
def test(p):
    e=set(zip(*graph(p)))
    n=len(p)+1
    V=range(1,n)
    adj=lambda i:{b for a,b in e if a==i}
    pred=lambda i:{a for a,b in e if b==i}
    paths=[1]
    for i in range(1,n+1):paths.append(sum(paths[j] for j in pred(i)))
    size=0; obstruction=False
    for q in permutations(V):
        f=(0,)+q+(n,)
        if any((f[a],f[b]) not in e for a,b in e):continue
        size+=1
        for i in V:
            if i!=f[i]:continue
            moved=lambda S:any(f[j]!=j for j in S)
            if moved(pred(i))!=moved(adj(i)):obstruction=True
    return int(size>1),int(obstruction),paths[-1]
data=[test(p) for p in permutations(range(1,7))]
print(sorted(Counter((a,b) for a,b,c in data).items()))
print(sorted(Counter(c for a,b,c in data).items()))
assert sum(b for a,b,c in data)==419

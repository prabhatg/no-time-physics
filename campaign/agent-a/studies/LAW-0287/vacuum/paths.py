"""Independent component enumeration after LAW-0284/chord.
Only opposite lifts need checking by the capacity argument."""
from itertools import combinations,product
def factor(rows,targets,corners):
    # Enumerate all assignments of ordinary edges to the first lift.
    # Corners are the two mixed centers in the active lift on B.
    choices=[]
    for i,row in enumerate(rows):
        if len(row)==4:
            choices.append(tuple(combinations(row,2)))
        else:
            choices.append([c for k in range(3) for c in combinations(row,k)
                            if (k<=1 if i in corners[0] else k>=1)])
    total=0
    for first in product(*choices):
        if [sum(i in r for r in first) for i in range(4)]!=targets:continue
        weight=1
        for k in range(2):
            adj={}
            for i,row in enumerate(rows):
                for j in row:
                    if (j in first[i])==(k==0):
                        adj.setdefault(4+i,[]).append(j)
                        adj.setdefault(j,[]).append(4+i)
            paired=False
            while adj:
                stack=[next(iter(adj))]
                ends=[]
                while stack:
                    v=stack.pop()
                    if v not in adj:continue
                    neighbors=adj.pop(v)
                    if len(neighbors)==1:ends.append(v)
                    assert 1<=len(neighbors)<=2
                    stack.extend(neighbors)
                if not ends:weight*=3
                else:
                    assert len(ends)==2
                    if corners:
                        count=sum(p-4 in corners[k] for p in ends)
                        if not count:weight*=2
                        elif count==2:paired=True
                    else:
                        assert set(ends)==({0,1} if k==0 else {2,3})
            if corners:weight*=3 if paired else 2
        total+=weight
    return total
A=factor([range(4)]*3,[1,1,2,2],[])
B=factor([range(4)]*2+[(2,3)]*2+[(0,1)]*2,[2]*4,[{2,3},{4,5}])
print('opposite lift A cycle sum',A,'B path sum',B,'product',A*B)
assert A*B==104364

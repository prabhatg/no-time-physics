"""HIDDEN evaluator. No backgrounds or coordinates in the packets. Mark labels are explicit resources."""
import json
from joint import np,counts,linked,tips,eta,true
rng=np.random.default_rng(617719)
items=[]
def before(x,X):
    return (X[:,0]-x[0])>np.sqrt(((X[:,1:]-x[1:])**2).sum(1))
for T in [20,30,40]:
    for case in range(32):
        X,M,n,cells=counts(T,True)
        anchors=[before(r,X) for r in M[:8]]
        def signature(y):
            a=before(-y,-X)
            return [int(a.sum()),int(before(y,X).sum())]+[int((u&a).sum()) for u in anchors]
        def mid(y):
            return int(np.flatnonzero(np.all(M==y,axis=1))[0])
        paths=[]
        for (x,y),cell in zip(tips,cells):
            mids=linked(cell)
            assert len(cell)==n[mid(x),mid(y)]
            paths.append([mid(x),mid(y),[signature(t) for t in mids]])
        s=[signature(y) for y in M[:8]]+[None]*6+[signature(y) for y in M[14:]]
        item=[len(X),n[:8,14:].astype(int).tolist(),n[:8,8:14].astype(int).tolist(),
              n[8:14,14:].astype(int).tolist(),s,paths]
        items.append(item)
with open('records.jsonl','w') as packets:
    for i in rng.permutation(len(items)):
        a=items[i]
        print(json.dumps(a,separators=(',',':')),file=packets)
print('packets',len(items))

"""Eliminate the five reaction rows in F17, then check every solution and deletion."""
import csv,itertools
from model import train,held,A,B
names='ntpruvd'
def row(pair):
    a,b=pair
    return [a.count(s)-b.count(s) for s in names]
def solutions(pairs):
    rows=[row(pair) for pair in pairs]
    piv=[]
    for col in range(7):
        top=len(piv)
        k=next((i for i in range(top,len(rows)) if rows[i][col]%17),None)
        if k is None: continue
        rows[top],rows[k]=rows[k],rows[top]
        inv=pow(rows[top][col],-1,17)
        rows[top]=[v*inv%17 for v in rows[top]]
        for j in range(len(rows)):
            if j!=top:
                rows[j]=[(x-rows[j][col]*y)%17 for x,y in zip(rows[j],rows[top])]
        piv.append(col)
    free=[k for k in range(7) if k not in piv]
    for vals in itertools.product(range(17),repeat=len(free)):
        x=[0]*7
        for k,v in zip(free,vals): x[k]=v
        for k,r in zip(piv,rows): x[k]=-sum(r[j]*x[j] for j in free)%17
        assert all(sum(a*b for a,b in zip(row(p),x))%17==0 for p in pairs)
        yield x

all_rules=list(solutions(train))
assert len(all_rules)==len(set(map(tuple,all_rules)))==289
assert sum(q[0]==1 for q in all_rules)==17
deletions=[sum(1 for _ in solutions(train[:k]+train[k+1:])) for k in range(5)]
assert deletions==[4913]*5
print('scalar rules',len(all_rules),'deletion counts',deletions)
levels={**A,**B}
with open('solutions.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow([*names,'alpha','beta'])
    for x in all_rules:
        n,t,p,r,u,v,d=x
        beta=(p-n)%17
        assert x==[(n*levels[s][0]+beta*levels[s][1])%17 for s in names]
        assert (v-r-2*n)%17==0
        assert all(sum(a*b for a,b in zip(row(h),x))%17==0 for h in held)
        w.writerow([*x,n,beta])

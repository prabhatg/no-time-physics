from z3 import *
def check(a,b,hub=False):
    past={0:set()}
    groups=[]
    for idx,n in enumerate((a,b)):
        row=[]
        for _ in range(n-1):
            i=len(past)
            past[i]={0,*row}
            row.append(i)
        groups.append(row)
    if hub:
        past[len(past)]={r[-1] for r in groups}|{r[-2] for r in groups}
        past[len(past)-1]=set().union(*[past[i]|{i} for i in past[len(past)-1]])
    # For the extra common successor of the tips, the tips are no longer covers of top.
    edges=[]
    for j in past:
        if sum(j in preds for preds in past.values())>3: continue
        for i in past[j]:
            if sum(i in past[k] for k in past[j])<=3: edges.append((i,j))
    tip=groups[0][-1]
    C={tip}
    while True:
        S=C|set().union(*(set(e) for e in edges if C.intersection(e)))
        if S==C:break
        C=S
    return groups[1][-1] in C,len(edges)
for n in range(2,41):
    v,k=check(n,n)
    assert v==(n<=8)
    print(n,k,int(v))
for n,m in [(7,9),(8,7),(9,20),(5,30)]:
    print('asymmetric',n,m,check(n,m))
    assert check(n,m)[0]==(max(n,m)<=8)
print('bridge',check(20,20,True))
assert check(20,20,True)[0]
i,n=Ints('i n')
for test,extra,expect in [('long',n>=9,unsat),('boundary',n==8,sat)]:
    s=Solver()
    s.add(i>=1,i<=4,n-i>=1,n-i<=4,extra)
    print(test,s.check())
    assert s.check()==expect
    if expect==sat:
        assert s.model()[i].as_long()==4

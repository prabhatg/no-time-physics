from gauge import *
import csv
def columns(L):
    return list(range(L+1))+list(range(L))*2+[0,L,L//2,1]
def index(word,col):
    m=word[0]|word[1]
    return min(col[j] for j in range(m.bit_length()) if (m>>j)&1)
def system(L):
    H,P,*_=ladder(L)
    B=basis(P)
    R=comm(H,B)
    col=columns(L)
    rows=defaultdict(list)
    for word,s in R.items():rows[index(word,col)].append((word,s))
    return H,B,rows,{w:index(w,col) for w in B}
def advance(data,c,width):
    H,B,rows,at=data
    live={k for k in B if at[k]>=c and k not in H}
    parent={k:k if at[k]>=c else None for k in H}
    parent[None]=None
    def root(k):
        while parent[k]!=k:k=parent[k]
        return k
    window=[entry for i in range(c-1,c+width+1) for entry in rows[i]]
    for step in range(30):
        eliminated=set();merged=[]
        for (x,z),r in window:
            singles=[];pairs=[]
            for j in r:
                word=B[j]
                if word in live:singles.append(word)
                elif word in H:
                    second=x^word[0],z^word[1]
                    if word<second and root(word)!=root(second):pairs.append((word,second))
            if len(singles)==1 and not pairs:eliminated.add(singles[0])
            if not singles and len(pairs)==1:merged+=pairs
        if not (merged or eliminated):break
        live-=eliminated
        for i,j in merged:parent[root(i)]=root(j)
    groups={root(k) for k in H if at[k]==c}
    if c:groups.add(root(None))
    return sum(at[k]==c for k in live),len(groups)-1,step,len(window)
def signature(L,c):
    return tuple(i-c if -5<=i-c<=7 else (99 if i>c else -99) for i in [0,1,L//2,L])
if __name__=='__main__':
    import hashlib
    checked={}
    with open('windows.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['L','column','A','R','M','B','unresolved','extra_groups','rounds','rows'])
        for L in range(2,34):
            data=system(L)
            for c in range(L+1):
                key=signature(L,c)
                ans=advance(data,c,3)
                assert ans[:2]==(0,0)
                if key in checked:assert checked[key]==ans
                checked[key]=ans
                out.writerow([L,c,*key,*ans])
    print('all induction steps verified, signatures',len(checked))
    for L in [32,33,40,65,128,1001]:
        pool={signature(L,c) for c in range(L+1)}
        print('length, signatures, uncovered',L,len(pool),len(pool-set(checked)))
        assert pool<=set(checked)

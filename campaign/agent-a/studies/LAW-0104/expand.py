from locality import *
def peel(H,B,R):
    live=set(B)-set(H)
    parent={k:k for k in H}
    def find(x):
        while parent[x]!=x:x=parent[x]
        return x
    for step in range(len(B)):
        zeros=set();merges=[]
        for (a,b),row in R.items():
            terms=[B[i] for i in row if B[i] in live]
            pairs=[]
            for i in row:
                x,z=B[i]
                t=(a^x,b^z)
                if B[i] in H and B[i]<t and find(t)!=find(B[i]):
                    pairs.append((B[i],t))
            if not pairs and len(terms)==1:zeros.add(terms[0])
            if not terms and len(pairs)==1:merges+=pairs
        if not zeros and not merges:break
        live-=zeros
        for i,j in merges:parent[find(i)]=find(j)
    return len(live),len(set(map(find,parent))),step
if __name__=='__main__':
    for L in [2,3,4,5,6,7,8,12,19,32]:
        H,P,*_=ladder(L)
        B=basis(P)
        print('L unresolved words, energy groups, rounds',L,*peel(H,B,comm(H,B)),flush=True)
    for L in [2,3,4]:
        H,P,_,_,S,_=ladder(L)
        P+=[tuple(sorted(set(a+b))) for a,b in zip(S,S[1:])]
        B=basis(P)
        R=comm(H,B)
        print('expanded L,cols,rows',L,len(B),len(R),flush=True)
        for p in [65537,1000003]:
            piv=rank(R,p)
            print('prime rank residual',p,len(piv),len(B)-len(piv),flush=True)

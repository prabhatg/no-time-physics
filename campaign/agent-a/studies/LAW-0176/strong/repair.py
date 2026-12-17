from itertools import combinations
import numpy as np
import z3
from triality import grid

def quotient(B,L):
    A=np.array(B,dtype=np.int64).reshape(-1,L)%3
    # Gauss-Jordan rank and annihilator columns
    C=np.eye(L,dtype=np.int64)
    piv=0
    for j in range(L):
        k=np.flatnonzero(A[piv:,j])
        if len(k)==0:continue
        i=k[0]+piv
        A[[piv,i]]=A[[i,piv]]
        row=A[piv]*A[piv,j]%3
        A=(A-A[:,j:j+1]*row)%3
        A[piv]=row
        piv+=1
        C=(C-C[:,j:j+1]*row)%3
    if B:
        assert not np.any((np.array(B)@C)%3)
    return piv,C

def check(G,expected=None):
    edges=[(i,j) for i,row in enumerate(G) for j in row]
    V=len(G)
    L=len(edges)
    table={}
    for i in reversed(range(V)):
        for j in range(i,V):
            if i==j:
                table[i,j]=[(i,)]
            else:
                table[i,j]=[(i,)+s for k in G[i] if k<=j for s in table[k,j]]
    B=[]
    extra=[]
    lens=[]
    idx={e:j for j,e in enumerate(edges)}
    def chain(p):
        a=np.zeros(L,dtype=np.int64)
        for i,j in zip(p,p[1:]):a[idx[i,j]]=1
        return a
    for (i,j),P in table.items():
        if len(P)<2:continue
        for p,q in combinations([p for p in P if len(p)==3],2):
            B.append(chain(p)-chain(q))
        remaining={v for p in P for v in p[1:-1]}
        reps=[]
        while remaining:
            block={min(remaining)}
            for _ in range(len(remaining)):
                block.update({v for v in remaining if any(table[min(v,w),max(v,w)] for w in block)})
            remaining-=block
            reps.append(min((p for p in P if p[1] in block),key=lambda p:(len(p),p)))
        if len(reps)<2 or all(len(p)==3 for p in reps):continue
        reps.sort(key=lambda p:(-len(p),p))
        for q in reps[1:]:
            extra.append(chain(reps[0])-chain(q))
            lens.append(len(reps[0])+len(q)-2)
    rk,C=quotient(B,L)
    P=table[0,V-1]
    code=[tuple((chain(p)@C)%3) for p in P]
    allpairs=[(i,j) for i,j in combinations(range(len(P)),2)]
    equal=[(i,j) for i,j in allpairs if len(P[i])==len(P[j])]
    forb=lambda A:sum(code[i]!=code[j] for i,j in A)
    if expected:
        assert (L,len(B),rk,L-V+1-rk,len(P),len(allpairs),forb(allpairs),len(equal),forb(equal))==expected
    new,C2=quotient(B+extra,L)
    assert new==L-V+1
    assert len({tuple((chain(p)@C2)%3) for p in P})==1
    return L-V+1-rk,len(extra),max(lens,default=0)

if __name__=='__main__':
    print('missing rank, added faces, largest added perimeter')
    assert check(grid(4,4))==(0,0,0)
    print('six-cycle',*check([(1,2),(3,),(4,),(5,),(5,),()]))
    results={2:[],4:[]}
    with open('repair.dat','w') as out:
        for row in open('orders.dat'):
            d,r,*x,bits=row.split()
            G=[[] for _ in range(26)]
            for b,(i,j) in zip(bits,combinations(range(26),2),strict=True):
                if b=='1':G[i].append(j)
            vals=check(G,tuple(map(int,x)))
            print(d,r,*vals,file=out)
            results[int(d)].append(vals)
    for d,rows in results.items():
        a,b,c=zip(*rows)
        print('dimension',d,'missing rank sum, added sum, maximum perimeter, orders needing repair',sum(a),sum(b),max(c),sum(v>0 for v in a))
    # Independent center witnesses in small graphs.
    def query(name,conds,witness=False):
        s=z3.Solver()
        s.add(*conds)
        r=s.check()
        print(name,'allowed' if witness else 'excluded',str(r).upper())
        assert r==(z3.sat if witness else z3.unsat)
    a,b,c,d,e,f,g=z3.Ints('a b c d e f g')
    shift=[v>=0 for v in (a,b,c,d,e,f,g)]+[v<3 for v in (a,b,c,d,e,f,g)]
    hole=(a+b+c-d-e-f)%3!=0
    query('hole in six-cycle',shift+[hole],True)
    query('hole after extra face',shift+[hole,(d+e+f-a-b-c)%3==0])
    query('two tiled paths',shift+[(a+b-d-g)%3==0,(g+c-e-f)%3==0,hole])
    query('star',shift+[(a-b)%3==0,(a-c)%3==0,(b-c)%3!=0])
    u,v,w=z3.Reals('u v w')
    query('joint positivity',[u>=z3.Q(1,9),v>=z3.Q(1,9),w>=-1,u*v+w/100<=0])
    query('one tile calibration',[u>0,v==u*u,w==u*u+z3.Q(1,1800),w==v])

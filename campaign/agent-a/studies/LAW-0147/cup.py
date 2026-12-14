from ambient import *
import csv
def cech(v):
    out=defaultdict(int)
    for (i,j,k,x,a,b),c in v.items():
        for t in [1,2,4,8]:
            if not t&a:out[i,j,k,x,a+t,b]+=c*sign((a&(t-1)).bit_count())
            if not t&b:out[i,j,k,x,a,b+t]+=c*sign((b&(t-1)).bit_count()+a.bit_count()-1)
    return {u:c for u,c in out.items() if c}
def closed(M,v):
    z=cech(v)
    add(z,M.delta(v))
    assert not z
def check(f,table):
    print('diagonal',f)
    M=Model(f)
    V,dec=compute(M,False)
    E,_=compute(M,True)
    assert [triples(V.get(t,{})) for t in range(4)]==[(0,0,0),(9,7,7),(6,4,4),(0,0,0)]
    assert triples(E[0])==triples(E[3])==(1,0,0)
    assert triples(E[1])==triples(E[2])[::-1][2:]+triples(E[2])[::-1][:2]
    A=[u for u in E[1] if char(u)==0]
    print('neutral phases',sorted(Counter(map(phase,A)).items()))
    B=list(V[1]);C=list(V[2])
    for b in B:
        assert V[1][b]=={b:1} and b[2]==0 and b[1]>=10
        closed(M,include(b))
    mats=[Span() for _ in range(3)]
    sources=[Span() for _ in range(3)]
    outputs=[Span() for _ in range(3)]
    for idx,u in enumerate(A):
        v={}
        for z,c in E[1][u].items():add(v,M.transfer(z,True),c)
        closed(M,v)
        assert M.retract(v)==E[1][u]
        W=defaultdict(dict)
        for n,(_,g,_,p) in enumerate(B):
            w={(-1,j,k,join(x,p),a,b):c for (i,j,k,x,a,b),c in v.items() if i==g}
            closed(M,w)
            left,r=dec[2].reduce(M.retract(w),{})
            assert not left
            h=char(B[n])
            outputs[h].push(r,{})
            for o,val in r.items():
                assert char(o)==h
                W[h][C.index(o),n]=val
                table.writerow([''.join(map(str,f)),idx,phase(u),h,C.index(o),n,str(val),o,B[n]])
        for h,w in W.items():
            mats[h].push(w,{})
            for t in {i for i,j in w}:sources[h].push({j:a for (i,j),a in w.items() if i==t},{})
            print('cup',idx,phase(u),'sector',h,'(row,column)',sorted(w.items()))
    dims=[[len(a.piv) for a in T] for T in [mats,outputs,sources]]
    print('map space, outputs, row span',dims)
    if all(f):
        assert triples(E[1])==(16,16,16)
        assert not any(phase(u) in [(1,1,2,2),(2,2,1,1)] for u in A)
        assert dims==[[4,0,0],[2,0,0],[4,0,0]]
if __name__=='__main__':
    with open('couplings.csv','w') as fp:
        t=csv.writer(fp,lineterminator='\n')
        t.writerow(['f','eta','phase','sector','row','col','entry','output basis label','input basis label'])
        for f in [(1,1,1,1),(2,2,1,1),(1,1,1,0),(0,1,1,1)]:check(f,t)

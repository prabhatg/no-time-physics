"""Exploratory quadratic obstruction via ordered Cech cup, no symmetrization of chart order."""
from cup import *
def mul(v,w):
    out=defaultdict(int)
    buckets=defaultdict(list)
    for (i,j,k,x,a,b),c in w.items():
        buckets[j,a&-a,b&-b].append((i,k,x,a,b,c))
    for (i,j,k,x,a,b),c in v.items():
        d=G[j][0]-G[i][0]-k.bit_count()
        for s,l,y,r,t,e in buckets[i,1<<(a.bit_length()-1),1<<(b.bit_length()-1)]:
            if k&l:continue
            power=(b.bit_count()-1)*(r.bit_count()-1)+d*(r.bit_count()+t.bit_count()-2+l.bit_count())
            power+=sum((k&(bit-1)).bit_count() for bit in (1,2,4) if l&bit)
            out[s,j,k|l,join(x,y),a|r,b|t]+=c*e*sign(power)
    return {u:c for u,c in out.items() if c}
def score(f,writer):
    print('f',f)
    M=Model(f)
    E,dec=compute(M,True)
    A=[u for u in E[1] if char(u)==0]
    B=[u for u in E[2] if char(u)==0]
    L=[]
    for u in A:
        v={}
        for z,c in E[1][u].items():add(v,M.transfer(z,True),c)
        closed(M,v);L.append(v)
    print('lengths',list(map(len,L)))
    count=0;raw=0
    for i,j in combinations_with_replacement(range(len(A)),2):
        v=mul(L[i],L[j])
        if i!=j:add(v,mul(L[j],L[i]))
        if not v:continue
        raw+=1
        closed(M,v)
        w,r=dec[2].reduce(M.retract(v),{})
        assert not w
        if r:
            count+=1
            for p,c in sorted(r.items()):writer.writerow([''.join(map(str,f)),i,j,B.index(p),str(c)])
            print('quadratic',i,j,[(B.index(p),c) for p,c in r.items()])
    print('raw products, nonzero obstruction pairs',raw,count)
if __name__=='__main__':
    with open('quadratic.csv','w') as fp:
        w=csv.writer(fp,lineterminator='\n');w.writerow(['f','i','j','output','coef'])
        for f in [(1,1,1,1),(1,1,1,0),(0,1,1,1)]:score(f,w)

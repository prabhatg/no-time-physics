"""Arb one-sided transfer bound. Only transverse errors enter."""
from flint import arb as R,ctx
ctx.prec=200
data=[list(map(R,t.split())) for t in open('pairs.dat') if not t.startswith('#')]
for end in [5,6]:
    nodes=[R(1)]+[1+t[0] for t in data[:end]]
    weights=[nodes[-1]/(x*y) for x,y in zip(nodes,nodes[1:])]
    c=[x-y for x,y in zip(weights,weights[1:])]+[weights[-1]]
    def bound(k):
        d=[*c[:-1],c[-1]-k]
        v=sum(x*y[1] for x,y in zip(d,data))
        s=sum((x*y[2])**2 for x,y in zip(d,data)).sqrt()
        return v/s
    central=sum(x*y[1] for x,y in zip(c,data))/data[end-1][1]
    low=R(1);high=R(3)
    assert bound(low)>R('1.645') and bound(high)<0
    for j in range(75):
        mid=(high+low)/2
        if bound(mid)>R('1.645'):low=mid
        else:
            assert bound(mid)<R('1.645')
            high=mid
    eps=(low-1)/(low+1)
    print('pairs',end,'R plug-in, null z, 95% lower R, min epsilon',*(t.str(10) for t in [central,bound(R(1)),low,eps]))
    assert (R('1.645')/R(2).sqrt()).erfc()/2<R('.05')

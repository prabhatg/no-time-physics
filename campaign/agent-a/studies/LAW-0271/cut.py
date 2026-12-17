from pathlib import Path
from flint import arb as A,ctx
ctx.prec=156
def fmt(*args):print(*(x.str(10) if isinstance(x,A) else x for x in args))
costs=['.20','.25','.30','.375']
def data(tag):
    rows=[list(map(A,l.split())) for l in Path('inverse/inputs/'+tag+'.dat').read_text().splitlines()[1:]]
    E=sum(a+r for k,a,r,b in rows)
    J=(rows[0][1]+sum(r/(1+k*k).sqrt() for k,a,r,b in rows))/E
    Y=sum(a/k for k,a,r,b in rows[1:])/E
    R=(rows[0][1]+sum(r for k,a,r,b in rows))/E
    def low(q):
        assert all(k<q or k>q for k,*_ in rows)
        return sum(a/k for k,a,r,b in rows[1:] if k<q)/E
    return [J,Y,R,*[low(A(t)) for t in costs]]
def compare(start,end,det=False):
    j,y,e=start[:3];l,z,h=end[:3]
    gap=2*(j-l)+y-z
    fmt('net_F net_G W_drop energy_gain',l-j+z-y,gap/2,gap,h-e)
    for q,a,b in zip(costs,start[3:],end[3:]):
        k=A(q)
        s=b-a
        c=k+1/(4*k)
        # Positive net low count is a lower bound on gross soft production.
        # Each angular-producing event pays c per soft daughter plus two
        # for a pair, since 1/k-2 >= 1/(4k) whenever k<=3/8.
        assert k>0 and k<=A(3)/8
        bound=c*s+gap
        fmt(q,s,s-gap/2,bound,bound+h-e)
        if det and q=='.20':
            assert s>A('.65') and bound>A('1.16') and bound+h-e>A('1.19')
print('cut deltaSoft min_D_plus_B min_forward_energy min_inverse_energy')
for u,v in [('base640','base1600'),('fine640','fine1600'),('fine1600','fine4800'),('fine640','fine4800')]:
    print(u,v)
    compare(data(u),data(v),u=='fine640' and v=='fine4800')
for name in ['newseed','volume']:
    path=Path('response/'+name+'.rep')
    if path.exists():
        rows=[list(map(A,l.split())) for l in path.read_text().splitlines()[1:]]
        last=[r for r in rows if r[2]<A('.05')][-1]
        for r in [last,rows[-1]]:
            fmt(name,'stop_UV',r[0],r[2])
            compare(rows[0][3:10],r[3:10])

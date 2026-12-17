import gauge as g
import interval as v
import proton as pr
from fractions import Fraction as F
base=g.delta
A=v.A
def switch(tags):
    def pair(rep):
        b,B=base(rep)
        if g.groups[g.reps.index(rep)] not in tags:return b,B
        c,t=g.indices(rep)
        return [x*F(3,2) for x in b],[[x+t[i]*(8*c[j]+(F(4,3)*[0,2,3][i] if i==j else 0)) for j,x in enumerate(row)] for i,row in enumerate(B)]
    g.delta=pair
    g.exact.cache_clear();g.terms.cache_clear();v.coeff.cache_clear()
tag='DUUQQL'
ms=[100000]*3+[30000]*2+[1100]
def show(name,*xs):print(name,*['%.11g'%x for x in xs])
def calc(tags):
    switch(tags)
    b=g.exact(tag)[0]
    print('partners',tags or 'none','b',*map(str,b))
    for order in [1,2]:
        row=g.run(tag,ms,order=order)
        show('order mu gap inverse',order,*row[:3])
        if not row[0]:
            path=g.run(tag,ms,order=order,full=True)
            t=path[-1][1]
            show('end x1 x2 x3',g.MZ*g.exp(t),*path[-1][-1](t)[:3])
    if row[0]:
        a=pr.path(ms)
        show('mu x gap AS ASb lifetime',*a,pr.lifetime(a))
if __name__=='__main__':
    for tags in ['', 'L', 'DUQ','DUQL']:calc(tags)

def certify(tags):
    switch(tags)
    raw=v.rhs
    observed=[]
    def stamped(tag,x):
        y=raw(tag,x)
        if isinstance(y[0],A):
            observed.append((x[0]-x[1],y[0]-y[1]))
        return y
    v.rhs=stamped
    D,Q,L=A(100000),A(30000),A(1100)
    for degree in [6,8]:
        observed.clear()
        if tags in ['DUQ','DUQL']:
            x=list(map(lambda y:A(str(y)),g.X))
            start=A('91.19')
            for active,m in zip(['','L','LQQ','LQQDUU'],[L,Q,D,A('2.435e18')]):
                x=v.advance(active,x,(m/start).log(),d=degree)
                start=m
            print('Arb end',degree,*[z.str(10) for z in x[:3]],'diff',(x[0]-x[1]).str(10))
            assert x[0]>x[1]
        else:
            limits=('3.08340e16','3.08342e16') if tags else ('1.34067e16','1.34069e16')
            y=v.calc(tag,[D,D,D,Q,Q,L],limits,d=degree)
            assert y>A('.25') if tags else abs(y)<A('.14')
        print('max difference derivative',max(r.upper() for _,r in observed).str(9))
        assert all(r<0 for _,r in observed)
    v.rhs=raw
if __name__=='__main__':
    for tags in ['', 'L', 'DUQ','DUQL']:
        print('certify',tags or 'none')
        certify(tags)

from reference import integrate,A,show
def half(k):
    return integrate(A('.5'),k,steps=48,n=14,half=True)
# Fixed intervals of width .02 cover the closed range [0,.56].
aa=[];dd=[]
for j in range(28):
    k=(A(j)+A('.5', '.5'))/50
    a,b,c,d=half(k)
    assert a<0 and d<0
    aa.append(a.upper())
    dd.append(d.upper())
show('upper diag a d',max(aa),max(dd))
a,b,c,d=half(A(0))
show('zero a b c d',a,b,c,d)
assert b.contains(0) and c<0
lo=A('.50');hi=A('.56')
assert half(lo)[2]<0 and half(hi)[2]>0
for j in range(28):
    m=(lo+hi)/2
    test=half(m)[2]
    if test<0:lo=m
    else:
        assert test>0
        hi=m
for k in [lo,hi]:
    a,b,c,d=half(k)
    print('k c trace',k.str(15),c.str(10),(2+4*b*c).str(15))
assert half(lo)[2]<0 and half(hi)[2]>0
assert hi-lo<A('1e-9')
G=A('1555848.307'); M=A('2.435e18')
mass=A(32).sqrt()*G**2/(M*A('.938272')).sqrt()
show('upper edge GeV',lo.union(hi)*mass)

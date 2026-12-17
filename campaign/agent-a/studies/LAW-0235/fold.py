"""Interval continuation in v, the R-to-hub areal ratio."""
from flint import arb as A,arb_series as S,ctx
ctx.prec=144
ctx.cap=3
p=A('.0086543123993')
c=p/(1-2*p)
def poly(u,v):
    return 9*v*(v-1)+c*((2-v)*(u**3+v**3-2)+3*v*(u**2+v**2-2))
def fu(u,v):return c*(3*(2-v)*u*u+6*v*u)
def root(v):
    u=A(5)
    for _ in range(13):
        u=(u-poly(u,v.mid())/fu(u,v.mid())).mid()
    if not u>0:return
    I=u+A(0,2*abs(poly(u,v)/fu(u,v)).upper()+A('1e-30'))
    if not I>0:return
    U=u-poly(u,v)/fu(I,v)
    if not I.contains_interior(U):return
    x=S([v,A(1)])
    y=S([U])
    m=-poly(y,x)[1]/fu(U,v)
    y=S([U,m])
    h=-poly(y,x)[2]/fu(U,v)
    y=S([U,m,h])
    T=poly(x,y)/y**2
    return U,m,T[0],T[1],2*T[2]
a=A('.53224659012')
b=A('.53224659014')
for x in (a,b):
    data=root(x)
    print('v u du T dT ddT',x,*data)
assert root(a)[3]>0 and root(b)[3]<0
def cover(l,h,edge=False):
    todo=[(l,h)]
    count=0
    while todo:
        l,h=todo.pop()
        v=l.union(h)
        data=root(v)
        count+=1
        if data:
            u,s,T,dt,ddt=data
            if s<0 and u<6 and (ddt<0 if edge else dt<0):continue
        assert h-l>A('1e-17') and count<100000,(v,data)
        m=((l+h)/2).mid()
        todo.extend(((l,m),(m,h)))
    print('cover',count)
cover(a,b,True)
cover(b,A(1))
u,s,t,dt,ddt=root(a.union(b))
L=t/3
gamma=(L+1/u-1)/(L-1/u+1)
print('u T L gamma r/rV',u,t,L,gamma,1/L.root(3))
assert t>A('7.274404439') and t<A('7.274404442')

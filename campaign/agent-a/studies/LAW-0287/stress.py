"""Integer edge audit, Laurent form factors and Arb enclosures."""
from collections import Counter
from itertools import product
from flint import arb,ctx
ctx.prec=160
def stencil(i,j,shear,copy=0):
    k=3-i-j
    def x(a,b,c):
        v=[0]*3
        v[i],v[j],v[k]=a,b,c
        return tuple(v)
    w={}
    def edge(u,v,m,channel=0):
        key=(*sorted((u,v)),channel)
        assert key not in w
        w[key]=m
    if not shear:
        for a in [0,1]:
            edge(x(0,a,0),x(1,a,0),1,copy)
            edge(x(a,0,0),x(a,1,0),1,copy)
            edge(x(0,a,0),x(1,1-a,0),-1)
    else:
        for z in [-1,0,1]:
            for a,b in product(range(2),repeat=2):
                m=(2*a-1)*(2*b-1)
                p=x(a,b,z)
                if not a:
                    edge(p,x(1-a,1-b,z),m*(1 if z else -2))
                if z:
                    edge(p,x(1-a,b,0),-m)
                    edge(p,x(a,1-b,0),-m)
                    for t in [0,1]:edge(p,x(a,b,0),m,t)
    return w

def evaluate(w):
    force,degree,monopole,dipole=map(lambda _:Counter(),range(4))
    form=Counter()
    for (u,v,c),m in w.items():
        r=[b-a for a,b in zip(u,v)]
        assert sum(abs(t) for t in r) in [1,2] and (not c or sum(map(abs,r))==1)
        degree[u]+=m
        degree[v]+=m
        for i in range(3):
            force[u,i]+=m*r[i]
            force[v,i]-=m*r[i]
            for j in range(3):
                a=m*r[i]*r[j]
                monopole[i,j]+=a
                for l in range(3):dipole[i,j,l]+=a*(u[l]+v[l])
        # Horizontal: phase at layer n. Inclined: uniform integral on [n,n+1].
        for mode,f in [('+',r[0]**2-r[1]**2),('x',2*r[0]*r[1])]:
            form[mode,abs(r[2]),min(u[2],v[2])]+=m*f
    assert not any(force.values()) and not any(monopole.values()) and not any(dipole.values())
    return sum(m*m for m in w.values()),sum(m%2 for m in degree.values()),{a:b for a,b in form.items() if b}

for i,j in [(0,1),(0,2),(1,2)]:
    for shear,c in [(False,0),(False,1),(True,0)]:
        w=stencil(i,j,shear,c)
        cost,odd,F=evaluate(w)
        if shear:
            assert (cost,odd)==(44,8)
            assert F==({('x',0,-1):4,('x',0,0):-8,('x',0,1):4} if j==1 else {})
        else:
            assert (cost,odd)==(6,4)
            s=1-2*i
            assert F==({('+',0,0):s,('+',0,1):s,('+',1,0):-2*s} if j==2 else {})
        print(i,j,'shear' if shear else 'square',c,len(w),'norm2',cost,'odd',odd,'undoubled',F)
print('L, q, plus, cross, cross/plus, plus/q^4, cross/q^4')
for L in [5,6,8,12,24,48,96,192,384]:
    q=2*arb.pi()/L
    x=q/2
    p=32*(2*(x.cos()-x.sin()/x))**2
    c=2*(32*x.sin()**2)**2
    assert p>0 and c>0 and c>p
    print(L,*[v.str(13) for v in (q,p,c,c/p,p/q**4,c/q**4)])
print('J gaps square shear intermediate',12,88,3)
print('inherited strip in layers',(1/(arb(76)/55).log()).str(14))

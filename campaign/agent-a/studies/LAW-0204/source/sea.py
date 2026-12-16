from scores import *
ctx.prec=156
@lru_cache(None)
def photons(n):
    pts=[]
    for k in product(range(-2*n,2*n+1),repeat=3):
        d=sum(x*x for x in k)
        if 0<d<=4*n*n:
            pts.append((k,A(d)/n**2,A(d).sqrt()/n))
    return pts
@lru_cache(None)
def loop(n,labels):
    scale=10**29
    p=tuple(A(a,1)/scale for a in labels)
    p2=norm(p)
    e=(1+p2).sqrt()
    w=A(1)/16/(2*n*A.pi())**3
    tr=bl=ga=A(0)
    for k,k2,om in photons(n):
        pk=dot(p,k)/n
        l=(e*e-2*pk+k2).sqrt()
        S=1-(1+pk*(pk-k2)/k2)/(e*l)
        assert l+om>e and S>0 and S<2
        tr-=S/(om*(l+om-e))
        bl+=(2-S)/(om*(l+om+e))
        ga+=(e*e-pk)/(k2*e*l)
    return tuple(w*a for a in (tr,bl,ga))
def shift(n,p):
    e=(1+norm(p)).sqrt()
    p=tuple(abs(u) for u in p)
    labels=tuple(int((u*10**29).mid().floor().unique_fmpz()) for u in p)
    assert all(A(l,1).contains(10**29*u) for l,u in zip(labels,p))
    return tuple(a-b/e for a,b in zip(loop(n,tuple(sorted(labels))),loop(n,(0,0,0))))
def edge(P,n):
    return tuple(2*u for u in shift(n,(A(0),A(0),A(P)/2)))
def lines(n,N,P,h):
    z=[]
    for orbit in modes(n,N,A(P),A(0),A(2)):
        p=orbit[0][0]
        t=sub((A(0),A(0),A(P)),p)
        z.append(add(shift(h,p),shift(h,t)))
    return z
if __name__=='__main__':
    for h in [4,8]:
        for P in [0,1,2,3]:
            if h==8 and P not in (0,2):continue
            pairs=edge(P,h)
            for tag,x in enumerate([*pairs,sum(pairs)]):
                print('edge',h,P,tag,*tick(x),flush=True)
            for n,N in ([(10,26),(6,14)] if h==4 else [(10,26)]):
                for j,row in enumerate(lines(n,N,P,h)):
                    print('row',h,P,n,N,j,*[a for v in row for a in tick(v)],flush=True)

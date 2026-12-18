from flint import arb as A,ctx
ctx.prec=260
G=A(4)/27
g=G.sqrt()
def show(*xs):print(*(x.str(12) if isinstance(x,A) else x for x in xs))
def state(k,q,steps):
    s=sum(x*x for x in k)
    def pieces(e):
        l=e-q*mu
        a=e-A(q)/3
        x=1+s-a*a
        D=x+1
        B=M+s-l*l
        R=[B-G*t*t/D for t in k]
        return a,l,x,D,R
    def positive(e):
        a,l,x,D,R=pieces(e)
        if any(t<0 for t in R):return False
        assert D>0 and all(t>0 for t in R)
        z=x-sum(G*t*t/r for t,r in zip(k,R))
        assert z>0 or z<0
        return z>0
    lo=1+A(q)/3
    hi=(1+s).sqrt()+A(q)/3
    assert positive(lo) and not positive(hi)
    for _ in range(steps):
        mid=(lo+hi)/2
        if positive(mid):lo=mid
        else:hi=mid
    return lo.union(hi)
def values(k,q,e):
    a=e-A(q)/3
    l=e-q*mu
    D=2+sum(t*t for t in k)-a*a
    R=[M+sum(t*t for t in k)-l*l-G*t*t/D for t in k]
    v=[A(1)]
    L=[a]
    for t,r in zip(k,R):
        v.extend([-g*t/r,G*t*t/(r*D)])
        L.extend([l,a])
    b=sum(x*y*y for x,y in zip(L,v))
    def T(i,u,w):
        j=1+2*i
        return g*((u[0]+u[j+1])*w[j]+u[j]*(w[0]+w[j+1]))
    lv=[x*y for x,y in zip(L,v)]
    J=[t+T(i,v,lv)/(2*b) for i,t in enumerate(k)]
    V=[(t*sum(z*z for z in v)+T(i,v,v)/2)/b for i,t in enumerate(k)]
    H=sum(y*y for y in lv)/b
    assert b>0 and sum(x*x for x in V)<1
    return v,b,J,V,T,H
def delta(u):
    k=[A(3),u]
    return state(k,1,150)+state(k,-1,150)-6
for label,M,mu in [('A',A(931)/432,A(1)/12),('B',A(169)/81,A(1)/9)]:
    print(label)
    lo=A(0);hi=A(1)
    assert delta(lo)<0 and delta(hi)>0
    for _ in range(75):
        u=(lo+hi)/2
        if delta(u)<0:lo=u
        else:
            assert delta(u)>0
            hi=u
    # monotonicity not needed: enclose energies with endpoint momentum held fixed,
    # adding an error via the global velocity bound.
    mid=(lo+hi)/2
    u=lo.union(hi)
    e=state([A(3),mid],1,150)+A(0,hi-lo)
    f=6-e
    k=[A(3),u]
    v,b,_,_,T,_=values(k,1,e)
    w,c,*_=values([A(-3),u],-1,f)
    prod=sum(x*y for x,y in zip(v,w))
    amp=2*u*prod+T(1,v,w)
    time=(e-f)*prod-2*sum(x*y*(mu if i%2 else A(1)/3) for i,(x,y) in enumerate(zip(v,w)))
    ward=6*(time-T(0,v,w))
    assert ward.contains(0) and amp>0 and 0<f
    show('K=6 u E+ E- transverse normed Ward',u,e,f,amp,amp/(2*(b*c).sqrt()),ward)
    print('L, shift-current swap/u^3, frequency proxy/u^3, central projection, stress energy H')
    for L in (8,12,16,24,32,48,64):
        t=2*A.pi()/L
        k=[2*t,t]; p=[A(0),t]
        ea=state(k,1,145);eb=state(p,1,145)
        v,_,j,x,_,H=values(k,1,ea)
        _,_,i,y,_,_=values(p,1,eb)
        d=j[1]+i[1]-j[0]
        proxy=ea*(x[1]-x[0])+eb*y[1]
        assert not (d-proxy).contains(0)
        show(L,d/t**3,proxy/t**3,1/sum(a*a for a in v),H)
    # A patch of the transverse phase-space surface. Fixed y polarization.
    # Bound the roots for all angles by the velocity bound around the axial split.
    dx=A('0.00006')
    da=A('0.00018')
    dr=A('0.0019')
    for sign in (-1,1):
        trial=mid+sign*dr
        assert sign*delta(trial)>2*(dx+da*trial)
    xx=A(3)+A(0,dx)
    rr=mid+A(0,dr)
    angle=A(0,da)
    yy,zz=rr*angle.cos(),rr*angle.sin()
    er=e+A(0,dx+dr+(mid+dr)*da)
    l1=[xx,yy,zz]
    l2=[xx-6,yy,zz]
    v,b,_,V,T,_=values(l1,1,er)
    w,c,_,W,_,_=values(l2,-1,6-er)
    assert 0<(V[1]+W[1])*angle.cos()+(V[2]+W[2])*angle.sin()
    J=2*yy*sum(x*y for x,y in zip(v,w))+T(1,v,w)
    assert J>0 and b>0 and c>0
    lower=(2*dx)*(2*da)*(mid-dr)/(16*A.pi()**2*6)*(J**2/(4*b*c))
    show('patch reduced amplitude and bound coefficient',J/(2*(b*c).sqrt()),lower)
    print('lower endpoint',float(lower.lower()))
    assert lower>A('6e-15')

from solve import *
def wave(U,q):
    def term(r,u):
        a,c,d,j,h=r
        y=(1-a/u).sqrt()
        L=y.atanh()
        k=(1+a/q).sqrt()
        f=2*L-2*k*(y/k).atanh()
        z=(1+a/q)*f-2*a/q*(L-y)
        return j*z+h*((1+a/q)*z-2*a/q*(L-y-y**3/3))
    return 4*q*(P*((1+q)/q).log()+sum(term(r,u) for r,u in zip(rows0,U)))
def pair(U,q):return wave(U,q)-wave(U,4*q)/4
def K(t,q):return 12*q*q/((t+q)*(t+4*q))
def loss(r,u,q,w,g,lam):
    a,c,d,j,h=r
    def cell(x,y,k):
        # Decreasing J/tT gives L lower at right endpoint.
        t=a+y
        v=y/t
        gain=w*((c+d*v)/(y*(j+h*v))-g)-t
        top=K(a+x,q)-lam*gain
        if top<0:return A(0)
        if k>0:
            m=(x+y)/2
            return cell(x,m,k-1)+cell(m,y,k-1)
        return (y-x)*(j+abs(h))*abs(top).upper()
    return cell(A(0),(u-a).upper(),16)
def tail(q):
    g=A('16.052')
    w=A('.25')
    # direct slack bound from LAW-0211. Approximate g by g+t/10^40
    # and drop omitted positive contribution with explicit error.
    U=profile(A('1e40'),g)
    for r in rows0:
        a,c,d,j,h=r;v=1-a/40
        assert (c+d*v)/((40-a)*(j+h*v))<g and j+abs(h)<20
    b,z,m=values(U)
    slack=z-g*b+10**6/A('1e40')
    out=4*P*q*((1+4*q)/(1+q)/4).log()*(-1)
    for a,c,d,j,h in rows0:
        if a<1:
            l=A('1e-15')
            t=(c+d)/(j*(g+3/w))
            assert l>a and t>l and h==0 and d<=0
            out+=4*q*j*(1-a/l)**2*((t+q)*(l+4*q)/((l+q)*(t+4*q))).log()
    return out-w*slack-B/20
# Explicit safe enclosure extracted from bracket.log and checked in replay.
wl=A('5.85179884'); wh=A('5.851798842')
gl=A('15.751020999'); gh=A('15.751021000')
ga,x=solve_g(wl);gb,y=solve_g(wh)
assert x<0<y and gl<ga<gb<gh
L=profile(wl,gh);H=profile(wh,gl)
roof=values(H)[2]
def crossing(U):
    l=A('.10');h=A('.12')
    for i in range(34):
        m=(h+l)/2
        v=pair(U,(MP*m)**2)-B/20
        if v>0:h=m
        elif v<0:l=m
        else:break
    assert pair(U,(MP*l)**2)<B/20<pair(U,(MP*h)**2)
    return l.union(h)
g=gh;w=wl
D=dual(w,g)
c=crossing(H)
d=crossing(L)
pr('crossing lower upper, feasible ratio lower upper',c,d,kc(D)/d,kc(roof)/c)
def gate(R,end,lam):
    q=lambda rho:(kc(rho)*MP/R)**2
    stop=q(end)
    S=sum(loss(r,u,stop,w,g,lam) for r,u in zip(rows0,L))
    a,b=[pair(L,q(m))-lam*(m-D)-S-B/20 for m in (D,end)]
    f=tail(stop)
    pr('ratio, residual loss, left right tail',R,S,a,b,f)
    return a>0 and b>0 and f>0
def split(R):
    q=lambda rho:(kc(rho)*MP/R)**2
    ok=True
    for start,end,lam in [(D,A('1.50'),A('.029')),(A('1.5'),A(2),A('.02'))]:
        S=sum(loss(r,u,q(end),w,g,lam) for r,u in zip(rows0,L))
        a,b=[pair(L,q(m))-lam*(m-D)-S-B/20 for m in (start,end)]
        f=tail(q(A(2)))
        pr('ratio start stop residual left right tail',R,start,end,S,a,b,f)
        ok=ok and a>0 and b>0 and f>0
    return ok
R=A('1.16905')
q=lambda rho:(kc(rho)*MP/R)**2
lam=A('.02');end=A(2)
S=sum(loss(r,u,q(end),w,g,lam) for r,u in zip(rows0,L))
a,b=[pair(L,q(m))-lam*(m-D)-S-B/20 for m in (A('1.5'),end)]
f=tail(q(A(2)))
pr('from 1.5 to 2 and above',S,a,b,f)
assert D>A('1.477') and a>0 and b>0 and f>0

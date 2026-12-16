from mpmath import mp as m
m.dps=72
p=m.mpf('.0086543123993')
r=1-2*p
fac=p/r
def state(e,f,n,initial=None):
    E=[e*(1-f),e*f]
    def eq(x,u,v):
        return (x-fac*(u**3+v**3-2),*[x-z*y**(2-n)/p-3*y+3*y*y for z,y in zip(E,(u,v))])
    if n==0 and max(E)>=3*p:return 'outside-near-vacuum-search'
    try:
        x,u,v=m.findroot(eq,initial or (e,1,1),tol=m.mpf('1e-61'),maxsteps=70)
    except (ValueError,ZeroDivisionError):return 'solver'
    Y=[u,v]
    if min(x,u,v)<=0:return 'nonpositive'
    P=[z*y**(2-n)/p for z,y in zip(E,Y)]
    J=[6*y-3-(2-n)*d/y for y,d in zip(Y,P)]
    B=[3*fac*y*y for y in Y]
    X=-n*sum(b*d/j for b,d,j in zip(B,P,J))/(1+sum(b/j for b,j in zip(B,J)))
    t=[(-n*d-X)/j for d,j in zip(P,J)]
    N=[y+l for y,l in zip(Y,t)]
    if min(N)<=0:return 'lapse'
    R=[(4*x+X+2*x*l/y)/(y*h) for l,y,h in zip(t,Y,N)]
    trace=[(4-n)*d/y**2+3*(1/h+3/y-4) for d,y,h in zip(P,Y,N)]
    hub=4*x+X
    res=list(eq(x,u,v))+[R[i]-trace[i] for i in range(2)]+[hub-p/r*sum(y**3+3*y*y*h-4 for y,h in zip(Y,N))]
    local=sum(z/y**n for z,y in zip(E,Y))
    eps=max(map(abs,res))
    assert eps < m.mpf('1e-30')
    C=[w*y*y/x for w,y in zip(R,Y)]
    return [x,u,v,*N,hub,*R,*C,local,eps]
def fmt(a):return ' '.join(m.nstr(q,11) for q in a)

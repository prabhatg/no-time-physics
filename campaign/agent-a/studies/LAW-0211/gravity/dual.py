from rates import *
def atoms(M):
    for u,p,r in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]:
        l=p-(62 if u==8 else 0)
        yield A(u),2*A(r),A(l-2*r)/3,A(5*r)/30,A(p-2*r)/30
    for m,r,n in visible:
        yield 4*m*m,n*2*r,-n*2*r/3,A(n)/6,A(0)
    yield 4*M*M,A(10),A(0),A(5)/6,A(0)
def integrate(a,c,d,j,h,u):
    y=(1-a/u).sqrt()
    f=y.atanh()
    r=u*y**3-3*a*(f-y)
    t=u*y**5-5*a*(f-y-y**3/3)
    return at0(a,u,c,d),j*r+h*t,j*independent(a,u,3)+h*independent(a,u,5)
def row(a,c,d,j,h,w,g):
    # r(t) = J/(tT) = (c+d beta²)/[(t-a)(j+h beta²)]
    def f(t):
        v=1-a/t
        return (g+t/w)*(t-a)*(j+h*v)-c-d*v
    l=a+A('1e-8');u=a+10
    assert f(l)<0<f(u)
    for i in range(80):
        t=(l+u)/2
        if f(t)>0:u=t
        elif f(t)<0:l=t
        else:break
    assert f(l)<0<f(u)
    z,b,m=integrate(a,c,d,j,h,l.union(u))
    return w*(z-g*b)-m
if __name__=='__main__':
    M,*_=inputs()
    for w in map(A,['.01','.1','1','2','4','8','16','32','64','128']):
        g=A('16.052')
        v=P/2+w*(Z-g*(B-P))-sum(row(*r,w,g) for r in atoms(M))
        pr('w, lower, causal',w,v,causal(v) if v>0 else A(0))

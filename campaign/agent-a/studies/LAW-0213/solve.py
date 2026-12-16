from model import *
M,G,J,*_=inputs()
rows0=[(a,c,d,j,h) for (a,u,c,d),(_,_,j,h) in zip(J,stressrows(5,M,G))]
def edge(r,w,g):
    a,c,d,j,h=r
    # Root in t-a. Newton only proposes a bracket.
    def fun(x):
        return (g+x/w+a/w)*x*(j*a+(j+h)*x)-c*a-(c+d)*x
    x=(c+d)/(g*(j+h))
    if c==0:x=d/(g*h)
    for _ in range(12):
        den=(g+(x+a)/w)*(j*a+2*(j+h)*x)+x*(j*a+(j+h)*x)/w-(c+d)
        x=(x-fun(x)/den).mid()
    l=x-A('1e-21');u=x+A('1e-21')
    assert l>0 and fun(l)<0<fun(u),(r,l,fun(l),fun(u))
    return a+l.union(u)
def terms(r,u):
    a,c,d,j,h=r
    y=(1-a/u).sqrt();v=y.atanh()-y
    b=j*(u*y**3-3*a*v)+h*(u*y**5-5*a*(v-y**3/3))
    s,t=primitive(a,u)
    return b,at0(a,u,c,d),j*s+h*t
def profile(w,g):
    return [edge(r,w,g) for r in rows0]
def values(U):
    b,z,v=map(sum,zip(*(terms(r,u) for r,u in zip(rows0,U))))
    return b+P-B,z-Z,v+P/2
def dual(w,g):
    b,z,v=values(profile(w,g))
    return v+w*(g*b-z)
def kc(v): return A('.0652038379215')*v.sqrt().sqrt()/MP
def solve_g(w):
    def f(g):return values(profile(w,g))[0]
    l=A('10');u=A('22')
    assert f(l)>0>f(u)
    for _ in range(51):
        m=(l+u)/2
        if f(m)>0:l=m
        else:u=m
    assert f(l)>0>f(u)
    g=l.union(u)
    return g,values(profile(w,l))[1].union(values(profile(w,u))[1])
if __name__=='__main__':
    for w,g in [(8,'16.052'),(6,'15.758314')]:
        v=dual(A(w),A(g))
        pr("reference w, g, lower, causal",A(w),A(g),v,kc(v))
    for w in map(A,[4,6,10]):
        pr('w,g,Z excess',w,*solve_g(w))

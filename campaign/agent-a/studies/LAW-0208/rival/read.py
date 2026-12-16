from fractions import Fraction as F
from math import prod
from flint import arb as A,acb as C,ctx
from guard import M
ctx.prec=168
def ar(x):return x if isinstance(x,A) else A(str(x))
def tick(v):return int((v*10**11).floor().unique_fmpz())
def out(label,*xs):print(label,*[x.str(10) for x in xs])
Q=[F(1,4),F(1),F(4),F(16)]
# Printed enclosures rounded out, include an extra allowance on every ratio.
ratio=[A(x,r) for x,r in zip(['1.9030256063956','4.452089925099','14.0555790076','51.216162865'],['1e-12','2e-12','4e-11','6e-10'])]
D=[ar(F(65,16))]+[r*ar(1/(q+F(1,4))+1/(16*(q+1))) for q,r in zip(Q,ratio)]
inv=M.inv()
mom=[sum(ar(inv[i,j])*u for j,u in enumerate(D)) for i in range(5)]
def weight(x):
    return prod(x+(1-x)*ar(q) for q in Q)
def radau(e):
    z=[v-e*u for u,v in zip(mom,mom[1:])]
    det=z[0]*z[2]-z[1]**2
    assert det>0
    b=(z[0]*z[3]-z[1]*z[2])/det
    c=(z[1]*z[3]-z[2]**2)/det
    dis=(b*b-4*c).sqrt()
    nodes=[(b-dis)/2,(b+dis)/2,e]
    assert 0<nodes[0]<nodes[1]<1 and (e<nodes[0] or nodes[1]<e)
    ans=[]
    for i,x in enumerate(nodes):
        y,z=nodes[i-2],nodes[i-1]
        u=(mom[2]-(y+z)*mom[1]+y*z*mom[0])/((x-y)*(x-z))
        assert u>0
        ans.append((x,u*weight(x)))
    for q,v in zip([F(0)]+Q,D):
        assert calc(ans,ar(q)).overlaps(v)
    return ans
def calc(w,q):return sum(x/(x+(1-x)*q)*u for x,u in w)
def width_factor(m):
    n=m*m
    def integrand(y,an):
        b=1-y*y
        if not b.real>0 or not (4-n*b).real>0:return C("nan")
        return 4*y*y/b/(4-n*b)**2
    d=C.integral(integrand,0,(ar(4)/5).sqrt(),abs_tol=1e-22,rel_tol=1e-22).real/A.pi()**2
    q=4*A.pi()/A('137.036')
    return (q/(2*A.pi()**2))**2/(64*A.pi()*m**3*d*(2-m))
def cost(w,m):
    # Evaluate monotone factors of the kernel separately at enclosing endpoints.
    n=m*m
    def triangle(t,u):
        def fun(v,an):
            p=(t-u)*(1-v)+n*v
            c=1-u*v*(1-v)
            h=(4*n*c-p*p).sqrt(analytic=an)
            def atan(z):return ((1+1j*z).log(analytic=an)-(1-1j*z).log(analytic=an))/(2j)
            return 2*(atan((2*n*v-p)/h)+atan(p/h))/h
        h=C.integral(fun,0,1,abs_tol=1e-20,rel_tol=1e-20)
        assert h.imag.contains(0) and h.real>0,(t,u,h)
        return h.real
    a=A(0)
    for x,l in w:
        if x==1:continue
        for y,k in w:
            if y==1:continue
            t=x/(1-x);u=y/(1-y)
            if t.sqrt()+u.sqrt()>m:continue
            assert t.sqrt()+u.sqrt()<m
            lam=(n-t-u)**2-4*t*u
            c=triangle(t.lower(),u.lower()).union(triangle(t.upper(),u.upper()))
            a+=l*t*k*u*c*c*lam.sqrt()**3
    return a*width_factor(m)
if __name__=='__main__':
    out("D",*D)
    out("moments",*mom)
    endpoint=radau(A(0))
    assert endpoint[0][0]>ar(".5") and all(w>0 for _,w in endpoint)
    out("zero limit two x",endpoint[0][0],endpoint[1][0])
    for e in [A(1),ar('0.001'),ar('0.999999')]:
        print('fixed x',e)
        w=radau(e)
        for x,u in w:
            if x==1:out('contact',u)
            else:out('t, static, residue',x/(1-x),u,u*x/(1-x))
        out('D(64) width/gap',calc(w,A(64)),cost(w,A('1.99')))

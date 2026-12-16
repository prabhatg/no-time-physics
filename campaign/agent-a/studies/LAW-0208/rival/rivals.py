from lp import *
def audit(e,v):
    # Orthogonality of (x-e)(x-v)(x²-bx+c) against 1,x
    z=[mm[i+2]-(e+v)*mm[i+1]+e*v*mm[i] for i in range(4)]
    det=z[0]*z[2]-z[1]**2
    b=(z[0]*z[3]-z[1]*z[2])/det
    c=(z[1]*z[3]-z[2]**2)/det
    d=(b*b-4*c).sqrt()
    pts=[e,(b-d)/2,(b+d)/2,v]
    assert 0<pts[0]<pts[1]<pts[2]<pts[3]<=1
    results=[]
    for i,x0 in enumerate(pts):
        a,b,c=pts[:i]+pts[i+1:]
        m=(mm[3]-(a+b+c)*mm[2]+(a*b+b*c+c*a)*mm[1]-a*b*c*mm[0])/((x0-a)*(x0-b)*(x0-c))
        assert m>0,m
        u=m*x0*weight(x0)
        results.append((x0,u))
        out("node x, static weight",x0,u)
    assert sum(u*(1-x0)/x0 for x0,u in results).overlaps(slope)
    for q,w in zip([F(0)]+Q,D):
        assert calc(results,ar(q)).overlaps(w)
    out("slope D64 and width",calc(results,ar(64)),cost(results,A("1.99")))
audit(ar(".0001"),A(1))
audit(ar(".0018"),ar(".99999"))

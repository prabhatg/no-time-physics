import bounds as b
from bounds import F,s,t,part
def fields(R,w,spacing,j,finite):
 def band(m):
    if not finite:return F(1)
    return (F(1) if m else F('0.99987')).union(F('1.00015') if m else F(1))
 for r in [R,R+spacing,R+2*spacing]:
    f=part(r,w,0)*band(0)
    if j==1:f+=band(1)*(t*part(r,w,s)+s*part(r,w,t))/(t-s)
    if j==-1:
        a,c=(s-w*w).sqrt(),(t-w*w).sqrt()
        z=a*r
        d=(t-s)*r/(a+c)
        def h(x):return -(-x).expm1()/x
        H=h(d.lower()).union(h(d.upper()))
        x=w*r
        def P(z):return F(4)/3*(z*z+3*z+3)-2*x*x*(1+z)+x**4
        D=F(4)/3*(2*z+d+3)-2*x*x-H*P(z+d)
        Fp=F(0).union(F('0.00002001')) if finite else 0
        f+=(-z).exp()*(band(1)*(s*r/(a+c)*D-P(z))+s*Fp*(-d).exp()*P(z+d))/r**5
    yield f
# The off-diagonal reference entry is the local transfer between neighboring
# stations (no other off-diagonal term). Check departure from equal baselines.
def run():
 for j in [0,1]:
    a=F(1,'0.00002')
    w=F(5)/2*F(1,'0.00004')
    def leg(d):return next(fields(d,w,F(1),j,True))
    # Direct interval at two independent distances (overbounds even frequency differences).
    print('reference ratio change, raw',j,abs(leg(a)/leg(a)-1))
    # Bound log derivative of each mode via the derivative of P exp(-z)/r^5
    def derivative(d,m):
        x=w*d
        z=d*(m-w*w).sqrt() if m else b.C(0,-x)
        c=F(4)/3 if m else F(1)
        P=c*(z*z+3*z+3)-2*x*x*(1+z)+x**4
        D=c*(2*z*z+3*z)-2*x*x*(2+3*z)+4*x**4
        return (D-(5+z)*P)*(-z).exp()/d**6
    der=derivative(a,0)*F(1,'0.00013')
    if j:der+=F(1,'0.00015')*(t*derivative(a,s)+s*derivative(a,t))/(t-s)
    err=abs(der)*F('.00004')/abs(leg(a))
    print('neighbor ratio deviation',j,err)
    assert err<F('.0005')
 import one
 def ref(j):
    u,v,z=fields(F(1),F(5)/2*F(1,'0.00004'),F(1,'0.00002'),j,True)
    return v/u,z/u*b.C(F(1,'.0005'),F(0,'.0005'))
 one.ref=ref
 def model(R,w,d,j):
    u,v,z=fields(R,w,F(1,'0.001'),j,True)
    return u,v,z*b.C(F(1,'.0005'),F(0,'.0005'))
 # rival gets the same bound on reference mismatch, independent of offsets
 one.fields=model
 for truth in [1,-1]:
    for j in [1,-1,0]:
        for lo,hi in ([(.25,.953125),(1.046875,8)] if j==truth else [(.25,8)]):
            ok,n=one.cert(truth,j,lo,hi)
            print('truth test range excluded boxes',truth,j,lo,hi,ok,n)
run()

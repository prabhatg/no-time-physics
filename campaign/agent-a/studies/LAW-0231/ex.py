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
def run(fin):
 def ref(j):
    u,v,z=fields(F(1),F(5)/2*F(1,'0.00004'),F(1,'0.00002'),j,fin)
    return v/u,z/u
 b.ref=ref
 # Independent spacings. Enclose EACH possible offset over the full band.
 # Do not subdivide the spacing dimension as that would enforce correlations.
 b.fields=lambda R,w,d,j:fields(R,w,F(1,'0.001'),j,fin)
 for truth in [1,-1]:
    print('targets',truth,fin,*ref(truth))
    for j in [1,-1,0]:
        for lo,hi in ([(.25,.953125),(1.046875,8)] if j==truth else [(.25,8)]):
            ok,n=b.cert(truth,j,lo,hi)
            print('truth test range excluded boxes',truth,j,lo,hi,ok,n)
for fin in [False,True]:run(fin)

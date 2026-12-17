import bounds as b
from bounds import F,s,t,part
def fields(R,w,spacing,j):
 for r in [R,R+spacing,R+2*spacing]:
    f=part(r,w,0)
    if j==1:f+=(t*part(r,w,s)+s*part(r,w,t))/(t-s)
    if j==-1:
        a,c=(s-w*w).sqrt(),(t-w*w).sqrt()
        z=a*r
        d=(t-s)*r/(a+c)
        def h(x):return -(-x).expm1()/x
        H=h(d.lower()).union(h(d.upper()))
        x=w*r
        def P(z):return F(4)/3*(z*z+3*z+3)-2*x*x*(1+z)+x**4
        D=F(4)/3*(2*z+d+3)-2*x*x-H*P(z+d)
        f+=(-z).exp()*(s*r/(a+c)*D-P(z))/r**5
    yield f
b.fields=fields
for truth in [1,-1]:
 for j in [1,-1,0]:
    for lo,hi in ([(.25,.953125),(1.046875,8)] if j==truth else [(.25,8)]):
        ok,n=b.cert(truth,j,lo,hi)
        print('truth test range excluded boxes',truth,j,lo,hi,ok,n)
        assert ok

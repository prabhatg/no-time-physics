from flint import arb as A,ctx
from predict import quant
ctx.prec=112
third=A(1)/3
edge=A(2).log()/2
def weight(x):
    z=(-2*x).exp()
    return z.min(1-z).beta_lower(third,third,regularized=True)**3
# monotone on either side. Endpoint ranges include the cusp.
def mesh(a,b,n):
    h=(b-a)/n
    f=weight(a)
    for i in range(n):
        x=a+h*i
        g=weight(x+h)
        yield x,h,f.union(g)*h
        f=g
cells=list(mesh(A(0),edge,8192))+list(mesh(edge,A(14),32768))
# I_total>=1 (beta integral); beta_z <= 6 z^(1/3) when z<=1/2
tail=A(0).union(108*A(-28).exp())
Z=sum(v for x,h,v in cells)+tail
def cdf(o,tau):
    l=A(o)*3401/(3400*(1-A(o)))
    c=52/(3*tau*l.sqrt())
    total=A(0)
    for x,h,v in cells:
        y=c*x;d=c*h
        total+=v*((1+y)*(-y).exp()).union((1+y+d)*(-y-d).exp())
    return (total+tail)/Z
base=A(3)/2
print('case median+-0.0008 and certified window intervals')
for name,t in [('central',base),('early',A(1)),('late',A(7)/4),('electron.8',base*25/16),('electron1.2',base*25/36),('proton10',A(30)/23),('proton100',A(300)/203)]:
    mid='%.7f'%quant(float(t),.5)
    margin=A('.0008')
    assert cdf(A(mid)-margin,t)<.5<cdf(A(mid)+margin,t)
    p=cdf('.75',t)-cdf('.65',t)
    assert p.rad()<.001
    print(name,mid,"%.7f ± %.7f"%(float(p.mid()),float(p.rad())+1e-7))

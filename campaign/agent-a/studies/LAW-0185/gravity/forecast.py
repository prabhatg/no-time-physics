"""Large-count finite bias, extending the flat and curved kernels to infinity."""
from flint import arb as A,ctx
from math import pi
from estimate import exact
ctx.prec=164
def bias(n,j):
    x=A(n); L=x.log()+A.const_euler(); p=A.pi().sqrt()
    if j==0: return L/(p*x.sqrt())+1/(2*x)
    c=(3*p/(8*x.sqrt()))*(A(158)/3+18*(x.log()-A('2.5').digamma()))
    z=A('7.2')*L-A('34.2')+c+16/(5*x)+15*p/(16*x*x.sqrt())
    return 4*z/(3*p*x.sqrt())
def tail(n):
    x=A(n)
    return 4*x*x*100*(-x).exp()/((x-A('2.5'))*3*A.pi().sqrt()*x.sqrt())
assert tail(100)<A('1e-36')
assert A(512).log()+A.const_euler()>A('6.75')
for j,name in enumerate(['joint','curvature']):
    print(name)
    for n in [128,512,2048,4096,65536,1048576]:
        b=bias(n,j)
        print(n,'%.10g'%float(b))
        if n<=2048:assert abs(1-float(b)-exact(4,n,1,'poisson')[j]/(4*pi))<1e-9
    l,h=512,10**9
    while h-l>1:
        m=(l+h)//2
        if bias(m,j)>A('.1'):l=m
        else:h=m
    assert bias(l,j)-tail(l)>A('.1') and bias(h,j)+tail(h)<A('.1')
    print('crossing',l,'%.13g'%float(bias(l,j)),h,'%.13g'%float(bias(h,j)))
print('induced G over unit BDG G')
for w in [1,4,-2,2,76]:
    print(w,'%.12g'%(24*pi/w))

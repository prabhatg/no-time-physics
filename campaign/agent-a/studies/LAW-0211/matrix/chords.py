import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from score import X,A,C,W,m,pr
from itertools import combinations
qs=['.25','1','4','16','64','256','inf']
def readings(v):
    if v=='inf':return m,1/W
    q=A(v)
    x=X(q)
    return q*x,x/(1-C*q*x)
def compare(i,j,k,bias):
    x,l=readings(i)
    y,r=readings(j)
    z,t=readings(k)
    assert l>r>t
    x=x*(1+bias)
    y=y*(1-bias)
    z=z*(1+bias)
    if not x<y<z:return A(0)
    h=((z-y)*l+(y-x)*t)/(z-x)
    return (r-h)/(r+h)
for i,j,k in combinations(qs,3):
    pr(i+' '+j+' '+k,compare(i,j,k,A(0)),compare(i,j,k,A('.01')))
pr('exploratory high Q triple 64 256 1024',compare('64','256','1024',A(0)),
   compare('64','256','1024',A('0.00001')))

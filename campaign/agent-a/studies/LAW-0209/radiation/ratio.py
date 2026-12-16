from hard import *
r=((1+alpha*kkv()/pi)/(1+alpha*(pi**2/4-5)/pi)).sqrt()
p=r/(1+r)
def err(n):
    term=A(2*n).lgamma()-A(n+1).lgamma()-A(n).lgamma()+n*p.log()+(n-1)*(1-p).log()
    term=term.exp()
    y=term
    for j in range(n,min(2*n-1,n+4500)):
        term*=r*(2*n-1-j)/(j+1)
        y+=term
    return y+A(0,term*r/(1-r))
l=1;h=500000
while h-l>1:
    k=(l+h)//2
    if err(k)<A('.01'):h=k
    else:
        assert err(k)>A('.01')
        l=k
assert err(h)<A('.01')<err(l)
pr('sum-ratio threshold, minimum pairs, error below and at n',1-p,A(h),err(l),err(h))

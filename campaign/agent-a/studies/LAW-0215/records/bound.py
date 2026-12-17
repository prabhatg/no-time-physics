from flint import arb as A,ctx
ctx.prec=180
def mean(x):
    return 3*(A.pi()*x).sqrt()*(1-1/(2*x))*x.sqrt().erf()+3*((-x).exp()-A.const_euler()-x.log()+(-x).ei())
for i in [256,4096,65536]:
    x=A(i);w=mean(x);a=3*(A.pi()*x).sqrt()
    print(i,*(t.str(12) for t in (w,a,w/a-1)))
    assert w<a*A('.99')
# K count lower. Rim word m expected change under insertion at x,y.
# x<=.5/sqrt(lam), y>=.8 and lam>=100
y=A(4)/5;dx=A(1)/2
d=y-dx/10
lo=(-dx**2).exp()-3*(1-y)**2/(y*d)
count=12*(1-y)*dx*d*d
assert lo>0 and count*lo*lo>A('.2')
print('K, change, Var(M), Fano lower coefficients',*[t.str(12) for t in (count,lo,count*lo*lo,count*lo*lo/(3*A.pi().sqrt()))])
# Finer disjoint strips (x sqrt(lam) by y), Bessel projections.
def grid(n):
    Y=A(0)
    for i in range(3*n//5,n):
        y=A(i)/n
        for j in range(2*n):
            s=A(j+1)/n
            d=y-s/10
            assert d>0
            # factor void at insertion out of both terms via x' integral
            loss=3*(1-y)**2/(d*y)
            if loss>=1:continue
            a=(-(s*(y+1/A(n)))**2).exp()*(1-loss)
            Y+=12*d*d*a*a/n**2
    return Y
if __name__=='__main__':
    for n in (10,40,100):
        y=grid(n)
        print('grid',n,'var, Fano',y.str(12),(y/(3*A.pi().sqrt())).str(12))
    assert y>A('1.259')
    upper=3*A.pi().sqrt()+432*(A.pi()/2).sqrt()
    assert upper<547
    print('upper coefficient',upper.str(12))

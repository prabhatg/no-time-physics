from flint import arb as A,ctx
ctx.prec=190
from check import f,invert,angle,show
print('three-marker test. angles in pi/12, exponent, radius relative error, first angle absolute error, gates')
for j,k in [(4,12),(6,15),(1,2),(6,12),(0,4)]:
    if not j:
        print('coincident first markers, circumradius indeterminate')
        continue
    for n in (6,9,12):
        e=(A(300).log()/10**n).sqrt()
        def side(steps):
            x=(A.pi()*steps/24).sin()
            p=f(x/(1+x*x).sqrt())
            lo=invert(p+e);hi=invert(p-e)
            if hi is None:return None
            return lo.union(hi)
        a,b,c=(side(i) for i in [j,k,k-j])
        if any(t is None for t in [a,b,c]):
            print(j,k,n,'unresolved')
            continue
        g=(a+b+c)*(b+c-a)*(a+c-b)*(a+b-c)
        if not g>0:
            print(j,k,n,'unresolved')
            continue
        m=2*a*b*c/g.sqrt()
        assert m.contains(1)
        err=abs(m-1).upper()
        theta=A.pi()*j/12
        e2=max(theta-angle((a/m).lower()),angle((a/m).upper())-theta)
        show(j,k,n,err,e2,err<A('.01'),e2<A('.01'))

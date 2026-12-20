"""Arb probability bounds, exact branch intervals from LAW-0349."""
from flint import arb as R,ctx
ctx.prec=256
from fractions import Fraction as F
def coeff(n):
    # Running means with slope (j+1)(j+2)/((j+4)(j+5))
    a=b=F(0)
    for j in range(n):
        b+=F(1,j+2)
        a+=F(j+1,(j+4)*(j+5))
        yield 8*a/(j+4),8*b/(j+4)
branches=[('.014589448741','.014589448743'),('.153369014728','.153369014730')]
def enclose(k,A):
    def f(t):return 2*(-(1-t).log()-t)-k*k*A
    lo=R(0);hi=R('.4')
    assert f(lo)<0 and f(hi)>0
    for _ in range(120):
        m=(lo+hi)/2
        if f(m)<0:lo=m
        elif f(m)>0:hi=m
        else:break
    z=lo.union(hi)
    a=b=R(0)
    for u,v in reversed(list(coeff(80))):
        assert 0<u<v<=4
        a=a*z+R(u.numerator)/u.denominator
        b=b*z+R(v.numerator)/v.denominator
    tail=R(0,4*R('.4')**80/R('.6'))
    return z,(a+tail)/(b+tail)
if __name__=='__main__':
    for A in ['.01','2.25','5.76']:
        vals=[]
        for a,b in branches:
            k=R(a).union(R(b))
            z,p=enclose(k,R(A));vals.append(p)
            print(A,'z',z.str(13),'P',p.str(13),'Htau',(2*z.sqrt().atanh()).str(13))
        assert vals[1]>vals[0]
    gap=vals[1]-vals[0]
    print('gap',gap.str(13),'matching Hoeffding n=141558',(-70779*gap**2/2).exp().str(8))

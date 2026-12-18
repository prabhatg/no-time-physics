"""Two spatial sites, one internal layer, determinant interaction only.
Exact arithmetic follows two.md. No many-body matrices stored.
"""
from fractions import Fraction as F
from math import comb
M=32
a=F(2,2**(M//2))
b=sum(F(comb(M,j)*3**(M-j),max(j,1)*4**M) for j in range(M+1))
c=2*(b+F(2*M,2**(M-1)))
def half(r):
    return 4*sum(F(comb(M-r,j-r)*2**(M-j),j*4**M)
                 for j in range(max(1,r),M+1) if j%2==0)
L=[half(r)+half(M-r) for r in range(M+1)]
assert L==L[::-1]
assert all(L[j]>L[j+1] for j in range(M//2))
print('a, b, crude and joint form coefficients',*(format(float(y),'.12g') for y in (a,b,4*b,c)))
print('largest leakage by sector',*(format(float(y),'.12g') for y in L[:3]))
def bracket(x):
    k=(x*10**12).__floor__()
    return (k,k+1)
def run(u,d,lo):
    m=1-u*d
    h=1+u*d
    assert m>0
    def trial(j,alpha=0):
        y=u*u*L[j]/h
        return -(u*alpha+y)/(1+y/h)
    ground_low=-u*a-u*u*L[0]/m
    ground_up=trial(0,a)
    e1low=-u*u*L[1]/m
    e1up=trial(1)
    neutral2=u*a-u*u*L[0]/m
    low=min(e1low,neutral2)
    delta=low-ground_up
    assert delta>F(lo)
    print('u',u,'joint',d==c,'scaled by 10^12, E0 lower upper, E1 lower upper, guaranteed gap',
          bracket(ground_low)[0],bracket(ground_up)[1],bracket(low)[0],bracket(e1up)[1],bracket(delta)[0])
    if u==1 and d==c:
        next_lower=min(neutral2,-u*u*L[2]/m)
        assert next_lower>e1up and e1up<0
        assert delta>F('0.00003758') and e1up-ground_low<F('0.00005383')
        print('higher sector lower, first line upper scaled by 10^12',bracket(next_lower)[0],bracket(e1up-ground_low)[1])
        # sqrt leakage bounds
        eps0=F(63,10000)
        eps1=F(35,10000)
        assert (eps0*m)**2>=u*u*L[0] and (eps1*m)**2>=u*u*L[1]
        assert 2*F('0.7071067')**2<1
        amp=(1-eps0**2-eps1**2)*F('0.7071067')-eps0*eps1
        assert amp>0 and amp**2>F('0.4999')
        print('addition weight lower scaled by 10^12',bracket(amp**2)[0])
    return low+u*a
run(F(1,4),4*b,'0.000007')
assert run(F(1),4*b,'0.000027')>F('0.0000143')
run(F(1),c,'0.00003758')
run(F(7,5),c,'0.00004838')

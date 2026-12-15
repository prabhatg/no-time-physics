"""Independent ceiling powers on a fixed mesh. No evaluation of tail probabilities in binary64."""
from fractions import Fraction as Q
s=10**60
def upperPower(q,n):
    def ceil(x,y):return (x+y-1)//y
    x=ceil(q.numerator*s,q.denominator)
    y=s
    while n:
        if n%2:y=ceil(y*x,s)
        n//=2
        x=ceil(x**2,s)
    return Q(y,s)
a=Q(3,5120)
p=(Q(4,5)*a)**2
r=(Q(4,5)*138*a**2)**2
assert 138*a<Q(9,100)
num=2*sum(n*(n-1) for n in (128,256,512,1024))
err=num*(2**15*upperPower(1-p/2,3*10**8)+upperPower(1+7*r,3*10**8)/8**16)
assert err<Q(443,10**6)
print('independent fixed-point bound, family error below 443 ppm')

"""Generate witness lags. Floating search only proposes candidates."""
import csv,math
from fractions import Fraction as Q
J=65000
s=10**32
def constants(d):
    # q=3d²/(3d²+2); p_j central lazy probabilities. Positive recurrence
    # in p_j and p_j-p_(j-1)/3.
    b=f=z=0
    p=g=p0=g0=s
    q=3*d*d
    v=q+2
    r=q*s//v
    for j in range(J+1):
        # upper central probabilities
        z+=p**4
        f+=p**4*(s-r)
        assert 0<p0<=p
        b+=p0**4*(j+1)*r
        r=r*q//v
        g=(p+3*j*g+3*j+2)//(3*j+3)
        p=g+(p+2)//3
        g0=(p0+3*j*g0)//(3*j+3)
        p0=g0+p0//3
    Z=Q(2,3)*(Q(z,s**4)+Q(1,4*J))
    F=Q(2*d*d,3)*(Q(f,s**5)+Q(1,4*J))
    B=Q(4*d*d,3*v)*Q(b,s**5)
    return [math.ceil(1000*Z),math.ceil(1000*F),math.floor(1000*B)]
with open('data.csv','w') as fh:
    writer=csv.writer(fh,lineterminator='\n')
    writer.writerow(['d','D0hi','Fhi','Blo','N','k20','left100','right100','lag'])
    for d in (10,20,40,80):
        C=constants(d)
        D,F,B=[i/1000 for i in C]
        print(d,C)
        v=F/d**2
        M=2*math.asinh(1/d)
        for n in (1,2,4,8):
            for num in (38,40,45):
                k=num/20
                for j in range(50,200):
                    mu=M*j/100
                    def score(t):
                        e=1/(27*3.14*t**4)
                        c=n/d**4*((D*(F-B)+n*v*F)*v+4*F/(27*3.14*((t+1)//2)**4)+v*v*F)
                        return (e+c)*math.exp(k*mu*t)
                    t=min(range(1,math.ceil(5/(k*mu))+2),key=score)
                    writer.writerow([d,*C,n,num,j,j+1,t])

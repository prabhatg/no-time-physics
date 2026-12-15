"""Polynomial diamond integrals. Length set by the full proper diameter."""
from fractions import Fraction as F
from math import comb, factorial
def moment(d,j,l=0): # normalized E[(t^2-r^2)^j r^(2l)]
    # v=t+r and u/v beta(1,d-1) independent. v ~ Beta(d,1)
    return F(d*(d-1)*factorial(j)*factorial(d-2+2*l),
             (d+2*j+2*l)*4**l*factorial(j+d-1+2*l))
def base(d):
    r=F(d,4*(d+1)*(d+2))
    ct=F(1,2*(d+1)*(d+2))
    ordered=r*moment(d,d//2+1)+(ct+r+F(1,4))*moment(d,d//2,1)/(d-1)
    return (r-ordered)/2
def coeff(d):
    c=base(d)
    A=3*moment(d,d+2)
    B=2*moment(d,d+1,1) if d==4 else 0
    return c,A,B
if __name__=='__main__':
    for d in [2,4]:
        c,A,B=coeff(d)
        print('d',d,'plain, stem invariant, stem boost',c,A,B)
        print('probability given 2,3',1-2*moment(d,d//2),3*moment(d,d)*(1-2*moment(d,d//2)))
        if B:
            print('plain and stem inverse (conditional means)',(A+B+B)/B/c,-1/B/c)

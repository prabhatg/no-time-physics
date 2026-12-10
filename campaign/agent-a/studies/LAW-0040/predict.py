"""Pre-score predictions. No evaluator imports. Coefficients count magnetic weights."""
from fractions import Fraction as Q
from math import comb
from itertools import product
import csv

commission = dict(ideal=Q(1,4), bare=Q(1,4), wide=Q(1,4), half=Q(1,8),
                  swap=Q(0), undo=Q(1,4))

def weight(n,k,M):
    # Coefficient of x^(n+k/2+M) in (1-x^3)^n (1-x)^(-n) (1+x)^k
    if k%2:
        return 0
    v=0
    for j,l in product(range(n+1),range(k+1)):
        a=n+k//2+M-3*j-l
        if a>=0:
            v+=(-1)**j*comb(n,j)*comb(k,l)*comb(n-1+a,n-1)
    return v

def forecast(d,n,k,s):
    D=3**n*2**k
    if d=='bare':
        return 1,Q(weight(n,k,0)-weight(n,k,1),D),0
    arrive=Q((2*n+1)*(k+1),D)
    h=Q(int(2*n==k),D)
    if d=='wide' and k%2==0 and abs(2*n-k)<=2:
        h+=Q(3,D)
    slope=Q((k+1)*(2*n+2==k)-(k-1)*(2*n==k),2*k*D)
    return arrive,h+(1-4*s)*slope, -4*slope if d in ('half','swap') else 0

if __name__=='__main__':
    with open('forecast.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('design n k pair_singlet arrived hit dhit_ds'.split())
        for d,n,k in product(commission,range(1,5),range(1,9)):
            s=commission[d]
            w.writerow([d,n,k,s,*forecast(d,n,k,s)])

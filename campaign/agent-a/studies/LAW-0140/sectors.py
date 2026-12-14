"""Charge-block evaluator and static input generator. No random trials."""
from fractions import Fraction as Q
from math import isqrt
import csv
def channels(n,t):
    # In a block with unit radial mass, displacement is (n+1)/sqrt(n(n+1)).
    # Channel vector [1,dy²] for vector and hyper null gradients.
    r=n+1
    y=[n]+[-1]*n
    norm=sum(a*a for a in y)
    assert sum(y)==0 and norm==n*r
    # long W and eight 37 hyper sectors
    a=Q(10,3)+8*Q(1,3)
    b=c=Q()
    for i in range(1,r):
        for image in (-1,1):
            dq2=Q((y[0]-y[i])**2,norm)
            dx=1-image*0
            m2=dx*dx+t*dq2
            term=4/(m2*m2)
            a+=term*dx**4
            b+=term*dx**2*dq2
            c+=term*dq2**2
    return a,b,c
with open('photons.csv','w') as f,open('truth.csv','w') as g:
    inp=csv.writer(f,lineterminator='\n')
    out=csv.writer(g,lineterminator='\n')
    inp.writerow(['sector','t','A'])
    out.writerow('N sector t A B C'.split())
    for n in (1,2,4,16,64):
        k=Q(n+1,n)
        m=10000
        below=Q((n*(isqrt(4*m*m*n*n//3)-m*n))//(n*(n+1)),m)
        assert 3*(1+k*below)**2<4<3*(1+k*(below+Q(1,m)))**2
        for name,t in [('small',Q(1,32)),('large',Q(1,2)),('edge',below),('bound',Q(1,32*n))]:
            key=str(n)+'_'+name
            for j in (range(65) if name!='bound' else (0,64)):
                u=t*j/64
                a,b,c=channels(n,u)
                assert a==6+8*n/(1+k*u)**2 and b==8*(n+1)/(1+k*u)**2
                assert a+2*u*b+u*u*c==8*n+6 and a*c>=b*b
                inp.writerow([key,u,a])
            out.writerow([n,key,t,a,b,c])
        print('N',n,'short blocks',2*n,'edge bracket',below,below+Q(1,m))

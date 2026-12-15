from returns import box,prob,sums
from fractions import Fraction as F
from math import factorial
import csv
# exp(1.9) upper by Taylor plus geometric tail
x=F(19,10)
a=sum(x**j/factorial(j) for j in range(16))+x**16/factorial(16)/(1-x/17)
assert a*F(149,1000)<1
def calculate(d,t,N):
    m=F(1,d)
    dl,D,al,ah,bl,bh=box(d,0)
    f=(D-al)*d*d
    Dt=box(d,t)[1];At=box(d,t)[3]
    Dh=box(d,(t+1)//2)[1]
    # conservative upper bound tau <= m^4
    v=m*m*f
    C=D+N*v
    exchange=At**2+m**2*(2*C+D)*Dt**2
    diag=N*m**4*((D*(f-bl)+N*v*f)*v+4*f*Dh**2+v*v*f)
    # half weight throughout specified annulus or ball; 1/g >= B0
    K=2*m-m**3/3
    req=15*bl**2*K**4*F(149,1000)/(6*F(22,7)**2*2*x)
    return (f,exchange,diag,req,(exchange+diag)/req,(exchange+diag)/req*F(8,7))
if __name__=='__main__':
    with open('bounds.csv','w') as f,open('rational.txt','w') as g:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('d t N F_hi exchange_hi diag_hi half_floor_ball upper_ratio_ball upper_ratio_shell'.split())
        for d in (10,20,40,80):
            t=d//2
            for N in (1,2,4,8):
                y=calculate(d,t,N)
                w.writerow([d,t,N]+['%.10g'%float(l) for l in y])
                q,s=y[-2:]
                print(d,N,q,s,file=g)
                print(d,N,'upper/half ball %.7f shell %.7f'%(q,s),'exclusions',q<1,s<1)
            prob.cache_clear();sums.cache_clear();box.cache_clear()

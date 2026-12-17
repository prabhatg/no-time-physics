from math import comb,factorial,log,sin,sqrt
import z3 as z
from collections import Counter
out=Counter()
def check(label,prop,expect=z.unsat):
    s=z.Solver()
    s.add(prop)
    q=s.check()
    print(label,q)
    assert q==expect
    out[str(q)]+=1
a,b,c,d,e,m,x,y,k,u=z.Reals("a b c d e m x y k u")
check("line",4*(a*c+b*d)!=(a+c)**2+(b+d)**2-(a-c)**2-(b-d)**2)
check("variance",z.And(x>=0,y>=0,k>=0,x+y>=k,x+y-k<0))
check("replica",(x+a)**2-y-a*a!=x*x-y+2*x*a)
check("drift",(2*e+a)**2-(2*m+b)**2-4*(e*e-m*m)!=4*(e*a-m*b)+a*a-b*b)
check("offset",z.And(e>m,a>0,(2*e+a)**2-(2*m+a)**2<=4*(e*e-m*m)))
check("dispersive false positive",z.And(e==4,m==2,a==5,b==7,(2*e+a)**2-(2*m+b)**2==4*(e*e-m*m)),z.sat)
check("factorized unequal photon",z.And(k>0,m>0,e>m,e**2-m**2==2*k*k,(2*e)**2-(2*m)**2==8*k*k),z.sat)
check("even paths",((a+b)+(a-b))**2!=4*a*a)
check("flat split",z.And(x>290*u,u>0,z.Or(x-290*u<=0,x-2*u>=x-u,x-u>=x)))
slopes=range(-17,18)
weight=lambda n:comb(34,n+17)
for t in range(17):
    terms=[]
    for p in (t,16-t):
        for j in range(p+1):
            s=z.Sum([z.IntVal((-1)**(n%2)*weight(n)*comb(p,j)*(-1-n*n)**j) for n in slopes])
            terms.append(s!=0)
    check('periodic t='+str(t),z.Or(terms))
check('next',z.Sum([z.IntVal((-1)**(n%2)*weight(n)*(-1-n*n)**17) for n in slopes])!=factorial(34))
check('linearization ratio',z.And(m>0,x>0,a==2*m*x,b==4*m*x,z.Or(b!=2*a,a<=0)))
print(dict(out))
M=log(2)
print("k c_slow c_fast normalizedEdgeWeightSlow normalizedEdgeWeightFast")
for p in [.5,.1,.02,.004,.0008]:
    q=4*sin(p/2)**2
    h=.5*q/(2*M+291*q)
    v=[sqrt((-log(.5-j*h))**2-M*M)/p for j in [1,2]]
    print('%.6g %.9g %.9g %.9g %.9g'%(p,*v,weight(0)/2**33,2*weight(1)/2**33))

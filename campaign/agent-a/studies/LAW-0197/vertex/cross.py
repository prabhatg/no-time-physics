"""Direct four-axis enumeration before the analytic spectator reduction."""
from flint import arb as A,acb as C,ctx
from itertools import combinations,permutations,product
ctx.prec=160
I=C(0,1)
def ray(W,q):
    a=2*A.pi()/W
    B=(2+(a*q).cos())/3
    E=((a.cosh()+2)/B-2).acosh()
    return a*q,E,B
def insert(p,r):
    total=[C(0),C(0)]
    for k in range(1,5):
        for sub in combinations(range(4),k):
            b=c=C(0)
            d=[C(0),C(0)]
            f=[C(0),C(0)]
            N=0
            for order in permutations(sub):
                for sig in product((1,-1),repeat=k):
                    X=Y=0
                    phase=[C(0),C(0)]
                    for j,t in zip(order,sig):
                        if j<2:
                            phase[j]=t*(I*(Y-X+t*(r[j]-p[j])/4)).exp()
                        X+=t*p[j]/2
                        Y+=t*r[j]/2
                    a=(I*X).exp();h=(-I*Y).exp()
                    b+=a;c+=h
                    for j in (0,1):
                        d[j]+=I*phase[j]*a
                        f[j]-=I*phase[j]*h
                    N+=1
            for j in (0,1):
                total[j]-=3*2**k*(b*f[j]+c*d[j])/(162*N*N)
    return total
def tick(x):
    assert x.imag.abs_upper()<A('1e-30')
    y=(x.real*10**18+A(1)/2).floor().unique_fmpz()
    assert y is not None
    return str(y)
print('W,p,r,s,t,Jfine,rhofine')
for W in (8,16):
    for k,l in ((0,1),(0,2),(1,2),(1,3),(-1,1),(1,1),(2,2)):
        p,E,B=ray(W,k)
        r,F,D=ray(W,l)
        norm=(B*D*E.sinh()*F.sinh()).sqrt()
        for s,t in product((1,-1),repeat=2):
            h,j=insert([p,I*s*E,0,0],[r,I*t*F,0,0])
            print(W,k,l,s,t,tick(h/norm),tick(j/(I*norm)),sep=',')

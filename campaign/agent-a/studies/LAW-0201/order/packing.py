from flint import arb as A,ctx
from itertools import combinations_with_replacement,product
ctx.prec=110
for W in [16,32,64]:
 n=2*W
 a=A.pi()*2/W
 f=[(2*(A.pi()*i/(2*n)).sin()/a)**2 for i in range(n+1)]
 c=[(A.pi()*i/n).cos() for i in range(n+1)]
 b=[2*t*t-1 for t in c]
 g=[1 if i in (0,n) else 2 for i in range(n+1)]
 for m in [100,150,199]:
    mass=(A(m)/100)**2
    sums=[A(0)]*5
    for i,j,k in combinations_with_replacement(range(n+1),3):
        z=(1 if i==k else 3 if i==j or j==k else 6)*g[i]*g[j]*g[k]
        x,y,t=c[i],c[j],c[k]
        w=z/(mass+f[i]+f[j]+f[k]).sqrt()
        coef=[1,(x+y+t)/3,(x*y+y*t+t*x)/3,x*y*t,(b[i]+b[j]+b[k])/3]
        for h,v in enumerate(coef):sums[h]+=w*v
    print(W,m,*[int((t/sums[0]*10**9).floor().unique_fmpz()) for t in sums[1:]],flush=True)

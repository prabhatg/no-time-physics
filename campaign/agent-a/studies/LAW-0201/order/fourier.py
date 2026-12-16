from flint import arb as F,ctx
from itertools import combinations_with_replacement
ctx.prec=176
W=16;N=4*W
a=2*F.pi()/W
f=[(2*(F.pi()*i/N).sin()/a)**2 for i in range(N//2+1)]
cos=[(2*F.pi()*i/N).cos() for i in range(N//2+1)]
def mult(i,j,k):
    return (1 if i==k else 3 if i==j or j==k else 6)*(1 if i in (0,32) else 2)*(1 if j in (0,32) else 2)*(1 if k in (0,32) else 2)
def tick(x):return int((x*10**24).floor().unique_fmpz())
for m in [100,150,199]:
    C=[[F(0) for _ in range(4)] for d in range(121)]
    w=0
    for i,j,k in combinations_with_replacement(range(33),3):
        count=mult(i,j,k)
        w+=count
        g=(cos[i]+cos[j]+cos[k])/3
        freq=((F(m)/100)**2+f[i]+f[j]+f[k]).sqrt()
        phase=a*freq/2
        for d in range(1,121):
            s,c=(phase*d).sin_cos()
            u,v,x,y=C[d]
            C[d]=[u+count*c,v+count*s,x+count*c*g,y+count*s*g]
    assert w==N**3
    for d,(u,v,x,y) in enumerate(C[1:],1):
        p=(u*u+v*v)/w**2
        q=6*(x*x+y*y)/w**2
        assert p>0 and q>0 and p+q<1
        print(m,d,tick(p),tick(q),flush=True)

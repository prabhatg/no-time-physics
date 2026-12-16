from joint import *
def below(n,p,k):
    w=(1-p)**n
    y=A(0)
    for i in range(k):
        y+=w
        w=w*(n-i)*p/((i+1)*(1-p))
    return y
for m,k,x,z,tt,ll,a,b in study():
    if k not in [1,8]:continue
    if k==1:
        N=n=b-1
        p,q=(-x).exp(),(-x*5/4).exp()
        shortage=A(0)
    else:
        N=a-1
        n=50
        p,q=(1+z.cos())/2,(1+(z*5/4).cos())/2
        shortage=below(N,1-(-x).exp(),n)
    assert p>q
    t=int((n*(p+q)/2).ceil().unique_fmpz())
    lo=shortage+below(n,p,t)
    hi=shortage+1-below(n,q,t)
    print(m,k,N,n,t,tick(shortage)+1,tick(lo)+1,tick(hi)+1,max(lo,hi)<A('.1'))

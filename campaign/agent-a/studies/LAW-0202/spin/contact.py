"""Certified average overlap pole shift per unit dimensionless white noise."""
from flint import arb as A,ctx
from itertools import combinations_with_replacement
from math import factorial,prod
ctx.prec=105
p=A.pi()
def value(W,R):
    N=3*R**3+3*R**2*W+2*R**2+18*R*W-19*R+9*W**2+9*W-18
    D=4*(R+1)**2*(R+W-1)
    return N,D
def wd(v):
    a,b,c,d=v
    return sum(v),(1+2*(a*(b+c+d)+b*(c+d)+c*d)).sqrt()
def error(box,var):
    W,R=wd(box)
    N,D=value(W,R)
    assert D>0
    NR=9*R*R+6*R*W+4*R+18*W-19
    NW=3*R*R+18*R+18*W+9
    NRR=18*R+6*W+4
    NRW=6*R+18
    Q=1/(R+1)
    P=1/(R+W-1)
    def sec(i):
        L=sum(box[:i]+box[i+1:])/R
        M=-L*L/R
        K=2*L*Q+(1+L)*P
        dK=2*(M*Q-L*L*Q*Q)+M*P-(1+L)**2*P*P
        dN=NR*L+NW
        ddN=NRR*L*L+2*NRW*L+18+NR*M
        return abs((ddN-2*K*dN+(K*K-dK)*N)/D)
    return sum(sec(i)*var[i] for i in range(4))/2
def calc(n):
    h=p/n
    nodes=[]
    for j in range(n):
        x=(j+A(1)/2)*h
        m=x.cos()*(h/2).sinc()
        v=(1+(2*x).cos()*h.sinc())/2-m*m
        assert v>0
        q=1-(j*h).cos();r=1-((j+1)*h).cos()
        nodes.append((1-m,v,q.union(r)))
    est=err=A(0)
    num=0
    for idx in combinations_with_replacement(range(n),4):
        if not idx[-1]:
            assert value(*wd([nodes[0][2]]*4))[0].abs_upper()<50
            continue
        count=24//prod(factorial(idx.count(i)) for i in set(idx))
        means,var,box=zip(*(nodes[j] for j in idx))
        N,D=value(*wd(means))
        est-=count*N/D
        err+=count*error(box,var)
        num+=count
    assert num==n**4-1
    e=err/n**4+50*h*h/128
    return est/n**4+A(0,e)
def bounds(x):
    def low(v):return int((v*10**8).lower().floor().unique_fmpz())
    return low(x),-low(-x)
if __name__=='__main__':
    for n in [12,20,28,36]:
        v=calc(n)
        assert v<0
        print(n,*bounds(v),flush=True)
    assert v>A("-1.22") and v<A("-1.2")

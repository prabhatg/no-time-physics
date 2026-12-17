from masks import panel
from flint import arb as A,ctx
ctx.prec=220
def floor(x):return int(x.floor().unique_fmpz())
def bits(y):return y.log()/A(2).log()
def box(x,d):return x+A(0,d)
def invert(x,y):
    t=(y*y-4*x*x)/(2*(4*x-y))
    return t,t/(x*x+2*x*t).sqrt()
def gaps(t,l):
    return [t*((1+j*j/(l*l)).sqrt()-1) for j in (0,1,2)]
def probabilities(x,s,w):
    return [(k*w*(-s-j)).exp()/2 for k in [1,2] for j in x]
def lower(p,q):
    # log BC total per round. Avoid cancellation near one.
    def loss(u,v):
        return ((u.sqrt()-v.sqrt())**2+((u-v)/((1-u).sqrt()+(1-v).sqrt()))**2)/2
    ll=sum((-loss(u,v)).log1p() for i,(u,v) in enumerate(zip(p,q)) if i%3)
    assert ll<0
    target=A('.19').log()/(2*ll)
    n=floor(bits(target))
    assert (2*ll*2**n).exp()>A('.19')
    return n
theta=1-3*(1-(-A(1)/256).exp())/8
def read(k,t,l,early):
    a=A(1)/2**k
    w=a if early else A(1)
    s=t*(1-theta.log()/(4*a))
    x=gaps(t,l)
    p=probabilities(x,s,w)
    # A smaller time, fixed length. Increase common energy to keep s identical.
    pT=probabilities(gaps(t*39/40,l),s,w)
    pL=probabilities(gaps(t,l*41/40),s,w)
    bt,bl=lower(p,pT),lower(p,pL)
    delta=w/2**20
    error=-4*(-delta).log1p()/w
    X,Y=box(x[1],error),box(x[2],error)
    assert Y>2*X and Y<4*X
    U,V=invert(X,Y)
    assert abs(U/t-1)<A('.01') and abs(V/l-1)<A('.01')
    n=floor(bits(3*A(240).log()/(min(p)*delta**2)))+1
    assert 12*(-delta**2*min(p)*2**n/3).exp()<A('.05')
    return bt,bl,n
def run():
 cases=[(0,0,A(1),A(1))]
 for d,n,s,_,_,e,_,_ in panel():
    if s*e:cases.append((d,n,2*(A(4*s)/n).root(d),(A(4*e)/n).root(d)))
 print('d n k long_T long_L long_suff short_T short_L short_suff')
 for d,n,t,l in cases:
    for k in [8,12,16,20]:
        print(d,n,k,*read(k,t,l,0),*read(k,t,l,1))
if __name__=='__main__':run()

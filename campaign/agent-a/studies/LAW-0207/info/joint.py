from flint import arb as A,ctx
ctx.prec=142
L=A(6)/25
T=A(2).log()/A('.00011638')
def probs(x,z):
    p=(-x).exp()
    return p,(1-p)*(1+z.cos())/2,(1-p)*(1-z.cos())/2
def need(a,b):
    H=sum((x*y).sqrt() for x,y in zip(a,b))
    assert 0<H<1
    n=int(((A(3)/5).log()/H.log()).ceil().unique_fmpz())
    assert 5*H**n<3<5*H**(n-1)
    return n
def tick(x):return int((x*10**8).floor().unique_fmpz())
def study():
    for m,g in [(199,11638),(150,7639)]:
        for k in [1,5,6,8]:
            x=T*A(g)/10**8*m/(A(m)**2+(100*k)**2).sqrt()
            z=k*L
            p=probs(x,z)
            tt=x*x*p[0]/(1-p[0])
            ll=z*z*(1-p[0])
            a=need(p,probs(x*5/4,z))
            b=need(p,probs(x,z*5/4))
            yield m,k,x,z,tt,ll,a,b
if __name__=='__main__':
    print('100m P It Il Nt Nl')
    for m,k,x,z,tt,ll,a,b in study():print(m,k,tick(tt),tick(ll),a,b)

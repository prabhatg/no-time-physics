from flint import arb as A,ctx
ctx.prec=170
T=A(2).log()/A('.00011638')
L=A(6)/25
cases=[(199,A('.00011638')),(150,A('.00007639'))]
def tick(x):return int((10**9*x).floor().unique_fmpz())
def dil(m,p):return m/(m*m+p*p).sqrt()
def margin(R):
    assert R>A('.1') or R<A('.1')
    return int(R<A('.1'))
def kl(x,p):return x*(x/p).log()+(1-x)*((1-x)/(1-p)).log()
def bounds(p,lo,hi):
    assert 0<lo<p<hi<1
    return [(-kl(q,p)).exp() for q in (lo,hi)]
def clock(y):
    p=(-y).exp()
    return bounds(p,(-y*22/21).exp(),(-y*20/21).exp())
def price(err):
    assert all(0<a<1 for a in err)
    for i in range(41):
        n=2**i
        x=sum(a**n for a in err)
        assert x<A('.1') or x>A('.1')
        if x<A('.1'):return n,tick(x)+1
    raise ArithmeticError
def vis(z):return (1+z.cos())/2
def area(t,r):return t-r if t>=2*r else t*t/(4*r)
def certificates():
    print('mass*100 P dilation Nclock each failUpper Nspace failUpper energyceil(sum) labRampRatio properRampRatio shortProperRatio')
    for tag,G in cases:
        m=A(tag)/100
        for P in ['m',5,6,8]:
            p=m if P=='m' else A(P)
            E=(m*m+p*p).sqrt()
            d=m/E
            x=G*T
            n,a=price(clock(x)+clock(d*x))
            z=p*L
            assert z*11/10<A.pi()
            c=vis(z)
            decay=1-(-d*x).exp()
            k,b=price([1-decay+decay*w for w in bounds(c,vis(z*11/10),vis(z*9/10))])
            # lab and proper switching controls, ratios divided by d
            assert (area(T,T/10)*d/(area(T,T/10)*d)).contains(1)
            proper=area(T*d,T/10)/(area(T,T/10)*d)
            t=A('.96')
            short=area(t*d,L)/(area(t,L)*d)
            print(tag,P,tick(d),n,a,k,b,int(((m+E)*n+k*E).ceil().unique_fmpz()),1,tick(proper),tick(short))
    print('P=0',vis(A(0)))
    for p in [5,6,8]:
        z=p*L
        # shorter arm plus reduced visibility
        r=z.cos()/(z/2).cos()
        print('p,cosine,visibility required on half arm',p,tick(z.cos()),tick(r))
    print('T reference',tick(T))
if __name__=='__main__':certificates()

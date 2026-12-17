"""Synthetic two-shot source probabilities. Face path sum adapted from LAW-0195 paths.py."""
from flint import arb,acb,ctx
from itertools import combinations,permutations,product
ctx.prec=160
one=arb(1)
I=acb(0,1)
def amplitude(W,n):
    a=2*arb.pi()/W
    B=(2+a.cos())/3*((2+(arb.pi()/4).cos())/3)**n
    E=((a.cosh()+2)/B-2).acosh()
    ang=[arb.pi()/4 if j<n else 0 for j in range(2)]
    for sign,other in product((1,-1),repeat=2):
        p=[-x for x in ang]+[a,I*sign*E]
        r=ang+[a,I*other*E]
        current=acb(0)
        for count in range(1,5):
            for subset in combinations(range(4),count):
                if 2 not in subset:continue
                l=m=dl=dm=acb(0)
                N=0
                # B transports from a displaced corner to the center using the
                # path integral from center to corner in the phase convention.
                for order in permutations(subset):
                    for sigma in product((-1,1),repeat=count):
                        x=y=0
                        for j,t in zip(order,sigma):
                            if j==2:
                                phase=t*(I*(y-x)).exp()
                            x+=p[j]*t/2
                            y+=r[j]*t/2
                        u=(I*x).exp()
                        v=(-I*y).exp()
                        l+=u;m+=v
                        dl+=u*I*phase
                        dm-=v*I*phase
                        N+=1
                current-=3*2**count*(dm*l+dl*m)/(162*N*N)
        j=current/(B*E.sinh()) # convert fine to coarse, include pole factors
        assert j.imag.contains(0) and j.imag.abs_upper()<arb('1e-20')
        if sign==other==1:gold=j.real
        assert abs(j.real-gold)<arb('1e-20')
    return E,gold

def tick(x):
    y=x*10**16+one/2
    n=y.floor().unique_fmpz()
    assert n is not None
    return str(n)

def predict():
    h=2-arb(2).sqrt()
    u=(1,1,-1,-1)
    root=arb(2).sqrt()
    models=[('original',one,one),('rival',7*one/5,-one/5),
            ('reflected',one/5,-7*one/5),('below',0,root),('above',root,0)]
    units=range(4)
    print('W,L,model,reset,swap,A,P,AA,PP,AP,PA,RAA,RPP,RAP,RPA')
    for W in (8,16):
        E,J=zip(*[amplitude(W,k) for k in (1,2)])
        for L in (16,32,48,64):
            assert L%W==L%8==0
            baseline=None
            for name,a,b in models:
                v=(a,-a,b,-b)
                X=[[(1+n*h*u[i]/4+(n-1)*h*v[i]) for i in units] for n in (1,2)]
                hit=[[(j*x/100)**2 for x in row] for j,row in zip(J,X)]
                for s,sign in product(units,(1,-1)):
                    for j,row,yr in zip(J,X,hit):
                        assert 0<yr[s]<1 and abs((sign*j*row[s]/100)**2-yr[s])<arb('1e-30')
                A,P=[sum(row)/4 for row in hit]
                K=sum(p*p for p in hit[1])/4
                if baseline is None:baseline=K
                for reset in ('keep','redraw','mix'):
                    if reset=='mix' and name!='rival':continue
                    prob=arb(0)
                    if reset=='mix':
                        prob=4*(K-baseline)/(hit[1][0]-hit[1][1])**2
                        assert 0<prob<1
                    def joint(i,j):
                        if reset=='redraw':return one/16
                        if i>=2:return one*(i==j)/4
                        return ((1-prob)*(i==j)+prob*(1-i==j))/4
                    def two(x,y):
                        return sum(joint(i,j)*x[i]*y[j] for i,j in product(units,repeat=2))
                    x,y=hit
                    AA,PP,AP,PA=[two(*k) for k in ((x,x),(y,y),(x,y),(y,x))]
                    fields=prob,A,P,AA,PP,AP,PA,AA/A**2,PP/P**2,AP/(A*P),PA/(P*A)
                    print(W,L,name,reset,*map(tick,fields),sep=',')
if __name__=='__main__':predict()

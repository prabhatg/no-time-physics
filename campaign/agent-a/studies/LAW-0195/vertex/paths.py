"""Proposal using all shortest path derivatives and both signs of energy."""
from flint import arb,acb,ctx
from itertools import combinations,permutations,product
ctx.prec=120
one=arb(1)
I=acb(0,1)
def mul(xs):
    t=one
    for x in xs:t=t*x
    return t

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

def tick(v):return str(round(float(v)*1e9))
def main():
    print('W,L,qaxes,E,base,tagA,tagB,ratio')
    for W in (8,16):
        for n in (0,1,2):
            E,J=amplitude(W,n)
            F=4*n*(arb.pi()/8).sin()**2
            D=4 if n==2 else 0
            j1=J*(1+F*(one/4+one*D/8))
            j2=J*(1+F*(one/4+7*one*D/40))
            for L in (16,32,48,64):
                print(W,L,n,*map(tick,(E,J,j1,j2,j2/j1)),sep=',')
if __name__=='__main__':main()

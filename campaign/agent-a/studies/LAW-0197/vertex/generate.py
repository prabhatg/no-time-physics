"""Face paths adapted from LAW-0196. All field readings are synthetic."""
from flint import arb,acb,ctx
from itertools import combinations,permutations,product
ctx.prec=160
one=arb(1)
I=acb(0,1)
def amplitude(W,P):
    a=2*arb.pi()/W
    b=a*P/2
    ang=[arb.pi()/4,5*arb.pi()/16]
    B=(2+b.cos())/3
    for x in ang:B*=(2+x.cos())/3
    E=((a.cosh()+2)/B-2).acosh()

    for sign,other in product((1,-1),repeat=2):
        p=[-x for x in ang]+[b,I*sign*E]
        r=ang+[b,I*other*E]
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
    assert n is not None,x
    return str(n)

pi=arb.pi()
u=(1,1,-1,-1)
v=(1,-1,1,-1)
q=(pi/2,5*pi/8)
def wave(x,z):
    return (x*q[0]+z*q[1]).sin()
def diff(x,z,dx,dz):
    # Difference of a coarse y-rim with signs chosen by the orientation.
    return 2*(wave(x+dx,z+dz)-wave(x,z))
def local(x,z,dx,dz):
    return sum(a*b*diff(x+i,z+j,dx,dz) for i,a in enumerate([-1,2,-1],-1)
               for j,b in enumerate([-1,2,-1],-1))
def mean_square():
    # Simultaneous periods 4 and 16, the y shift and the perpendicular
    # plane contribute zero and the two rim orientations agree in square.
    total=0
    for dx,dz in ((1,0),(-1,0),(0,1),(0,-1)):
        for x in range(4):
            samples=[local(x,z,dx,dz) for z in range(16)]
            for z in range(16):
                for k in (-4,4):
                    d=samples[(z+k)%16]-samples[z];total+=d*d
    return 2*total/(4*16*3*4*6)
F=mean_square()
R=sum(abs((I*h/2).exp()-1)**2 for h in q)
E2=abs((I*q[0]).exp()-1)**2*abs((I*q[1]).exp()-1)**2
print('W,L,P,model,E,J,Omega,X1sq,X2sq,X3sq,X4sq,exchange1,exchangeMean,repeat,seagull,floor4')
for W in (8,16):
    a=2*pi/W
    m2=(a/2).sinh()**2
    omega=sum(((9/(2+h.cos())-2).acosh()/a)**2 for h in q).sqrt()
    for P in (0,2,4):
        E,J=amplitude(W,P)
        B=(2+a.cosh())/(2+E.cosh())
        seagull=a*m2*F/(2*B*E.sinh())
        floor=12*m2*m2*(a/2)**4*(F/(m2+3*one/2))**2
        for name,shifts in [('reference',(0,0,0,0)),('translated',(4,4,-4,-4))]:
            xs=[1+R*(r/4+E2*s*(I*q[1]*k).exp()/8) for r,s,k in zip(u,v,shifts)]
            rates=[abs(t)**2 for t in xs]
            # The two intermediate states differ by photon direction.
            exchange=[sum((J*t)*(-J*t.conjugate())/(-2*omega*omega) for t in [w,w.conjugate()]).real for w in xs]
            avg=sum(rates)/4
            pp=(sum(x*x for x in rates)/4)/avg**2
            for L in (32,64):
                print(W,L,P,name,*map(tick,[E,J,omega,*rates,exchange[0],sum(exchange)/4,pp,seagull,floor]),sep=',')

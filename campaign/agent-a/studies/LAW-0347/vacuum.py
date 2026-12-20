"""Monotone enclosure, flat matter + cosmological term background."""
from flint import arb,ctx
ctx.prec=96
M,L=arb('0.315'),arb('0.685')
def volume(z,n):
    h=1/(1+z).sqrt()/n
    def f(u):return 2/(M+L*u**6).sqrt()
    r=arb(0); s=arb(0); t=arb(0)
    lo=arb(0); hi=arb(0)
    u=h*n
    g=f(u)
    for i in range(n-1,-1,-1):
        v=h*i
        k=f(v)
        lo+=h*v**8*g*s**3
        s+=h*g
        t+=h*k
        hi+=h*u**8*k*t**3
        u,g=v,k
    return (lo.union(hi))*4*arb.pi()/3

def show(*args):
    # Round outward to 5 places by padding a unit
    print(*(('[%.5f,%.5f]'%(float(x.lower())-1e-5,float(x.upper())+1e-5)) for x in args))
for n in [4096,32768]:
    print("N",n,"z, V H0^4, sigmaLambda/(3 OmegaL H0^2), conditional sigma of E²")
    var={}
    for zz in ['0','.5','.510','.934','1']:
        z=arb(zz)
        v=volume(z,n)
        if zz=='0':
            v0=v
            assert 1/(3*L*v.sqrt()) > .5 and 1/(3*L*v.sqrt())<2
        var[zz]=(1/v-1/v0)/9 if zz!='0' else arb(0)
        print(zz,end=' ')
        show(v,1/(3*L*v.sqrt()),var[zz].sqrt())
    a,b=var['.510'],var['.934']
    R=(arb("21.863")/arb("17.641"))**2
    sd=2*R*((arb(".425")/arb("21.863"))**2+(arb(".193")/arb("17.641"))**2).sqrt()
    E=lambda z:M*(1+arb(z))**3+L
    print("Robs Rref sigmaR(indep) E² residual mean, intrinsic sd, observational scale")
    show(R,E('.934')/E('.510'),sd,E('.934')-R*E('.510'),(b-a+(1-R)**2*a).sqrt(),E('.510')*sd)

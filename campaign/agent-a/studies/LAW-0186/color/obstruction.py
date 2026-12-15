import flint
from flint import arb
flint.ctx.prec=220
def coeff(N,k,L=128):
    # Normalized, no summation error from truncating a continuous integral.
    s=arb(0);w=arb(0)
    for i in range(L):
        x=2*arb.pi()*i/L
        T=arb(48 if N==1 else 32)*(x.cos()-1)
        u=1 if N==1 else arb(2)/3
        e=(x*k).cos()
        s+=e*(T+4*u*x.sin()**2*2).exp()
        w+=e*T.exp()
    return s/L,w/L
for N in [1,3]:
    for k in range(1,65):
        q,z=coeff(N,k)
        if q<0:
            assert z>0
            print('N k improved Wilson',N,k,str(q),str(z))
            break
    else:raise ValueError
y=arb(5)
t=(arb(2)/3).sqrt()*(2*y).sinh()
u=arb(2).sqrt()*y.cosh()
logupper=16*((2*y).cosh()+2*y.cosh()-3+(-t*t+2*t*u+u*u)/6)
assert logupper < -64
print('stabilizer log upper at y=5',logupper,'lower at y=0',-64)

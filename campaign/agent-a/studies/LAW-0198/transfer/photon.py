"""Independent half-angle jets and all-transverse-mode bright pole checker."""
from flint import arb as R, arb_series as P, ctx

def calc(W,L):
    ctx.prec=1472
    ctx.cap=3
    print('W',W,'L',L)
    a=2*R.pi()/W
    m=(a/2).sinh()**2
    b=2*R.pi()/L
    def freq(p,msq):
        z=(p/2).sin()**2
        y=(3*(msq+z)/(3-2*z)).sqrt()
        return 2*(y+(1+y*y).sqrt()).log()/a
    g=[freq(P([b*i,1]),m) for i in range(L)]
    A=sum(2*f[2] for f in g)/L
    B=sum((f*f)[2]/f[0] for f in g)/L
    C=sum(f[1]**2/f[0] for f in g)/L
    Z=a*sum(f[1]**2/(4*f[0]**3) for f in g)/L
    shift=sum(freq(b*(2*i+1)/2,m)-g[i][0] for i in range(L))
    assert A>0 and abs(A+C-B)<R('1e-360') and 0<shift<R('1e-40')
    print(' jet contact',B.str(14),'Z',Z.str(14),'Delta(pi)',shift.str(14))
    print(' jet curvature',(A/L).str(14))
    # Frequency below the first pair. All later contributions are positive
    # in the loop on 0 < x < first bare frequency squared.
    assert all(f[0]>R('.99') for f in g)
    ctx.prec=152
    alpha=1/(8*(L*a)**2)
    y=[freq(b*i,0)**2 if i else R(0) for i in range(L//2+1)]
    assert all(x>z for x,z in zip(y[1:],y))
    assert 0<y[1]<R('.001')
    n=[1]+[2]*(L//2-1)+[1]
    # Independent two-particle spectral sum at separation 8 with
    # opposite angular modes paired. The end points occur only once.
    energies=[f[0] for f in g[:L//2+1]]
    cosines=[(8*b*i).cos() for i in range(L//2+1)]
    k8=sum(n[i]*z*energies[i]**2 for i,z in enumerate(cosines))/L
    pulse=-sum((1 if i==j else 2)*n[i]*n[j]*cosines[i]*cosines[j]*
               ((x+energies[j])*a/2).sin()/(x*energies[j])
               for i,x in enumerate(energies) for j in range(i+1))/(2*L**2)
    print(' jet K(8)',k8.str(14),'spectral pulse',pulse.str(14))
    assert k8>0 and pulse>R('1e-25')
    def trace(x):
        return sum((1 if i==j else 2)*n[i]*n[j]/(y[i]+y[j]-x)
                   for i in range(1,len(y)) for j in range(i+1))
    assert sum((1 if i==j else 2)*n[i]*n[j]
               for i in range(1,len(y)) for j in range(i+1))==L**2-1
    lin=1-alpha*a*C*trace(0)
    print(' no contact, static secular factor',lin.str(14))
    assert lin>0 or lin<0
    def F(delta):
        x=y[1]*(1-delta)**2
        D=a*(A-sum(f[1]**2*x/(f[0]*(4*f[0]**2-x)) for f in g)/L)
        return 1+alpha*D*trace(x)
    lo=2*alpha*Z*999/1000
    hi=2*alpha*Z*1001/1000
    assert R('1e-9')<lo<hi<R('1e-5') and hi-lo<R('1e-9')
    below=F(hi)
    above=F(lo)
    assert below>0>above
    print(' softening',lo.str(11),hi.str(11))
    print(' secular signs',above.str(9),below.str(9))
for W,L in [(8,384),(8,512),(8,768),(16,768)]:
    calc(W,L)

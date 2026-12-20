from flint import arb,ctx
ctx.prec=192
pi=arb.pi();b=arb('.15')
# f=(1-|x|²/b²)^5, g=f/integral f. Integrate |grad f|² by parts.
C=42/(pi**2*b**4);D=arb(42)/132;P=50*42*2/(arb(9)*10*11*b*b)
print('gain Gram stiffness quotient',C,D,P,P/D)
for n,d in [(1,'3'),(120,'3.40')]:
    ell=arb('1.616255e-35')*arb(n).sqrt()/arb(d)
    for ek in [-19,-22,-25]:
        k=arb(10)**ek
        for el in [-18,-15,-12,-6,0]:
            L=arb(10)**el;h=k/L;R=1/h
            bias=(4/arb(6).sqrt())*pi/2*10**8*h**2/(pi/24)**2*(arb(1)/144+arb(5)/12*(1+R.log()))
            sd=C*(10**9*(ell/k)**2+200000*(ell/k)**4*R*(1+R.log()).sqrt())
            gram=C*(ell/L)**2
            x=(bias+15*sd)/P
            y=15*gram/D
            z=(x+y)/(1-y)
            if ek==-25:assert z<arb('.005')
            print(n,ek,el,'kinetic and Gram error fractions on simultaneous event',x.str(9),y.str(9),'diagonal response', (z/(1-z)).str(9) if z<1 else 'unresolved')

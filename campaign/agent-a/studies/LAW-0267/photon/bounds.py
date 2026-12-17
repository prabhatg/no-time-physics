from flint import arb as A,ctx
ctx.prec=200
pi=A.pi()
G=A('1555848.307')
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
l=4/(A(6).sqrt()*M)
E=A(2993)
C=A(9*100000**4+12*30000**4+2*1100**4)/(16*pi*pi)
chi=A('.0755')**4
Sd=A('3e-15')*A('.00042')
def show(tag,*v): print(tag,*[A(w).str(11) for w in v])
def budget(b):
    X=l*f*b
    # Conservative bounds over 0 ≤ r ≤ b f with 1 ≤ b ≤1.2.
    peak=C/(2*A(1).exp())
    tail=C*b**4*(b*b).log()
    Wsup=E+peak+tail
    Wtv=2*E+2*peak+tail
    Vsup=(X.exp()-1)*Wsup+2*chi*b**4+Sd*f*b
    Vtv=X*X.exp()*Wsup+(X.exp()-1)*Wtv+2*chi*b**4+3*Sd*f*b
    return Vsup,Vtv
show('f l*f C cold_chi',f,l*f,C,chi)
V,U=budget(A(1))
early=2*A(-120).exp()
first=(V+U)/G**4+early
show('first Vsup Vtv earlyFraction upperFraction',V,U,early,first)
assert first<A('7.5e-16')
V,U=budget(A('1.2'))
show('extended_1.2 Vsup Vtv firstFraction',(V),(U),early+(2*V+U)/G**4)
for legs in (1,3,5,21,201):
    t=early+(3*V+legs*U)/G**4
    needed=(A('.95')/t).log()/2
    show('legs min_contraction_log',legs,needed)
    for L in [0,5,10,15]:
        show('L fractionUpper',L,(2*A(L)).exp()*t)
D=A('.03')*f/(A(6).sqrt()*M)
show('settled_hot_budget_per_adiabatic_bath',(2*D).exp()-1)
assert (2*D).exp()-1<A('1.53e-11')
m=A('9059.32')
# Cold photons and illustrative unbroken-gauge couplings.
for name,c in [('photon',A('5.74e-13')*f),('Y',A('.36')**2*5/(3*8*pi*pi)),('weak',A('.65')**2/(8*pi*pi)),('color',A('.06')/(2*pi))]:
    cap=(c*pi/2).sinh()**2
    need=2/c*((A('.95')*4*pi*pi).sqrt().asinh())
    k0=c*(2*chi).sqrt()/f
    show(name+' c capHalfTurn excursionNeededBandG kColdFromChi',c,cap,need,k0)
    assert cap<A('.00023')

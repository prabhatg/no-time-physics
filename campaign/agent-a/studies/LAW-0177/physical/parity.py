from flint import arb,ctx
ctx.prec=160
def J(x):
    return abs(x).bessel_j(0)
for x in (arb(1)/10, arb(1)):
    baseline=J(x)**5
    driven=J(x)**4*(J(x+1)+J(x-1))/2
    print('2kappa',x,'baseline',baseline,'driven',driven,'drop',baseline-driven)
    assert (baseline-driven).rad()<arb("1e-10") and baseline-driven>arb("0.01")

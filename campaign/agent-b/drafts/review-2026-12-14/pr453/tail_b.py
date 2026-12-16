# Independent sums for the two infinite tails in LAW-0209 spectrum.md, and the 18.7% causal-scale miss
from mpmath import mp, mpf, quad, log, sqrt, pi
mp.dps = 25
def band(n, tail):
    a = mpf(4)**n
    N = a**mpf('0.5') if tail==0 else a**2
    h = mpf('0.1')*(a**mpf('0.36') if tail==0 else a**mpf('-0.64'))/a   # fractional width
    beta = lambda y: sqrt(h*y/(1+h*y))
    shear = N*a*h*quad(lambda y: beta(y)**3/6, [0,1])        # int T dt, T=beta^3/6
    soft  = N*a*h*quad(lambda y: 2*beta(y)/(a*(1+h*y)), [0,1]) # int J/t dt, J=2 beta
    return shear, soft
for tail, As, Ac in [(0,'.001595740','.08491884'),(1,'.000248368','.08572579')]:
    S=C=mpf(0)
    for n in range(0,400):
        s,c = band(n,tail); S+=s; C+=c
        if n>40 and s < mpf(10)**-22*S and c < mpf(10)**-22*C: break
    print(f"tail {tail}: added shear {mp.nstr(S,9)} (A {As}), added soft {mp.nstr(C,9)} (A {Ac}), bands summed {n+1}")
B = 8*log(2)/3; MP = sqrt(B/(2*pi))
for nu in ['1.57355','1.5736','1.57365']:
    kc = mpf('0.0652038379215')*mpf(nu)**mpf('0.25')/MP
    print(f"nu={nu}: causal momentum {mp.nstr(kc,8)} M_P")
kc = mpf('0.134644')
print("miss vs paired .113424:", mp.nstr(kc/mpf('0.113424')-1,5), " vs relative .04699818:", mp.nstr(kc/mpf('0.04699818')-1,5))

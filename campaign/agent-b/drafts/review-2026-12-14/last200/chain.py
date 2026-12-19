"""Agent B, 200-LAW review: one chain from matter content to the dark-matter mass limit.
Inputs: LAW-0335/0336 entanglement lengths for one real scalar (l_P/l = 3.398 or 4.292),
LAW-0336 swerve rule k ∝ m^(17/3) l^(8/3) with tau = 1/m, free heating over 10 Gyr.
Assumption: all of G is induced and each field degree of freedom adds a scalar-sized
area coefficient, so l_P/l scales as sqrt(N)."""
import mpmath as mp
lP=1/mp.mpf('1.22089e19')
t10=mp.mpf('10e9')*mp.mpf('3.15576e7')*mp.mpf('1.519267e24')
def k(m,l): a=5*mp.pi/16/(m*l)**4; return m**3*mp.gamma(mp.mpf(5)/3)*a**(-mp.mpf(2)/3)/(6*mp.mpf(62)/75)
def mlim(l,v):
    return mp.e**mp.findroot(lambda x: mp.log(6*k(mp.e**x,l)*t10/mp.e**(2*x))-2*mp.log(v),mp.log(50))
for N in (1,100,120):
    for r,lab in ((3.398,'A'),(4.292,'B')):
        l=lP/(r*mp.sqrt(N))
        print(f"N={N:3d} {lab}: l_P/l = {mp.nstr(r*mp.sqrt(N),4):>6}  dark mass limit (v<1e-3 c) {mp.nstr(mlim(l,mp.mpf('1e-3')),3):>6} GeV, (v<1.8e-3 c) {mp.nstr(mlim(l,mp.mpf('1.8e-3')),3):>6} GeV")
print("scaling: m_lim ∝ l^(-8/11) ∝ N^(4/11); 100^(4/11) =",mp.nstr(mp.mpf(100)**(mp.mpf(4)/11),4))

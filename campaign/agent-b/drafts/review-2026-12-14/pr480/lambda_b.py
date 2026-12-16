# Agent B: causal-past 4-volume of the observer in flat LCDM, Sorkin's Lambda ~ 1/sqrt(N), and the nonminimal coupling that meets the shear target.
import mpmath as mp
mp.mp.dps = 20
Om, OL = mp.mpf('0.315'), mp.mpf('0.685')
E = lambda a: mp.sqrt(Om/a**3 + OL)                 # H(a)/H0, radiation neglected
t = lambda a: mp.quad(lambda x: 1/(x*E(x)), [0, a])  # cosmic time in 1/H0
chi = lambda a: mp.quad(lambda x: 1/(x**2*E(x)), [a, 1])   # comoving distance to here-now, in c/H0
# past light-cone 4-volume = int dt a^3 (4 pi/3) chi^3 = int da a^2/E (4 pi/3) chi^3
V = mp.quad(lambda a: a**2/E(a)*4*mp.pi/3*chi(a)**3, [0, mp.mpf('1e-3'), 0.1, 1])
print("causal past 4-volume of here-now, units H0^-4:", mp.nstr(V, 6))
HtP = mp.mpf('1.1776e-61')
for name, vol in [("H0^-4", 1), ("causal past", V)]:
    N = vol/HtP**4; L = 1/mp.sqrt(N)
    print(f"  {name}: N = {mp.nstr(N,4)}, 1/sqrt(N) = {mp.nstr(L,4)}, observed/that = {mp.nstr(mp.mpf('2.85e-122')/L,4)}")
print("age t0 H0 =", mp.nstr(t(1), 5))
print("\nshear ceiling: minimal scalar .13863, target .44392331348, ratio", mp.nstr(mp.mpf('.44392331348')/(mp.log(2)/5), 8))
r = mp.mpf('.44392331348')/(mp.log(2)/5)
print("  Dirac (c/a1 three times complex scalar) reaches", mp.nstr(3*mp.log(2)/5, 8), "short by", mp.nstr(1-3*mp.log(2)/5/mp.mpf('.44392331348'), 4))
xi = (1-1/r)/6
print("  universal scalar coupling xi with 1/(1-6 xi) = ratio:", mp.nstr(xi, 8), "; de Sitter shift -(1/6-xi)R =", mp.nstr(-(mp.mpf(1)/6-xi)*12, 6), "H^2")

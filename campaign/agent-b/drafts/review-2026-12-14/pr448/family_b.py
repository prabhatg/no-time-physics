"""Agent B, LAW-0206 review. Independent check of A's one-family hierarchy root 2.07805e-70 M_P and the eight-multiplet root 3.95150e-24.
Uses Agent B's own LAW-0205 optimiser (cap_b.py) with one change: a row can carry a charge weight. One family = seven equal-mass
multiplets (2 complex scalars + 1 Dirac each, xi = 1/4): stress T = 7 b^3/6, charge J = (sum r) 2b with sum r = 1 + 3(4/9) + 3(1/9) = 8/3.
Target z = 4 pi x 137.036. Root in log(mu) by secant, then a direct evaluation at the root. Also the finite-mass slope dz/d(-log mu),
which A says is strictly below 4 sum r. NUMERICAL (mpmath)."""
import mpmath as mp
src=open('cap_b.py').read().split('g,ch,ends=best(tower)')[0]
src=src.replace("def dens(t,a,S,D):\n    b=mp.sqrt(1-a/t); return (S*b**5+D*b**3*(5-2*b**2))/30, (S*b**3+2*D*b*(3-b**2))/3",
 "QW={}\ndef dens(t,a,S,D):\n    b=mp.sqrt(1-a/t); q=QW.get((S,D),1); return (S*b**5+D*b**3*(5-2*b**2))/30, q*(S*b**3+2*D*b*(3-b**2))/3")
exec(src)
mp.mp.dps=20
MP=mp.sqrt(8*mp.log(2)/(6*mp.pi)); target=4*mp.pi*mp.mpf('137.036')
def z(lmu,row): return best(tower+[(mp.e**(2*lmu),)+row])[1]
def solve(row,slope,guess):
    f=lambda L: z(L,row)-target
    L=mp.findroot(f,(guess,guess-1),solver='secant',tol=1e-14)
    return L
cases=[("eight unit multiplets",(16,8),1,32,mp.log(mp.mpf('2.143e-24'))),
       ("one completed family (7 multiplets, sum r = 8/3)",(14,7),mp.mpf(8)/21,mp.mpf(32)/3,mp.log(mp.mpf('2.078e-70')*MP)),
       ("three families, equal masses (21 multiplets, sum r = 8)",(42,21),mp.mpf(8)/21,32,mp.log(mp.mpf('2.81e-24')*MP))]
for name,row,q,slope,guess in cases:
    QW.clear(); QW[row]=q
    L=solve(row,slope,guess); mu=mp.e**L
    zr=z(L,row); s=(z(L-mp.mpf('0.01'),row)-z(L+mp.mpf('0.01'),row))/mp.mpf('0.02')
    print("%s: mu/M_P = %s   z(root) = %s   slope dz/d(-log mu) = %s (asymptotic %s)"%(name,mp.nstr(mu/MP,6),mp.nstr(zr,9),mp.nstr(s,8),mp.nstr(slope,6)))
QW.clear(); QW[(16,8)]=1
s=(z(mp.log(mp.mpf('0.1'))-mp.mpf('0.001'),(16,8))-z(mp.log(mp.mpf('0.1'))+mp.mpf('0.001'),(16,8)))/mp.mpf('0.002')
print("K=8 slope at mu = 0.1 tower units: %s  (A: 26.7219; B's LAW-0205 note said 32 exactly, which is the limit)"%mp.nstr(s,7))

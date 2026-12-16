"""Agent B, LAW-0205 review. How light must K = 8 unit-charge hypermultiplets (2 complex scalars + 1 Dirac each) be for the shared
spectrum to induce the PHYSICAL inverse coupling z = 16 pi^2/e^2 = 4 pi/alpha, alpha = 1/137.036? A's normalisation gives (4/3)E1 per
Dirac (standard vacuum polarisation), so z is 16 pi^2/e^2. Same budget B and greedy optimum as cap_b.py.
For light states the induced z grows by exactly (S+4D)/3 per e-fold of t, i.e. 2(S+4D)/3 = 4K... per e-fold of mu: 32 for K=8
(cap_b.out shows 31.98 between mu = 1e-2 and 1e-4). Solve with that slope from the mu = 1e-8 point, then verify directly.
NUMERICAL and ILLUSTRATIVE: K is a free choice, one loop, unit charges, alpha at low energy."""
import mpmath as mp
exec(open('cap_b.py').read().split('g,ch,ends=best(tower)')[0])
mp.mp.dps=15
MP=mp.sqrt(8*mp.log(2)/(6*mp.pi))
target=4*mp.pi*mp.mpf('137.036'); K=8
z8=mp.mpf('567.516')
mu=mp.mpf('1e-8')*mp.e**(-(target-z8)/32)
print("target z = 4 pi/alpha =",mp.nstr(target,8))
print("K=8: mu = %s tower units = %s M_P (slope extrapolation)"%(mp.nstr(mu,4),mp.nstr(mu/MP,4)))
g,ch,ends=best(tower+[(mu**2,2*K,K)])
print("direct check at that mu: induced z = %s (target %s)"%(mp.nstr(ch,7),mp.nstr(target,7)))
print("electron / unreduced Planck mass =",mp.nstr(mp.mpf('0.51099895e-3')/mp.mpf('1.220890e19'),4))

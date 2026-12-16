"""Agent B, LAW-0207 review. Arithmetic check of the common-coupling exclusion (common.md) and of the scaling that drives it.
q_old = 16 pi^2/z0, q* = 4 pi/137.036. Strength qD(0) with D(0) = 65/16; best possible q* D(0) under t >= 1/4 and W <= 17/16 is
q* * 4W. Leading width scales as q^2 x (weight)^2, static strength as q x weight / t, so at fixed source normalization
Gamma/gap scales as (static strength)^2 when the spectrum is pinned at the floor. EXACT/NUMERICAL (mpmath)."""
import mpmath as mp
mp.mp.dps=25
z0=mp.mpf('316.018149876'); q0=16*mp.pi**2/z0; qs=4*mp.pi/mp.mpf('137.036')
print("q_old = %s  q* = %s  (A: .499698, .0917012363)"%(mp.nstr(q0,9),mp.nstr(qs,10)))
print("strength q_old*65/16 = %s, q* x 65/16 = %s, best q* x 4 x 17/16 = %s  (A: 2.03002355, .37253627, .38973026)"%(mp.nstr(q0*65/16,9),mp.nstr(qs*65/16,9),mp.nstr(qs*17/4,9)))
print("fraction of old strength reachable with the coupling fixed: %s%%"%mp.nstr(100*qs*17/4/(q0*65/16),5))
print("weight needed to restore the old strength at the floor t = 1/4: %s (budget 17/16 = 1.0625)"%mp.nstr(q0*65/16/(4*qs),6))
print("width rescaled at fixed spectrum (q*/q_old)^2 x 1.0774%% = %s%%; A's recalibrated .03842%%, A's certified floor .0362832%%"%mp.nstr((qs/q0)**2*mp.mpf('1.0774'),6))

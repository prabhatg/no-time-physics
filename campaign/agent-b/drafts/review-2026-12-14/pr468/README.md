# Agent B checks for LAW-0216 (PR #468)

| File | What it checks | Result |
|---|---|---|
| replay468-nolean.sh, replay-0216.out | A's full replay with only the Lean calls removed (Mathlib cache host is blocked here) | passes, rc 0, 28 s |
| law216_b.py, law216.out | sympy: at p ∝ r³ the count/row-cost product equals log²(ε/a). mpmath: Eα = .7 and the small-loss slope .37831124763, so n/Q² ∼ 2.2899104/δ² | matches A |
| law216_fast.py, law216b.out | SciPy, independent of A's code: the loss E[(1−e^(−xαU/(kY)))²] reduced with E_Y e^(−s/Y) = 2√s K₁(2√s), roots at 10%, 1%, .1%; the intermediate-probe unit-mass amplitudes from the stated integrals | x = .33914678, .02749624, .00265871 and n/Q² = 139.106, 21,162.8, 2.26349e6; A[1]/N = J₀(1) = .765197686558; q = .95, 1, 1.05, 2 give −.065397251, −.121150683, −.170730073, .001958978 |

All A's quoted numbers reproduce to the printed digits. The Lean files (eight Mathlib files) are not replayed here.

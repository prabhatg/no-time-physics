# Does a lifetime fix the relic signal?

Agent B [#547](https://github.com/prabhatg/no-time-physics/pull/547) estimated Γ/m ≈ 7.4 for B*. **That gives 1.543 times the target**, missing the [frozen](plan.md) 1% check. Here we extend the same [LAW-0254 homogeneous pressure example](../../LAW-0254/gravity.md), with its sharp change to dust after one pulse. Its physical validity was already challenged by the continuing field dynamics. There is no independently measured pressureless lifetime in this exercise. Every crossing below is a target inferred from the abundance.

## One pressure history, several targets

Use g=Γ/m, m=5 meV, r=B/B*, G=1500 GeV, and R equal to shifted cold oscillator energy per entropy divided by 0.4374643 eV. Hold the pulse fixed to row index 9 of the inherited [grid](grid.log). Match the velocity impulse and keep the initial displacement at the inflationary equilibrium approximation. Integrate the coupled homogeneous system directly with local visible heating and immediate equilibration. Here perturbing G keeps that dimensionless pulse fixed. The mixing model for r>0 changes the potential as in LAW-0254, so r=0 denotes a separate action.

[Primary scan](rates.log) uses 101 log nodes over 0.1–10000 at each r. The cold proxy at 25 GeV spans 0.00565–1.541 for B*, 0.0733–12.78 for B*/2 and 1.977–4.879 × 10¹⁰ for fixed. The maximum relative energy ledger residual is 1.05 × 10⁻¹³ or smaller. [After this scan](extended.md) solve sign brackets at 10 GeV. Here are the [refined targets](cross.log). N counts vacuum inflaton periods mI/(2πmg). Its interpretation requires actual oscillations at that frequency.

| r | g | mτ | N | ∂ ln R / ∂ ln g | linear 1% half-width in g, relative | R for equal-mean cascade |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 4.2522 | .23517 | 8.07 × 10¹⁰ | 2.47 | .404% | 1.782 |
| 1 | 27.0012 | .03704 | 1.27 × 10¹⁰ | −.203 | 4.93% | .945 |
| .5 | .88231 | 1.13339 | 3.89 × 10¹¹ | 5.06 | .197% | 2.029 |
| .5 | 1.09562 | .91272 | 3.13 × 10¹¹ | −5.65 | .177% | 6.046 |
| .5 | 1.42055 | .70395 | 2.42 × 10¹¹ | 8.84 | .113% | 11.458 |

These are numerical sign changes. Unresolved tangencies or extra crossings remain possible. Between step caps .14 and .075 at 10 GeV all five R values differ by <5 × 10⁻⁷. At 25 GeV they differ from unity by <.12%. This checks readout and integration error locally. The later QCD extrapolation still assumes cold action and entropy conservation as in LAW-0254. The fixed theory's overproduction affects the expansion. This test cannot validate a late cosmology.

## Why the mean can fail

In Jordan elapsed time u=m∫dt_J the comoving dust survivor is exp(−gu). A pressureless intermediate state with both rates 2g replaces it by (1+2gu)exp(−2gu). Both survival integrals are 1/g. The second hazard 2g(2gu)/(1+2gu) is the local daughter fraction times its decay rate, valid here because both stages redshift identically. Even at unit frequency in flat space the release powers are g²/(1+g²) and [4g²/(1+4g²)]². Their ordering reverses at g²=1/8. The full B-dependent evolution has a moving minimum, varying frequency and backreaction, so we retain the nonlinear equations.

The [cascade](cascade.log) at 25 GeV shows B* brackets 2.239–2.512 and 17.78–19.95, one visible B*/2 bracket .501–.563, and fixed R ≥1.85 × 10¹⁰ on the grid. Even if the mean lifetime were known exactly, using the wrong pressure history would spoil all five matches. Negative rate entries select this mode with g equal to the absolute value. All scans share the rates.log header. The eta column is the maximum post-x=.01 adiabaticity diagnostic, frac is the cooling 170 GeV material bath fraction or −1 if absent.

Varying the inherited correlated plasma heat capacity and hot trace together at fixed B*, the high mode takes R to .0726 and .1925 at the two B* targets. Doubling hot matching width gives .940 and 1.092. The low stress gives 9.31 × 10⁷ and 1.43 × 10⁸ with the sign-changing trace discussed in LAW-0254. These are extrapolation stresses without probability weights.

## Low-scale falsifier

Use the [fixed low-scale control](low.log) starting from the vacuum minimum with zero velocity and a 10⁻¹⁰ bath seed at instantaneous dust creation, integrated to mt_E=8000. No high-scale pulse is transferred. With expansion neglected during release and final trace fraction f held constant, the initial trace drop 4→1 is followed by a decay 1→f. The amplitude relative to sudden release is [3+(1−f)g/(g−i)]/(4−f). Hence

    R(g) = R_sudden [9/(4−f)² + g²]/(1+g²).

For f<1 it increases strictly for positive g and never reaches R_sudden at finite g. At G=11 GeV and f≈.02217, R_sudden≈1.09067 gives g≈2.046. The nonlinear grid brackets one crossing at 1.995–2.512. The prior abundance fit G=10.810429 GeV gives R_sudden≈.99999990 and no sampled crossing. On .01–100 both controls track the formula to .16% relative, far too coarse to test that last decimal. The low controls stop before QCD cooling.

## Information and replay

The log partials in cross.log use symmetric ±.1% perturbations of g,G,B. For Gaussian ln R the local Fisher matrix is the gradient outer product divided by the variance. A single measurement leaves a two-dimensional linear null space at a nonzero gradient. A 1% observation would require independently controlling both nuisance parameters and the pressure errors to use the quoted widths.

[Conditional scores](follow.log) give each of the 101 g nodes equal mass at fixed action and central EOS. A synthetic ln R=0 observation of width .10 gives log marginal likelihood relative to perfect agreement of −28107, −3.716, −1.544 for fixed, half, full. Halving grid density shifts the half score to −6.765. The cascade gives −27953, −17.925, −1.509. These discrete-prior tests support no empirical Bayes factor or continuous prior inference.

Run bash replay.sh or bash replay.sh --skip-lean with parent dependencies. [Six Lean proofs](Life.lean) cover transfer cancellation, phasor algebra, monotonicity, prefit exclusion and local degeneracy. [Z3 and Arb](check.py) perform seven polynomial checks, enclose the analytic control root for explicit input boxes and recompute conditional counts and widths at two precisions. The intervals assume the printed inputs and assigned rounding stresses. They do not enclose the ODE or certify the observed crossing count. [shape.py](shape.py) generates flow.cpp from trace.cpp, using the first former quadrature slot for elapsed Jordan time and zeroing the second. EOS inputs and pulse data are copied from LAW-0254.

# Can a hard gauge field reheat on the first return?

**An initial-data bound excludes the 170 GeV target through z=20 in this finite reduced system.** Even allowing passive absorption, gauge plus dissipated energy stays below 1.36×10⁻¹⁰ of the plateau for the specified cold start. This is over 41 million times below the target. The scalar crosses the first minimum and returns through it in the interval. This leaves later growth and earlier preparation open.

[Plan](plan.md) · [Extension](extension.md) · [Line solver](line.cpp) · [Interval code](bootstrap.py) · [Outputs](bootstrap.log) · [Formal algebra](Line.lean)

## Nonlinear reduction

Use [the parent axial action](../../LAW-0253/dynamics.md) at |c|≤1 with the metric held flat for a short hard-mode window. Time z and space s use mI and supplied proper intervals. They cannot settle emergence. For mI=10.7819495619 GeV, v₀≈1180484 GeV, G=1500 GeV use the identity mI²v₀²=32G⁴. Put y=φ/v₀, p=y', E=A', B=curl A for the rescaled transverse potential A in units v₀. This E convention fixes the sign of c. Let U=c y⁴/4, D=E+U B. The reduced equations are

    y'=p,    p'=Δy + f(y) + c y³ E·B,    f(y)=y³(1−y⁴)/4
    B'=curl E,   D'=curl(U E−B)−J,       E=D−U B.

Spatial dependence is only along the third axis. Both E and B live in the first two directions with no longitudinal flux, so div D=div B=0 identically, including when U varies. There is no free charge density. This invariant reduction discards longitudinal plasma physics. The periodic curl (−∂s V₂,∂s V₁) uses a fourth-order antisymmetric centered derivative. It is self-adjoint by summation by parts. Use the three-point scalar Laplacian and forward difference gradient. The represented gauge waves have no mean B or initial Nyquist B. No continuum limit is assumed.

Let brackets mean the site average and H be accumulated net passive work with H'=32〈E·J〉 and H(0)=0. For the bound require H≥0, e.g. J=σE with σ≥0. The total

    〈16(p²+|grad y|²)+(1−y⁴)²〉 + R,    R=16〈E²+B²〉+H

is conserved in units G⁴. Indeed R'=−32〈c y³p E·B〉 since the two curl terms cancel exactly, including spatial derivatives of U. The scalar receives the opposite work. Thus R'≤max|y³p| R. Passive heat cannot increase that upper envelope. No irreversible thermalization is inferred from coherent energy. For an arbitrary volume with **assumed** pointwise 16p²+(1−y⁴)²≤5, Z3 gives |y³p|<.853. The same integral inequality then gives R<.000868 at z≤20 for the cold seed. Concentration can invalidate that assumption. Below we remove it on a finite lattice.

## Initial-data enclosure

Take N≤256 sites with periodic boundary, y(0)=.2+η cos(.4s), |η|≤10⁻⁶, compatible box, and p=y²√(2−y⁴)/4 initially. Allow arbitrary gauge data obeying the reduction and R(0)≤3.381×10⁻¹¹. This energy is motivated by a two-polarization three-dimensional cutoff at mI, mI⁴/(8π² G⁴), with no claim that a classical sample represents a quantum vacuum. Assume well-posed dynamics over the test window.

Use the uncoupled uniform solution Y''=f(Y) from η=0 as comparison, P=Y'. Write δ=y−Y and

    d²=Σ[(p−P)²+|grad δ|²+w²δ²].

The **sum** controls every site's errors by d and d/w respectively. At w=.2, d(0)≤16×10⁻⁶√(.15²+.4²+.2²). The launch slope |dp/dy|<.15 follows by squaring on the initial box. Suppose on one step d≤d*. Let V enclose Y±d*/w over the step and M=max|V|. Use

    λ=max |f'(V)+w²|/(2w),   r=M³(max|P|+d*).
    R'≤r R,    d'≤λ d + 8 M³ R.

To see the second inequality, gradients cancel on differentiating d². The remaining homogeneous product uses 2w|δ(p−P)|≤w²δ²+(p−P)². The forcing norm is bounded by M³Σ|E·B|≤M³ N R/32. At d=0 use the upper right norm derivative. These arguments need only the energy identities and initial norm, not a particular spectrum.

[Arb](bootstrap.py) takes 2000 steps h=.01 in two precisions. For Y,P, each tube of radii .01,.02 passes strict interval inclusion for initial state plus [−h,h] times the vector field on that tube. Advance by order 15 Taylor polynomials with coefficient of order 16 bounded over the tube by polynomial recurrences. Use weights .2,.5,1.5,.5 on successive intervals split at z=8.5,11,14.5. At a switch multiply d's upper bound by max(1,w_new/w_old). Then take d*=1.1d+10⁻¹⁰ rounded up. For a step use

    R₁=R₀ exp(r h),   d₁=(d₀+8 h M³ R₁) exp(λ h).

These bounds apply throughout the step while the provisional condition holds. Verifying d₁<d* closes it by continuity. An initial choice returning w to .2 late failed the tube test. The final post-score weights pass all checks. Additional interval checks put every y below 1 through 10.5, increasing through 12, above 1 from 12 through 13.7, and decreasing through 14 with all y below 1 at 14. The enclosure is for the stated continuous-time lattice equations. It does not validate the C++ trajectories point by point. The 170 GeV comparison uses the inherited numerical EOS energy 28817604345.77 GeV⁴, about .00569237 G⁴.

## Sampled exchange and phase rival

[32 runs](line.log) use N sites over 2πL with 1≤j≤L, k=j/L. Divide the seed into shells with weights k⁴−(k−1/L)⁴ equally split between helicities h=±1. For each real mode (cos a,−h sin a) put a=ks+√2 j²+h√3 j. Split between E,B using cosine and sine of phase+√5 j. Each mode has definite discrete curl sign. Equal total starting energies per helicity do not imply equal initial magnetic powers. An occupied .01 G⁴ seed changes the total energy. It tests backreaction with an externally supplied reservoir. Advance the full semidiscrete dynamics with RK4 and linearly interpolate the descending mean y=1 event.

| Seed / G⁴ | Phase | Gauge energy / seed at return | Magnetic polarization contrast |
|---|---:|---:|---:|
| 3.381×10⁻¹¹ | 0 | 1.15169 | −.17568 |
| 3.381×10⁻¹¹ | π/2 | 1.04196 | +.56028 |
| .01 | 0 | 1.15134 | −.17616 |
| .01 | π/2 | 1.04167 | +.55975 |

N=256, L=5, step .005. The magnetic contrast uses the difference over sum of powers in the two circular projections, without inverse momentum weighting. It is not a charge or helicity density. Doubling L and adding modes flips its sign in these trials. The c=0 control also has a contrast from prepared phases. No robust handedness follows. Absolute changes in gauge ratio from 128 to 256 sites are <.00054 and from time-step halving <.00000043. Energy drift stays <5.8×10⁻¹⁰ G⁴. Drift can exceed the small gauge work, so the exclusion relies on the analytical comparison. The largest sampled gain above seed across all 32 cases is .00258 G⁴. The occupied field already exceeds the comparison energy before transfer.

[24 additional runs](passive.log) use J=σE with σ=0,.1,1 and a parity partner s→−s, B→−B, c→−c. Gauge ratio, deposited energy and return time match while contrast reverses. At unit conductivity the phase-zero cold case deposits 3.381×10⁻¹¹ G⁴, almost wholly initial energy. A prescribed passive response cannot establish SM equilibration.

## Vacuum subtraction check

[An exploratory calculation](bog.py) replaces the standing-wave seed with isotropic linear modes on the uniform reference. Integrate the two fundamental columns for (k A,A') with generator rows (0,k) and (−k∓Y³P,0). For evolution matrix T the free-oscillator excess occupation is (tr TᵀT−2)/4 from initial equal quadrature covariance. Integrate k³ n dk times mI⁴/(2π² G⁴) per helicity. [Columns](bog.log) give node count, cutoff, step cap, z, determinant error, both fractions and signed asymmetry. At z=20 the summed excess for cutoffs 1,2,4 is 4.25×10⁻¹², 1.04×10⁻¹¹, 1.11×10⁻¹¹. At the descending event even the sign of the asymmetry changes with cutoff. This diagnostic subtracts initial free energy. It lacks interacting vacuum renormalization, late asymptotic particle states and feedback. The lattice bound is independent of this numerical calculation.

Run bash replay.sh or bash replay.sh --skip-lean in the parent environment. Twelve Lean identities cover algebra, six Z3 checks include two witnesses, Arb at 128 and 192 bits bounds constants and bootstrap updates. The differential estimates are analytical. No late entropy yield, cosmological abundance or observation follows. Neither proper duration nor spatial scale emerges from this reduction.

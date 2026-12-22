# Calibration, data gates and independent checks

## Gauge and charged inputs

Replayed [the two inherited interpolation rows](repair.txt) with [the independent 60-digit evaluator](ind410.py) including the Jarlskog invariant and local Jacobian. The [13-pull sums](ind410.log) are below $3\,10^{-21}$ on each. They interpolate, with 15 real coordinates. Two physical directions remain. No posterior is inferred from those points. The all-fit certificate in [the report](study.md) even allows K unrestricted subject to the two elimination identities.

[coeff408.py](coeff408.py), [flow.py](flow.py), [data.py](data.py) and [measured gauge inputs](inputs.tsv) retain LAW-0410 conventions. The [portal](portal.py) adds a complex right doublet with normalized squared charge 3/8 when the spinor is present. In L,R,X,color order this changes the one-loop slopes by $(0,1/6,1/4,0)$. The full spinor contributes four units of real trace per factor. Subtracting the doublet gives heavy traces $(4,3,5/2,4)$, with an additional physical charged scalar of hypercharge magnitude one at the lower threshold, trace $(6/5,0,0)$ in SM order. Charged Goldstone multiplicity is unchanged. The heavy neutral gauge boson has zero unbroken charge. We hold the other vector ratios and common scalar splitting of 0410 fixed. This is a gauge-only two-loop control with one-loop thresholds and no claim of scalar potential stability.

|Spectrum|Central MI, MU in GeV|Inverse unified coupling|Interval log₁₀ MI|Interval log₁₀ MU|gR at MI|
|---|---|---:|---|---|---|
|Complex bidoublet and right triplet|5.140×10⁸, 2.680×10¹⁶|45.7265|8.349–9.101|16.121–16.712|.541–.593|
|With light right spinor doublet|1.736×10⁸, 2.561×10¹⁶|45.6745|7.831–8.685|16.092–16.698|.540–.594|

The [enclosures](box.log) cover the inherited five-error input rectangle, common κ from .5 to 2, ordered stages with each scaled log and their sum ≤7, and inverse couplings at least five. [box.py](box.py) iterates interval bounds on the two-loop integral equations for all solutions in that domain, including the R endpoint. A containing interval need not be attained. Its spinor lower MU endpoint extends below the frozen cut. Even enlarging to MU ≥1.23×10¹⁶ and MI ≤4.85×10⁸, keeping gR ≥.5, yields spinor maxima .086 and 17 GeV. At the spinor central solution and benchmark gR=.57 the corrections are .00847 and .805 GeV. The gauge re-evaluation supersedes the physical reviewer's illustrative old-scale estimates. We do not move any charged point between scales as a new fit.

Indices are 80, 84 with the spinor, and 80 with only singlet fermions. The asymptotic-freedom margin is $(152-I)/6$. Every arm fails a necessary mass, symmetry or splitting condition before testing all Yukawa and scalar flows or a new proton amplitude. A gauge-only running check cannot certify those conditions. Keep [the earlier aligned proton control](../LAW-0410/register.md) and [Super-K](https://arxiv.org/abs/2010.16098) separate. Scalar exchange, changed thresholds and nonunitary final-state sums preclude transfer to a new forecast. The 16 VEV sacrifices the gauge matter parity. A nonzero neutral Majorana entry with family-universal charges still forces $2(3r-3d)=0$ for a continuous generator, hence zero neutron charge in 0406. Without that assumption the old freedom remains.

## What the instruments measure

These are public necessary screens, not held-out evidence for a winning model. [DESI DR2](https://arxiv.org/abs/2503.14744) gives a 95% ceiling of .0642 eV with CMB under flat ΛCDM with three degenerate masses. A hierarchy, additional radiation or heavy nonthermal species changes the analysis. The cap defines our target. We do not apply a degenerate cosmology likelihood to sterile or GeV neutrinos. The recorded .10 operator norm is a design cut for three weak columns, not a universal experimental sterile bound. [Heavy-mixing fits](https://arxiv.org/abs/2306.01040) require mass and production assumptions.

[JUNO](https://arxiv.org/abs/2609.37895) uses 8,294 inverse-beta candidates in 207.2 live days at average baseline 52.5 km. The solar splitting is $(7.388\pm.078)10^{-5}$ eV². With Daya Bay input the atmospheric values are $+2.509^{+.027}_{-.025}$ or $-2.482^{+.025}_{-.026}$ in $10^{-3}$ eV². Even the individual three-error lower magnitudes are positive. For ascending squared masses i,j,k normal ordering needs j−i and k−i positive, inverted ordering needs k−j and j−i positive. The singlet double zero fails in either case. Correlation or common L/E calibration cannot turn an exact zero into the second frequency. This uses the three-light-state interpretation. It does not fit event-level efficiencies, backgrounds or the ordering odds.

The [86-digit diagnostics](neutral.log) use full complex SVD with reconstruction and orthogonality residuals below $10^{-60}$ in working units. At row 4 the shared block leaves only one state under the cap. Two of its heavier masses are .105132829 and .105132825 GeV. Their nonzero separation illustrates why an exact Dirac claim is unsafe. Row 8 also leaves one. Inverse singlets leave three, two zero. Spinor examples explicitly keep the old calibration only to isolate the insertion. The global bound applies at the recomputed scales. Mass cuts refer to singular values, not to rates of on-shell production.

At the frozen design points both rows fail for every mechanism, with the stronger all-fit exclusions independent of point weights. The [conditional measure](freeze.md) would have denominator $\sum_i \tfrac12 {\bf1}_{\rm pass}(i)$ per arm. It vanishes. No posterior, Bayes factor, predictive p-value or achieved next-release power exists for that measure. The [KamLAND-Zen](https://arxiv.org/abs/2406.11438) 28–122 meV range depends on nuclear matrix elements. Its proxy and the uniform rival remain unused. No new phase or octant score is taken from [T2K and NOvA](https://arxiv.org/abs/2510.19888).

## Measurement designs

[Reproducible sensitivity examples](design.log) take size .05 one-sided, a specified signed Gaussian shift, and 90% power. Required total standard deviation is shift divided by 2.926405. These are target precisions for future alternatives. Yield, efficiency, vetoed events and systematics must be folded in before claiming exposure power.

|Experiment and contrast|Required SD|Example SD and power|
|---|---:|---|
|[DUNE](https://arxiv.org/abs/2002.03005) or [Hyper-K](https://arxiv.org/abs/2505.15019), local phase shift 30° with fixed ordering|10.25°|10°, .912|
|Same experiments, .04 change in sin²θ₂₃ across octants|.01367|.015, .847|
|[LEGEND-1000](https://arxiv.org/abs/2107.11462) or [nEXO](https://arxiv.org/abs/2106.16243), 10 meV versus zero under light exchange|34.17 meV² in rate-equivalent units|50 meV², .639|
|DESI or Euclid, 20 meV separation in the sum|6.83 meV|10 meV, .639|
|Fixed 3.55 keV line for a 7.1 keV sterile species, shift $10^{-11}$ in halo fraction times sin²2θ|$3.42\,10^{-12}$|$5\,10^{-12}$, .639|

A [Chandra field](https://arxiv.org/abs/1905.00916) gave an illustrative $(2.3\pm1.8)10^{-11}$ mixing interpretation under halo assumptions. [XMM blank sky](https://arxiv.org/abs/2102.02207) constrains the decay scenario. The predicted flux would scale as column density times sterile fraction times radiative width divided by mass. No frozen mechanism supplies a viable abundance or line. An unknown energy requires a trials correction.

For one extra relativistic two-helicity species with a thermal distribution, $\Delta N_{\rm eff}=(T_s/T_\nu)^4$. Against [Planck plus BAO](https://arxiv.org/abs/1807.06209) $2.99\pm.17$ and reference 3.046, equal and half temperatures give pulls 6.21 and .70. This control requires the species still to be relativistic. An empty heavy direction in R alone says nothing about production. No survivor warrants a calculation of CP production, washout or baryon number. Plasma history and reheating are supplied.

## Review record

* B's [review #873](https://github.com/prabhatg/no-time-physics/pull/873) supplied the rank challenge. A separate mathematical reviewer used that matrix and the old register without a new likelihood or fit. [Exact examples](rank411.py) refute exact pairing and show sharp triangular cases. The weak projection and four-dimensional bound replace the stronger false claim.
* A physical reviewer used the previous charged table and potential, independently obtaining the angle argument, spinor normalization, central sign and adjoint loophole. [Physical note](phys411.md) retains the broad proof. We added the restricted domain, checked table endpoints against the inherited transcription, and recomputed the gauge thresholds. The analytic bounds, point replay and prior share the charged inputs, so they are not independent data.
* Scope checks caught two bookkeeping issues. The last gauge output is αU, not gU. A raw binary power of ten spoiled exact comparison of a charged-table unit. The final checker converts the specified decimal power exactly. No rejected points were removed. The limited result is for tree matching. A full radiative change in the charged identities or in the rank can invalidate it.

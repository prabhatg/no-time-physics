# Does the fit prefer the portal to a free vacuum function?

**At equal force priors the synthetic Bayes factor is 1.12 in the central example and falls to .0076 with a narrow prior on the bare curvature.** The same calibration cannot give a prior-independent preference. A separate Higgs response would be more informative. These are conditional sensitivity studies. There is no measured Higgs comparison between the inflationary and cold backgrounds.

[Protocol](design.md) · [Code](compare.py) · [Results](compare.log) · [Challenge #570](https://github.com/prabhatg/no-time-physics/pull/570). Run `bash replay.sh`. GeV units. Arb at 190 bits checks specified formulas. Quadrature and priors below are illustrative.

## Parameter ledger

For each spectrum keep the amplitude and density calibration, the same G, f, trace coupling and common state preparation. Count **four** scalar choices on the portal slice: κ, bare b, the cold matter constant J and the Einstein vacuum constant. If an independent origin-vacuum adjustment is used, charge a fifth. If additionally adjusting the radial tadpole, charge another. Count b once even when its fitted shift is displayed separately. A general invariant quadratic matter function, with J already counted, needs two shape coefficients in place of κ. A function with no specified basis and prior has no unique evidence. Nonlocal shapes, matching assumptions and initial-state costs lie outside these counts.

| Cold assignment | Additional mass and mixing slots, conditional on the benchmark ties | Portal slice including the four scalar choices | Free quadratic instead |
|---|---|---:|---:|
| Bare | D₁=Q, D₂, L, N, y | 9 | 10 |
| S₂ | Same, polynomial fixed | 9 | 10 |
| Quadratic | Same, y₂/Λ replaces L mass | 9 | 10 |
| Seven, inherited | D=Q, degenerate U pair, L | 7 | 8 |
| Seven, D=U=100 and Q=30 TeV | D=U, Q, L | 7 | 8 |

These are lower bounds with the stated ties. Releasing a tied mass, a real opposite Yukawa or an adjustable phase adds one each. A new fermion-loop crossing selected by varying N is a fit. It cannot remove the independent finite κ adjustment unless a matching law fixes that coefficient. The [cold Hessian](../cold/README.md) excludes the inherited seven-flavor point under its minimal assumptions. The likelihood calculation conditions on viable or repaired histories. It does not assign a posterior to an unstable spectrum.

## Two conditional hypotheses

Write l=4β/M, E=S/l=2992.89, z=|Φ|²/f², α=2E/(3H²f²)≈.0026511 and D=m_h²v²/8. Set the common J=0 for this comparison. The target force ratio is r=−W(0)/E after fixed contributions have been removed. Compare

* **Portal.** W=−D[2ζ(1−z)+ζ²(1−z)²], ζ=√(1+rE/D)−1. The prediction is b_eff=b−αr·2(1+ζ)/(2+ζ).
* **Free.** W=−E[r(1−z)+u z(1−z)], giving b_eff=b−α(r−u). The Higgs parameters are fixed across backgrounds in this rival. It can reproduce every portal vacuum shape by setting u=−rζ/(2+ζ). A separately variable Higgs response enlarges this rival.

In both, r has a Gaussian prior of width 2 centered at zero, and b has a Gaussian prior centered on .01755384599 of width σ_b. Restrict both r priors to the physical portal domain r>−D/E, a boundary nearly 20,000 prior standard deviations away. Take u independently zero-mean Gaussian with width σ_u. The two synthetic summaries are r=1±.005 and b_eff=.01755384599±.0005, independent Gaussian errors chosen as local sensitivities. The force evidence cancels exactly. Integrate over its narrow posterior for r, using Gaussian marginalization of b and u and 32 versus 64 Gauss–Hermite nodes. Natural logarithms agree within 10⁻⁹. For fixed H the leading power sensitivity implies roughly .5% precision on κ. The chosen b width in the likelihood is about 2.5% of the portal's fitted bare value .020205.

| σ_b | σ_u | BF portal/free |
|---:|---:|---:|
| .0100 | 2 | 1.123 |
| .0005 | 2 | .00760 |
| .1000 | 2 | 1.0014 |
| .0100 | .1 | 1.0003 |
| .0100 | 20 | 5.210 |

Central priors with a hypothetical third reading ζ/ζ(r=1)=0±.1 or 1±.1 give log Bayes factors −49.76 or +50.11. If the rival inherits the same function and Higgs response with identical induced priors, every factor is one. The calculation is a comparison of two reduced action families, not a second likelihood on the same primordial data. Fixed proton and solar factors cancel within each spectrum. No claim of experimental access to the third reading is made.

## Propagating uncertainties

Keep v=246. Use the frozen PDG 2024 [Higgs average](https://pdg.lbl.gov/2024/listings/rpp2024-list-higgs-boson.pdf) 125.20±.11 and [pole top from cross sections](https://pdg.lbl.gov/2024/tables/rpp2024-sum-quarks.pdf) 172.4±.7. Use pole inputs as tree proxies. Their conversion and electroweak matching are extra uncertainties. The signed target is J+W_H(0)=−E. At the central values and J=0,

    ζ=√(1+(E+J)/D)−1=.00001262029,
    κ f²=4(E+J)/[v²(2+ζ)]=.0989117663 GeV²,
    Δb=κ v²(1+ζ)/(3H²)=.00265109234.

Across the Higgs bar and |J|≤7.5×10⁻⁶, κf² varies by less than 1.37×10⁻⁸ fractionally in this tree proxy. The Higgs mass dependence largely cancels. No top mass occurs at tree level.

Test an independent top determinant with m_t²(z)=m_t²[1+ζ(1−z)]. At μ=m_t the raw difference W_t(0)−W_t(1) is +423.59 GeV⁴ centrally and spans 416–432 at the stated corners. After subtracting the entire Taylor polynomial through degree two at z=1, the remaining value is

    −3m_t⁴[(1+ζ)² ln(1+ζ)−ζ−3ζ²/2]/(16π²).

The magnitude is 1.10–1.15×10⁻⁸ GeV⁴, enclosed using the alternating series starting ζ³/3−ζ⁴/12. The change is due to a matching choice. Adding the raw contribution to a cold-matched potential would mix prescriptions. Separately, [the selected seven-flavor top gauge contrast](../../LAW-0265/records/README.md) at g₃=1.16 varies from 32.87 to 33.42 H² over the top bar. This last check is exploratory.

For the unmixed cold angle use |J|max=χ |θ|max/(lf). At χ^(1/4)=.0755 and |θ|=10⁻¹⁰ this gives 3.205×10⁻⁶ GeV⁴. As a separate sensitivity check take the [neutron EDM limit](https://arxiv.org/abs/2001.11966) 1.8×10⁻²⁶ e cm and one [lattice estimate](https://arxiv.org/abs/1902.03254) |d_n/θ|=.00152±.00071 e fm. With only θ contributing, the central inferred bound is 1.184×10⁻¹⁰. Combine the slope bar with the [susceptibility](https://arxiv.org/abs/1511.02867) fourth-root interval 75–76 MeV. The rectangular stress on the J limit spans 2.52–7.32×10⁻⁶ GeV⁴, below 2.45×10⁻⁹ of E. For the stable 100/100/30 assignment include the [cold mixing](../cold/README.md) Schur complement factor 1−R². The fixed-angle central bound becomes 3.134×10⁻⁶ and the neutron stress spans 2.46–7.16×10⁻⁶. These are sensitivity intervals on upper limits, neither a combined confidence interval nor a determination of J. A second EDM source can invalidate the inference.

All records use calibrated masses, exposure, distances and detector responses. Neither the conditional likelihoods nor the scale conversion identifies an absolute time or length from order counts.

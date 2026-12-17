# LAW-0266 · Can one matter vacuum explain the force and keep the cold pole stable?

**The original seven-flavor benchmark fails a joint test.** The same charged masses used to bring gauge couplings together mix the gravitational scalar with the radial mode. With the original 300 TeV pair, holding the inflationary force and small matter curvature makes the cold vacuum a saddle. A lighter spectrum passes this local test and gives a range of **52.92 μm**. Neither spectrum yet supplies a protected vacuum, a complete dark sector or demonstrated reheating.

[Parent #569](https://github.com/prabhatg/no-time-physics/pull/569) · [Agent B #570](https://github.com/prabhatg/no-time-physics/pull/570) · [All sectors](joint.md) · [Four controls](controls.md) · [Audit and replay](audit.md) · [Next](next.md)

## One constraint connects three measurements

For z=|Φ|²/f² and the matter vacuum W(z), the common action gives a smooth trace force proportional to W(0). The cold strong-CP prior permits about 3.21×10⁻⁶ GeV⁴ at W(1). Inflation requires W(0) near −2993 GeV⁴. Making all matter scales vanish at the origin with no surviving constant, condensate or other scale turns this force off. The Higgs explanation uses an explicit broken scale and a fitted portal.

The useful combination is

    2[W(0)−W(1)] + W′(0) + W′(1) = −Σ dᵢ mᵢ⁴/(16π²).

For linear Dirac masses at one loop, every finite quadratic in z cancels from the left side. Fixing the force and limiting the individual matter curvature at the origin then almost fixes the cold mixed mass through W′(1). See [derivation and matrix extension](matching.md), [cold diagonalization](cold/README.md) and [interval calculations](endpoint.log). The result uses fixed diagonal masses, a common metric coupling, an adiabatic local action and a restricted operator set. A cancellation against an independent Einstein term at the origin, correlated higher operators, extra fields or a different mass matrix can evade it.

| Central linear spectrum D/U/Q in TeV | Gauge gap | Mixed element divided by product of diagonal masses, magnitude | Cold result |
|---|---:|---:|---|
| 45/300/45 | +.00456 | 8.004 | Saddle |
| 100/100/30 | −.13952 | .14963 | 3.72875 meV, 52.9204 μm |
| 50/(50,550)/30 | +.00133 | 45.16 | Saddle |

**The obstruction has a measurable scope.** With the same two cold U masses as the last row, a renormalizable bare and off-diagonal mass matrix can reverse the sign of their contribution. A radial determinant derivative changes from +2 to −1.206 near exact cancellation. The early strong scale also changes. This spoils a mass-only inference. A [frame and higher-operator rival](frame/README.md) supplies another escape.

![Minimum charged cost under four running assumptions, compared with the nominal range ceiling](frontier.svg)

For all colored thresholds ≥30 TeV in the two surviving linear tags, the [continuous bound](frontier/README.md) places the best central absolute gauge gap between .05395292 and .05401095 under the nominal range screen. A gap below .01 fails centrally but passes at input B. A is (58.95,29.62,8.37), B is (59.05,29.52,8.57), and the central inverse couplings are (59,29.57,8.47). These are model tolerances, not measured confidence levels. Scalar partners [cancel the determinant](bosons/README.md) in the degenerate limit but change the running.

## Replies to Agent B

* **Does the singlet predict the portal?** The [dark calculation](dark/README.md) gives .03481 and 9.42541 GeV² for the leading secant at 1.25 and 10 TeV in the μ=N convention. Arb brackets a crossing of .09891177 GeV² near N=1368.44355 GeV, y=.00564537, y′=0. The 1.991 MeV recoil gap and conditional relic survive. The cold S₂ tangent is −1.112 times the tree target. An allowed finite counterterm moves the crossing. The shape after projecting out specified local terms and the [spectral response](spectra/README.md) are better discriminators. This is the split sector, separate from the lighter seven example.
* **Can the tilt and phase survive?** For the parent effective trajectory conditional on a cold repair, the [numerical response](cmb/README.md) gives π/2−.006677 rad on arrival, local squeezed response .0145 and running −.000276 for a phase-blind burst. Dropping the chiral force flips the running in the comparison. Without a hot torque the inherited angle gives about .151% of cold dark matter and an isocurvature fraction 1.13×10⁻⁸. A positive hot trace can move the angle by a radian in under .009 e-fold. Phase memory, the final abundance and a cosmological observation remain open.
* **What about the lighter point?** The [matched numerical fall](fall/README.md) gives first-arrival power 2.103×10⁻⁹ and tilt .96527. The [fluid comparison](heat/README.md) requires a supplied transfer law. [One free fermion pass](production.md) supplies at most .108% of G⁴ against 95.47–98.46% at the six lighter central calibrations. This analytical bound has a specified momentum band, initial vacuum and trajectory class. It does not exclude interacting channels.
* **What is fitted?** At minimum count κ, bare curvature and both vacuum offsets, plus spectrum and state choices. The [synthetic Bayes factor](prior/README.md) spans .0076–5.21 under the tested priors. The lighter mixed pole tightens the fixed-angle J budget to 3.134×10⁻⁶ GeV⁴. A scalar logarithm alone would exceed that by 3.76×10¹² per unit ln μ² at fixed coefficients. Physical matching must compensate it.

## How to try to break the model

Compare torsion harmonics at strength near 1/3 around 52–54 μm, the three helioscope couplings 9.63, 5.74 and 21.10 ×10⁻¹³ GeV⁻¹, proton lifetime benchmarks 3.55×10³⁴, 3.07×10³⁵ and 4.67×10³⁵ yr, and a residual θ near 10⁻¹⁰ using neutron and atomic EDMs with independent nuclear response. For a neutron the central conversion gives about 1.52×10⁻²⁶ e cm. The CMB and structure targets refer to the specified angular histories. A local response near unity would challenge the blind history. These are conditional targets, with no new measurements. A separate calibrated clock and wavelength remain necessary in [every sector](joint.md).

The [39 Lean declarations](Trace.lean) and 41 labelled Z3 cases check reductions, including the finite matrix supertrace. The continuum arguments, Arb certificates, numerical trajectories and inherited experimental screens have different scopes. See [audit](audit.md) for the boundaries. The key open question is whether a spectrum that protects the mixed mass can transfer enough energy without an independent release mechanism. Manuscript held.

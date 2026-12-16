# What do LEP2 data already exclude?

[Plan](plan.md) · [Interference control](interference.md) · [Lean](Limits.lean) · [Z3](checks.py) · [Arb scores](rate.log) · [Replay](replay.sh)

**Conditional exclusion.** Both 53.93618 GeV and 88.34784 GeV common masses fail the published long-lived colorless unit-charge track benchmarks and the prompt sequential charged-lepton interpretation with decay to a light neutrino and W or W*. The general integrated current floor alone cannot establish exclusion across arbitrary lifetimes, filters, branching fractions and detector acceptances.

## Production and normalization

Adopt the [LAW-0210 five-group filters](../../LAW-0210/stability.md), with full retention of each new row from its pair threshold through LEP energies. Use the rounded mass brackets in [rate.py](rate.py), including ±.00001 GeV. The first common mass uses zero bare A fraction. The second is the critical positive bare fraction in the direct model. These two specific examples differ from the arbitrary-filter family. Assume five degenerate groups with distinct final species, each containing one unit Dirac fermion and two unit complex scalars. At center-of-mass energy E, s=E², use β=√(1−4m²/s) above threshold and zero below. Divide by the ideal massless photon-exchange cross section σ₀=4πα²/(3s). The standard unpolarized Born vector and scalar currents have integrated factors β(1+2m²/s) and β³/4, respectively. They follow from the angular factors 2−β² sin²θ and β² sin²θ/2 with common β and normalization to the integral of 1+cos²θ. Thus R_new=7.5β. Use fixed α=1/137.036 and the SI definitions of h,c and the electron volt, giving 389379372.17 pb per GeV⁻². All mass and energy scales, phase convention, luminosity and calibration are supplied.

No running, ISR, FSR, beam spread, selection, altered weak vertices or destructive interference is included in these tree numbers. A separate integrated check allows an arbitrary complex vector Z amplitude relative to the photon, with electron chiral factors v=10u−5 and w=10u assuming .20≤u=sin²θ_W≤.30. The vector contribution in photon units is (|1+vz|²+|1+wz|²)/2 ≥(v−w)²/[2(v²+w²)] ≥25/26. Final axial terms add nonnegative rate after full symmetric integration, as the parity-odd interference integrates to zero. This floor assumes negligible electron mass and no further amplitudes. It does not give a detector-level floor. An extra exchange current can interfere differently.

## Published pair searches

[OPAL, hep-ex/0305031, section 5 and Fig. 3](https://arxiv.org/pdf/hep-ex/0305031#page=13) combines LEP energies assuming precisely the spin-dependent s-channel energy shapes above. At 206.6 GeV the largest quoted 95% upper limits across the relevant mass ranges are .024 pb per spin-half and .028 pb per spin-zero signal. Use the weaker scalar number from the discussion of Fig. 3, including the efficiency dip around the lighter benchmark. The search assumes colorless non-strongly-interacting particles stable on detector scales, with lifetime above 10⁻⁶ s sufficient. Compare **one** species independently to each envelope.

| m in GeV | Dirac pb | Dirac / cap | Scalar pb | Scalar / cap |
|---|---:|---:|---:|---:|
| 53.93618 | 1.97201 | 82.17 | .31558 | 11.27 |
| 88.34784 | 1.44013 | 60.01 | .07079 | 2.53 |

Both benchmarks are excluded under those search assumptions. To evade even the loose one-species envelope would require the effective rate relative to that benchmark to fall to at most 1.218% or 1.667% for one fermion, or 8.873% or 39.56% for one scalar, respectively. These ratios combine any production suppression and relative detector transfer. They are not absolute efficiencies. Combining species with identical acceptance would tighten the constraints. A genuine recast needs the efficiency versus energy and topology and the correlated likelihood. The collaboration also excludes its charged-lepton benchmark below 102 GeV.

[L3, hep-ex/0107015, Table 2 and event simulation](https://arxiv.org/pdf/hep-ex/0107015#page=8) gives a 95% lower mass limit of 100.8 GeV for sequential charged leptons decaying to a light νW, including the sub-W region in the search. The simulated interval begins at 50 GeV. Both masses fail this benchmark. For the associated stable neutral decay the 101.9 GeV limit requires splitting >15 GeV with neutral mass >40 GeV. This condition cannot hold at 53.93618 GeV. At 88.34784 GeV it can apply for a neutral mass from above 40 to below 73.34784 GeV. Compressed, displaced and alternative decay modes require independent studies.

## What if the final state is classified as hadronic?

[Combined LEP report, section 3 and Table 3.4](https://cds.cern.ch/record/1516169/files/CERN-PH-EP-2013-022.pdf#page=45) gives σ(qq)=17.316±.212(stat)±.083(syst) pb at nominal 207 GeV against 17.482 pb from ZFITTER. It specifies .26% theory uncertainty separately. The signal uses √(s′/s)>.85, corrected to full angular acceptance, with initial-final radiation interference subtracted. It counts a specified fermion-pair channel, not every electromagnetic final state.

Model the unfolded additional rate as f σ_new, f≥0. In a single-point two-error diagnostic assume unchanged SM prediction and luminosity and add errors in quadrature. The ceiling on a positive contribution is data−SM+2σ, giving .28934 pb experimentally, .29833 pb including theory rounded upward, or .51491 pb adding all errors linearly. This is a sensitivity calculation, without confidence-level reinterpretation.

| m in GeV | R_new(207) | New pb | f ceiling including theory | f ceiling linear |
|---|---:|---:|---:|---:|
| 53.93618 | 6.4011 | 12.9750 | 2.300% | 3.969% |
| 88.34784 | 3.9069 | 7.9193 | 3.768% | 6.502% |

The maximal-acceptance rival f=1 fails decisively. With only the stated Z freedom and otherwise unchanged effective transfer the quadrature ceilings become 2.392% and 3.918%. A zero-transfer rival survives this reading even at positive production. Branching fractions, migration between categories, altered luminosity, loop corrections to visible channels and selection are not fixed by electric charge. The normalized transfer f is defined after unfolding and need not equal a geometric efficiency.

## Does the logarithmic bound force a LEP signal?

The [older floor](../../LAW-0210/charge/README.md) applies to five fully induced unit groups with masses ≥45 GeV, shared filters per group, and the specified stress and current constraints. The new logarithmic mean R over 130–207 GeV exceeds 3.27779. This floor does **not** apply to the positive bare-fraction 88.35 GeV rival. For the two specific sharp filters, integrate R d log s using 15(atanh β−β) to find means 5.5364 and .91389.

For ideal uniform logarithmic coverage the original lower bound gives a photon-only mean in excess of 6.6440 pb using σ₀(207) throughout as a conservative lower factor. For coverage fraction c, with unit acceptance there and zero elsewhere, the captured contribution to the full mean is bounded below by σ₀(207) max(0,3.27779−7.5(1−c)). At c=.9 this is 5.1238 pb and at c=.5 it is vacuous. The inequality follows by charging each omitted interval the maximum R=7.5. A finite list of ideal point readings has zero logarithmic measure and permits filters changed at those points with all integrals unchanged. Real beams and radiation broaden coverage. An inclusive bound needs the actual radiation and acceptance kernels, energy scan, uncertainties and a joint fit. No unconditional LEP exclusion follows from the mean alone.

**Evidence.** Published observations and limits are external. [Lean](Limits.lean) proves the omitted-signal, acceptance and impossible-splitting implications on integer ticks. [Z3](checks.log) checks algebra and a blind-channel witness. [Arb](rate.py) encloses the model scores at stated inputs. Duration comes from the background lifetime assumption. Length comes from detector geometry and momentum calibration. A fundamental metric remains admissible.

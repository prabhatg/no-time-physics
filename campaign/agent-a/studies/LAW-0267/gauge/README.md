# The scalar partner charges decide the gauge test

**At 100/100/30 TeV the full charged partner spectrum removes the gauge crossing below the reduced Planck scale.** At fixed one-loop mass cancellation only two of 36 whole-pair assignments pass the stated two-loop gauge test. One uses fully sterile scalars. The other retains gauge charges for D and L only, and has a different proton benchmark.

[Design](design.md) · [Running](match.py) · [Checks](match.log) · [Hybrid test](hybrid.md) · [Enumeration](hybrid.py) · [Interval results](hybrid.log) · [Mixed pole](pole.py) · [Enclosures](pole.log). Run `bash replay.sh`.

## Representations and thresholds

Keep one Dirac D and two U at 100 TeV, two Q at 30 TeV and L at 1.1 TeV, all linear. For each Dirac multiplet of dimension d, include either two complex scalars of the same and conjugate representations, or 2d complex gauge singlets. Match their squared masses to the common fermion m²z exactly. The two choices have identical one-loop vacuum spectra at zero gauge background. Sterile copies do not share the gauge interactions and have no symmetry here enforcing equal masses beyond this approximation. An independent neutral multiplet internally matched to its own fermions cannot cancel the original charged determinant.

Use the [LAW-0266 scalar additions](../../LAW-0266/bosons/README.md) and its [integrator](gauge.py) and [interval equations](interval.py) with central inverse couplings (59,29.57,8.47) at 91.19 GeV. One conjugate pair adds 2Tᵢ/3 at one loop and Tᵢ[8Cⱼ+δᵢⱼ 4C_adj,i/3] at two loops. Include leading top running and continuous threshold matching. Omit extra Yukawa feedback, higher-loop and finite matching corrections. Below, μ is the first crossing of x₁ and x₂, xᵢ=1/αᵢ, and gap=x₃−x₁. Lifetimes assume the [parent vector operators](proton.py), including the same matrix elements, flavor structure and vector mass equal to μ.

| Charged pairs | Final b₁,b₂,b₃ | One-loop gap | Two-loop μ in GeV | Two-loop gap | Conditional τ in yr |
|---|---|---:|---:|---:|---:|
| None | 43/6, 3/2, −7/3 | −1.050 | 1.34068×10¹⁶ | −.13952 | 3.06559×10³⁵ |
| L | 221/30, 11/6, −7/3 | +.964 | 3.08341×10¹⁶ | +2.11264 | Fails gap |
| D,U,U,Q,Q | 17/2, 7/2, 0 | −.148 | None | — | No matching scale |
| All | 87/10, 23/6, 0 | +2.147 | None | — | No matching scale |

All colored partners give Δb₃=+7/3 and a vanishing high-scale one-loop color coefficient. At two loops x₁−x₂ decreases throughout yet ends at +.31709 for color-only and +1.28982 for all charged partners at M=2.435×10¹⁸ GeV. Arb checks derivative signs in the integration boxes and endpoint differences, with Taylor orders six and eight. For L only, a formal vector proxy in the log has no successful three-coupling interpretation. The sentinel 999 denotes no crossing. The lifetime evaluation is numerical.

**Exploratory exhaustive check.** Vary the charged pair counts through {0,1}×{0,1,2}×{0,1,2}×{0,1} in D,U,Q,L order. All other copies are sterile. At order seven Arb encloses each crossing and gap or the terminal positive difference, checking monotonicity. Only (0,0,0,0) and (1,0,0,1) pass μ≥10^15.5 GeV and |gap|<.25. D+L gives μ in (1.55189,1.55193)×10¹⁶ GeV, gap in (.13297,.13301) and vector lifetime 4.40352×10³⁵ yr. These assignments are exhaustive only for the discrete choices and inputs above. Threshold refits or further states change the result.

## Which records move?

* **Force.** Keep [the origin matching](../../LAW-0266/matching.md), J=0, the same diagonal masses and |W′(0)|≤19817.319 GeV⁴. After pairing, 2I=0 instead of −C. Thus W′(1)=2E−W′(0), E≈2992.89 GeV⁴. The absolute normalized mixing is below 7×10⁻¹⁶. The range at nominal strength 1/3 returns from 52.92042 to 52.32466 μm. If both endpoint slopes and values are independently held fixed, another term must restore 2I=−C. In that case the pole does not move. At fixed susceptibility the separation .59576 μm requires a combined Gaussian range uncertainty below .199 μm for a three-sigma comparison. Varying χ^(1/4) between 75 and 76 MeV alone gives 51.638–53.025 μm in the paired model, overlapping the unpaired band. Joint calibration is necessary.
* **Light coupling.** No added scalar contributes to the fermionic chiral anomaly. E/N=8/3 retains |g_aγ|=5.737×10⁻¹³ GeV⁻¹, with 5.430–6.045×10⁻¹³ from the inherited [1.92±.04 subtraction](../../LAW-0264/scale.py). The paired mass is 3.77120 meV. Conversion searches also need the halo fraction or solar flux. No doublet splitting follows from the new scalars.
* **Collider.** In the all-charged example Q-pair threshold is 60 TeV. At a 100 TeV proton machine this requires parton fractions with product ≥.36, beyond a 14 TeV machine. Neither gauge survivor has Q scalar partners carrying color. D-pair threshold in the hybrid is 200 TeV. Charged L partners have 2.2 TeV pair threshold. Near degeneracy and decay operators determine tracks and acceptance. The [common soft-shift stress](../charged/window.log) gives cold gaps far below a MeV, conditional on its subtraction. Pair kinematics alone guarantee no discovery. Detector times and lengths are externally calibrated, leaving the record-equivalent metric rival open.

A paired one-loop log cancellation leaves the additive vacuum offset and gravitational subtraction undetermined. Gauge and thermal breaking still require explicit matching. No protection of the cosmological constant or relic abundance has been established.

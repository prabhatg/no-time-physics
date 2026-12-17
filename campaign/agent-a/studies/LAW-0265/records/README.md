# The Higgs background leaves a spectator even when all new masses vanish

**A broken electroweak phase restores an independent hard scale through the top.** At the conventional Higgs background, two selected gauge terms in the seven-flavor model leave a three-point residual of **29.84 H²** under ±1% changes of the Higgs background squared. When the Higgs vanishes, this particular cost disappears along with the assumed low-flavor threshold history. This is a sensitivity test of specified diagrams. It is not a bound on the total renormalized mass.

[Design](design.md) · [Additional test](top.md) · [Python](compare.py) · [Results](compare.log) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/568). Run `bash replay.sh`. The cutoff, gauge and width numbers use Arb at 150 bits. Their physical premises are analytical. Marginal likelihoods use both closed forms and numerical quadrature. No new data were acquired.

## What is the tuning cost?

Use the [parent masses](../../LAW-0264/controls.md) and [seven-flavor example](../../LAW-0264/flavors.md). Hold H²=1555850⁴/(3 M²), f²=.938272 M, M=2.435×10¹⁸ GeV and B=16π². Compare with tree magnitude .052662 H².

* **Explicit log.** For a Dirac mass yX, the [MS-bar one-loop term](https://arxiv.org/pdf/hep-ph/0111209#page=12) is −d y⁴ X⁴[ln(y²X²/μ²)−3/2]/B. Both its curvature at zero and its explicit log derivative there vanish. Bare, S₂ and quadratic L masses also have zero one-loop origin curvature in isolation. This calculation ignores other fields in the fermion matrix. A heavy mixed block changes the conclusion, as in [LAW-0264](../../LAW-0264/spectral.md).
* **Power sensitivity.** B's m⁴/(B f² H²) estimate gives 12319 at m=1100 and crosses .052662 at 50.02 GeV. This is a dimensional stress with the hard scale set equal to the cold mass and multiplicity omitted. For a spherical cutoff Λ, differentiating −2d ∫ d⁴p/(2π)⁴ ln(1+y²X²/p²) instead gives −4d y²Λ²/B. At Λ=45 TeV use Σ d y²=3ℓ² for the three parent controls with ℓ=2.0071×10⁻¹² and [15(45000)²+6(300000)²+2(1100)²]/f² for seven. The magnitudes are .001882 and 3.887×10¹³ in H² units. These are scheme and input dependent. The latter corresponds to a residual fraction 1.35×10⁻¹⁵ if canceled to the benchmark. This is neither a probability nor a measured tuning.
* **Vary the Higgs background.** The exploratory extension beyond [the top design](top.md) includes weak vectors. Work at fixed couplings and μ on three backgrounds v²(1−r), v², v²(1+r) with r=.01. For a term C=A+D s+K s ln(s/μ²) with s proportional to v², the best common affine removal leaves |K|s times J=[(1+r)ln(1+r)+(1−r)ln(1−r)]/4. The second difference cancels the affine terms, and equal alternating errors attain this minimum. Keep all signs until after taking the sum.

The [mixed gauge result](../../LAW-0263/matching.md) gives K_t=192(2g₃⁴)Σ yᵢ²/B³ for s=m_t². Each Dirac color fundamental carries index 1/2, giving 8/4=2. Sum once per weak component. Use [5(45000)²+2(300000)²]/f² or ℓ². The top is treated as an X-independent spectator at each fixed v. Its central mass 173 GeV is a benchmark input. With g₃=.8,1,1.16, seven gives respectively 7.55,18.43,33.37 H². The three other models give less than 2×10⁻¹⁵ H² for this term. These numbers measure only the response from species massless at the origin with a nonzero linear Yukawa.

Use the [parent conserved-current FFV expression](../../LAW-0263/matching.md) 2 y² w s[14−12 ln(s/μ²)]/B². With z=(g²+g′²)v²/4, c²=g²/(g²+g′²), s_W²=1−c², the log coefficient multiplying z is

    K_EW = −24/B² Σ_multiplets y² d_color
           × [c²g² 1_doublet + (g²+g′²) Σ_components (T₃−Q_em s_W²)²].

At v=246 GeV, g=.65, g′=.36 this gives −3.534 H² in signed contrast for seven. Combining with the top term at g₃=1.16 gives +29.839 H², about 567 tree units. Extrapolating these fixed coefficients, their sum would meet the tolerance at v≈10.33 GeV or cancel at g₃≈.662. A different spectrum, running, higher orders, electroweak mixing, additional operators or nonlinear matching can alter the comparison. Neither the fixed-coupling continuation to tiny v nor perturbative color dynamics there is controlled. In the strict symmetric limit the explicit s ln s terms go to zero. Do not add this comparison to the cutoff stress or to diagrams matched at separate scales.

## Shared measurement ledger

Use the two [running and lifetime rows](../../LAW-0264/proton/proton.log) with leading operator evolution. Recompute lifetimes with the [same vector model](../../LAW-0264/proton/README.md). Measured currents are not implied by a crossing. All columns after E/N are conditional model outputs.

| Control | E/N | Photon magnitude in 10⁻¹³ GeV⁻¹ | Solar signal relative to bare | Gauge crossing in 10¹⁵ GeV | Electron pion partial lifetime in 10³⁴ yr | Cutoff stress / H² |
|---|---:|---:|---:|---:|---:|---:|
| Bare | 2/3 | 9.63 | 1 | 6.148 | 3.548 | .001882 |
| S₂ | 8/3 | 5.74 | .126 | 6.148 | 3.548 | .001882 |
| Quadratic | 14/3 | 21.10 | 23.07 | 6.148 | 3.548 | .001882 |
| Seven | 8/3 | 5.74 | .126 | 14.753 | 46.737 | 3.887×10¹³ |

The full seven-flavor value is below B's rough fourth-power extrapolation. The neutrino to electron pion ratios are .3542 and .3483 for the two spectra. In the first three controls take m_D=m_Q, m_L, m_D₂, m_N and y_N as five additional continuous choices relative to a reference without these masses, or four if m_N is fixed in advance. A bare opposite Yukawa is held zero. For quadratic, y₂/Λ replaces one mass. The minimal seven-flavor spectrum uses three independent cold masses m_D=m_Q, m_U and m_L with pair degeneracies imposed. The condensate, F, initial orientation, family mixing, scalar profiles, stabilizing operators and matching assumptions cost additional information. These counts are conditional bookkeeping. The comparisons below fix these inputs and do not marginalize the underlying models as complete theories.

At seven flavors one possible decay texture uses PQ-neutral Dᶜ, Uᶜ and Q, with charges carried on the opposite chiralities. Allow q H† Dᶜ, q H Uᶜ and Q H uᶜ in left-Weyl notation, contracting weak indices to singlets. Assign the two copies in each repeated representation to independent ordinary families. Baryon number can be conserved. For one open massless channel Γ=κ²m/(32π) at κ=10⁻⁸ gives lifetimes 1.47×10⁻¹¹ and 2.21×10⁻¹² s at 45 and 300 TeV. These small widths allow hadronization. Flavor constraints, bound states and transport are untested. Zero mixings with independent conserved species numbers make a stable colored rival with identical one-loop gauge running, so decays require a real assumption.

The three parent controls retain the conditional 1.991 MeV inelastic gap and 355–359 MeV charged splitting. Seven lacks the singlet. Stable unsplit neutral L has a vector Z current, making the [parent recoil protection](../../LAW-0264/controls.md) unavailable. Its thermal abundance alone would not make it viable. Allowing L to decay or adding a splitting mechanism changes the model. The axion is still present, with abundance undetermined.

## Evidence conditional on the current and calibrations

Use the zero candidates of [Super-K Table IV](https://arxiv.org/pdf/2010.16098#page=12), summed effective exposure 5.66104×10³⁴ proton years. For the [mixed-chirality pion amplitude](https://arxiv.org/pdf/2111.01608#page=21) use w=W/W₀ Gaussian with mean one and standard deviation d=√(.015²+.020²+.025²)/.159=.22236. With k=M_X/μ_meet and amplitude coefficient C, the predicted signal is s w² where s=exposure × C²/(τ₀ k⁴). A common fixed background cancels. Gaussian integration gives

    Z₀ = exp[−s/(1+2sd²)]/√(1+2sd²).

Conditional on this null, w has mean 1/(1+2sd²) and variance d²/(1+2sd²) for fixed k,C. For further counts integrate the Poisson polynomial against the jointly tilted Gaussian. Use a single w for both exposures. Independent Hermite integration checks the formula. No published exclusion threshold enters the likelihood. Detector and operator matching uncertainties remain.

| Prior | BF seven/S₂ with existing null | ln BF seven/S₂ with null and 0 future | 3 future | 8 future |
|---|---:|---:|---:|---:|
| k=C=1 | 3.765 | 4.538 | 1.358 | −5.628 |
| log k uniform over k=.7–1.5, C=1 | 2.820 | 2.726 | .524 | −2.409 |
| No vector current | 1 | 0 | 0 | 0 |

Future counts are synthetic for a complete second exposure five times as large and known background .6. This is an example, not an official detector forecast. The null gives unit Bayes factors among the three parent controls. The measurable combination includes C w/k², so independent high-scale matching matters.

For independent illustrative solar outcomes follow the [same photon design](../../LAW-0264/controls.md). Per complete window the probability of K events is Poisson with mean 3+4h[(E/N−z)/(2/3−1.92)]⁴ for common h uniform on [.8,1.2] and z uniform on [1.88,1.96]. The calibrated force target is unchanged. No solar observation enters. Sum the resulting log evidence and the existing proton null log evidence at k=C=1.

| Synthetic solar K | ln BF bare/bare | S₂/bare | Quadratic/bare | Seven/bare |
|---|---:|---:|---:|---:|
| 3 | 0 | 1.385 | −64.219 | 2.710 |
| 7 | 0 | −1.323 | −54.694 | .003 |
| 95 | 0 | −70.706 | 148.464 | −69.381 |

Quadrature with 48 and 96 points per uniform dimension agrees within 10⁻¹⁰ in log evidence. Seven and S₂ are exactly degenerate on this photon record. Missing windows do not count as zeros. Both experiments require externally calibrated exposure and geometry. A fundamental metric can reproduce their joint record law.

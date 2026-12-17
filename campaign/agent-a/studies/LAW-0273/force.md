# The force is close to the measured limit

[Inputs](knots.py) · [Arb calculation](force.py) · [Outputs](force.log)

With unit winding, χ=(.0755 GeV)⁴ and f²=.938272 M GeV, the matched angular pole has mₐ=√χ/f=3.771204 meV. The corresponding gravitational scalar has coupling β=1/√6 in reduced Planck units. If it is this same pole, with no mixing, screening or composition dependence, the Yukawa potential relative to Newton is α exp(−r/λ) with **α=2β²=1/3 and λ=ℏc/mₐ=52.32466 μm** in mass-energy conventions. An extra mass or mixed pole changes this identification.

## Lee et al. and two conventions

Checked [Lee et al. Fig. 5, page 4](https://arxiv.org/pdf/2002.11761#page=4). The absolute curve in the lower panel at .0523 mm is visually about .4, and its α=1 crossing is 38.6 μm. Their 52 μm apparatus separation is a different quantity. For a quantitative reading reuse the [LAW-0262 transcription](../LAW-0262/force/knots.py) of [Lee's dissertation Table 11.4](https://hdl.handle.net/1773/45542). The institutional PDF was inaccessible on this pass. At 50 and 56 μm the absolute limits are .419 and .300. The positive Δχ²=6.17 endpoints are .494 and .350. These are two summaries of one experiment.

| Conditional model | Range μm | Absolute 95% limit | Positive contour | Ratio of absolute limit to 1/3 |
|---|---:|---:|---:|---:|
| Matched | 52.32466 | .36646 | .43024 | 1.0994 |
| Leave N alone unpaired | 52.32466 | .36646 | .43024 | 1.0994 |
| Unpaired tower including N | 52.92043 | .35444 | .41568 | 1.0633 |

Log-log interpolation puts α=1/3 below both limits. Linear interpolation gives .37289 for the matched absolute limit. At χ^(1/4)=75–76 MeV the matched range spans 51.64–53.02 μm and the most restrictive interpolated absolute limit is .35239. For the unpaired tower that limit is .34051. Monotonicity alone leaves the absolute endpoint between .300 and .419, straddling the prediction. Arb certifies the interpolation arithmetic, with no claim of a new confidence interval. A dedicated likelihood evaluation or tighter measurements near this range would be valuable.

Use [LAW-0266](../LAW-0266/matching.md) with J=0, separately fixed radial mass, W′(0)=2E and W(0)=−E. The allowed origin adjustment then makes W′(1)=−C where C=Σd m⁴/(16π²) for unpaired Dirac species, half that for N. A positive cold block requires C<P=3.85012×10¹⁹ GeV⁴. The interpolated absolute strength limit further requires C/P below about .250. The N log alone costs 5.54×10⁻⁷ P, the entire unpaired Dirac tower .14963 P. These zero-Higgs mass-function estimates isolate the hard determinant. A selective mismatch in a strongly mixed Higgs sector requires its own matching. The local budget does not fix today’s matter offset or cancel the mixed Higgs response. This is why a finite tolerance remains a real alternative.

### Conditional odds

Take equal prior odds for two fixed matched and tolerance-only points, fixing all nuisance inputs including the radial diagonal. Approximate the conditional likelihood by exp[−(χ²min(λ)+(α−αfit(λ))²/σ²(λ))/2] using the same table. Interpolate χ²min linearly in log range and the positive best fits and errors in log-log. The matched point has χ²≈275.41, the wholly unpaired one ≈275.70. **Point posterior odds are about 1.15 to 1** in favor of matching on this torque summary. Straight lines give 1.14. With just the N mismatch the ratio is effectively one. These numbers are conditional on the profile approximation, with no nuisance integration. No evidence for supersymmetry itself follows. The graded and unpaired models have no specified measures on soft contacts, thresholds, reheating, halo histories or additional light states. The .25 gauge test is a tolerance, and the synthetic field realizations are not independent observational evidence. Joint model odds would require those missing distributions.

## Which vacuum energy sources the axion?

Keep the distinction V=U+A⁴W+V_QCD with A=exp(β ImΦ/M). J=W(1) is the relaxed, trace-coupled matter vacuum in this convention. A constant moved between U and W changes the angular source while leaving the value of the total at A=1 unchanged. An explicit contribution from hidden breaking that couples through A must also be counted. The tuned small total cosmological constant does not determine J. If the whole observed density 2.5×10⁻⁴⁷ GeV⁴ is assigned to J, then

    θ ≈ −β f (4J+ρ−3p)/(Mχ)
    θ_vac ≈ −7.80×10⁻⁵²,     |d_n|_θ ≈ 1.19×10⁻⁶⁷ e cm.

The sign follows the specified coupling and ignores a bare CP offset. Use the [previous lattice conversion](../LAW-0272/axion/README.md) with large hadronic uncertainty. The old 1.52×10⁻²⁶ e cm is a conditional value at |J|≈3.205×10⁻⁶ GeV⁴. Other phases and CP sources are unconstrained here. Neither value is a mandatory prediction.

A cold material source enters through its **trace**, with only one power of A for conserved nonrelativistic particles. The uniform infinite-medium estimates are −3.36×10⁻²² at 10 g/cm³ and −1.68×10⁻⁸ at 5×10¹⁴ g/cm³ with p set to zero. In a uniform sphere the central response relative to infinite matter is 1−(1+R/λ)exp(−R/λ), by integrating the static Yukawa Green function. It is only .264 at R=λ. Spatial structure matters in the laboratory. Pressure, dense QCD, composition and in-medium susceptibility make the neutron-star value an illustration only. The neutron EDM of a free particle should not be inferred from a density inside a star. A spin-dependent force needs its own pseudoscalar nucleon matrix element and geometry.

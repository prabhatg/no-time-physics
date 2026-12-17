# What changes with Dirac gauginos?

**A finite supersoft mass can coexist with an enormous cost in the local coefficients and an acceptable subtracted vacuum contrast.** With feedback on the scalar thresholds we find a one-loop meeting, but lose the parent light scalar spectrum. Vanishing supersoft scalar masses cannot be inferred from gauge unification alone.

[Design](design.md) · [Projection](projection.py) · [Bounds](projection.log) · [Feedback protocol](feedback.md) · [Solver](feedback.py) · [Fits](feedback.log) · [Contrast](finite.py) · [Intervals](finite.log)

## Mechanism and an isospectral challenge

Use the [LAW-0273 field list and inputs](../../LAW-0273/gauge/README.md), adding one chiral adjoint per gauge factor. Use one adjoint Weyl fermion paired with each gaugino by a Dirac mass m from a hidden D term. No Majorana or supersymmetric adjoint mass. Call the total real and imaginary adjoint masses R,I. For a visible scalar with Casimir C, the light-external-field result of [Fox, Nelson and Weiner, Eq. 2.12](https://arxiv.org/pdf/hep-ph/0206096#page=7) gives

    a = Δm² = C α m² ln(R²/m²) / π .

Sum independently over the three factors. This is a leading finite threshold in a specified matching scheme. Its logarithm replaces the ordinary Majorana gauge contribution used in LAW-0273. It does not remove independent soft terms, two-loop adjoint effects or higher operators.

For a gauge charge density J, include (gJ+2m Re A)²/2 and the extra quadratic (R²−4m²)(Re A)²/2. Integrating out Re A rescales the D quartic by 1−4m²/R². A nonnegative quartic from this interaction alone requires R≥2m. Then a≥Cαm² ln4/π. A negative isolated quartic need not destabilize the full theory with other positive interactions. Also R²+I²−4m² is the adjoint mass supertrace per gauge index. Requiring zero supertrace and I²>0 contradicts that nonnegative quartic condition. The boundary I=0 has an extra light scalar.

Compare (R,I)=(2m,m) and (m,2m). The gauge steps of these two real adjoints are identical as a multiset. The second choice sets a to zero but gives a D quartic coefficient −3. A new quartic of at least three times the original strength can compensate this in the isolated channel. Both spectra have positive adjoint supertrace m², so neither is automatically protected at higher loops. The tree D response distinguishes them. This swap preserves the **full** gauge running only if independent contacts hold all other masses fixed.

## Continuous one-loop exclusions

Keep the fermion masses D,U,U,Q,Q,L at 100,100,100,30,30,1.1 TeV. In the fixed test the two scalar partners per pair are matched at those values after arbitrary scalar mass compensation. In the mobile test they may occupy any step from Z=91.19 GeV to the crossing μ. Clip heavier steps at μ. Use the parent x=α⁻¹ input (59,29.57,8.47) with box half widths (.05,.05,.10). Require x₁=x₂ at 10^15.5 GeV<μ≤2.435×10¹⁸ GeV, |Δ|=|x₃−x₁|<.25 and all xᵢ>5 throughout. The bound uses only necessary crossing conditions. Let G be the larger wino or gluino Dirac mass.

| Exotic scalar steps | Adjoint scalars | G floor central, GeV | G floor across box, GeV |
|---|---|---:|---:|
| Fixed | Free | 6.9177×10¹¹ | 5.7068×10¹¹ |
| Fixed | 2:1:1 or swap | 7.3109×10¹² | 6.2286×10¹² |
| Mobile | Free | 583957 | 483636 |
| Mobile | 2:1:1 or swap | 1.8209×10⁸ | 1.5660×10⁸ |

These are lower bounds. To reconstruct them set p=2π, t=ln(μ/Z), h=ln(G/Z) and x=q−b t/p+Σdⱼ ln(Mⱼ/Z)/p. Here b=(11.2,10,7). The vector q adds the fixed exotic threshold logs to x(Z) with the [parent increments](../../LAW-0273/gauge/README.md), or two thirds of those increments when only the fermions are fixed. Keep the parent MSSM sfermion, Higgs and higgsino columns. The wino and gluino Dirac columns are (0,8/3,0),(0,0,4), with (0,1/3,0),(0,0,1/2) for each corresponding real adjoint. The bino and its partner carry no adjoint index. For each weight w below,

    5 Σw + (w₁+w₂)/4 < w·x ≤ w·q + (A t + B h + C ln 2)/p .

| Same row order | w | A | B | C |
|---|---|---:|---:|---:|
| 1 | (−45,27,62) | 0 | 320 | 0 |
| 2 | (−55,33,58) | 0 | 400 | 40 |
| 3 | (−10,6,16) | 26 | 80 | 0 |
| 4 | (−10,6,16) | 6 | 100 | 10 |

This follows by replacing each free log with t for a positive coefficient and zero otherwise. The paired adjoint scalar logs are bounded by h and h+ln 2 for rows 2 and 4. Use t≤ln(M/Z) with the Planck cap M and maximize w·q over the input box. Arb encloses the constants after exploratory linear optimizations suggested the weights. Z3 checks the four linear exclusions, three algebraic exclusions and two SAT controls. For any successful mobile 2:1:1 solution with G active, α≥1/60 at the threshold follows conservatively from the SM slopes. Taking just G>10⁸ GeV and C≥3/4 for the quark doublet gives a>5.51×10¹³ GeV² in the positive, leading formula.

**Constructive counterterm control.** Choose both Dirac masses μ/2, R=μ and I=μ/2. Set the three families of up-singlet and charged-lepton singlet sfermions at one mass m₀ and all other free MSSM thresholds at μ. At the central inputs solve p q=(8.7,23/6,0)t+(1.4,0,.5) ln(μ/m₀)+(0,3,4.5) ln 2+p x. Arb gives μ=6.48683×10¹⁶ GeV, m₀=9.85754×10¹² GeV, xᵢ=14.3060. The x₁−x₂ slope stays negative on these steps and the inverse couplings are concave, so this is the first meeting with perturbative endpoints. Exchanging R and I keeps it if masses are recalibrated. This construction spends independent counterterms, and tests the inference from gauge data alone.

## Feeding the finite masses back into the fit

For the exploratory 2:1:1 numerical fit generate the three families' sfermion masses √a and exotic scalar masses √(a+m_f²) directly from the threshold formula, determining αᵢ(mᵢ) self-consistently. Keep extra Higgs and higgsino masses together at H. The 25 pairs of bino and H inputs in the log each leave one continuous degree of freedom when fitting the wino, gluino and crossing. A least-squares search chooses the wino, then holds it fixed while refining both crossing equations and three matching equations to 10⁻⁹. Fixed-point iteration independently reproduces the three α⁻¹ values to 10⁻⁷. Test the sign of x₁−x₂ at every earlier step. Two fits have steps outside the assumed interval. Other fits with a hierarchy between Dirac masses are diagnostics only because some external scalar masses need not be light relative to every threshold.

For bino=H=10¹⁵ GeV the fitted wino and gluino are 1.92142×10¹⁵ and 9.97163×10¹⁴ GeV. The first crossing is μ=1.91554×10¹⁷ GeV at x≈17.45687. All generated matter masses are below the smallest Dirac mass, with the heaviest about .274 times it. The asymptotic mass formula, sharp steps and equality of the gauge and adjoint interaction couplings are approximations. Halving or doubling the wino gives x₁−x₂≈+.581 or −.692 at the original μ. Swapping adjoints and dropping all induced masses would leave the perturbative domain before that μ. With unit mediation coefficient m=D_hidden/Λ and Λ≥m, this example needs D_hidden≥3.69×10³⁰ GeV². If compensated solely by −3w²M² in a flat vacuum with positive D_hidden²/2, it requires w≥6.18×10¹¹ GeV. Maintaining tiny anomaly-mediated or other Majorana contributions is an additional model requirement.

## Subtracted vacuum control

At zero Higgs background and fixed a take a Dirac fermion with squared mass t z where t=m_f², and two complex scalars at a+t z. Apply [LAW-0266's endpoint combination](../../LAW-0266/matching.md) 2I=2[W(0)−W(1)]+W′(0)+W′(1). For u=a/t the result per representation of dimension d is

    2I = d t² [η(u)−1]/(16π²),
    η(u) = 2∫₀¹ z(1−z)/(u+z) dz = 1+2u−2u(1+u) ln(1+1/u).

For u>0, 0<η<1/(3u). Thus heavy scalar shifts saturate the contrast at the unpaired value while local terms can grow arbitrarily large. [Arb](finite.log) compares two subtraction scales, a large quadratic deformation and the analytic integral on the rounded fit. The vectorlike tower excluding N gives 2I=−5.76087×10¹⁸ GeV⁴, or −.149628 P, including only +.67026 GeV⁴ from the heavy partners. The pre-adjustment origin slope scale coefficient is 8.53×10³⁷ GeV⁴ per log, 4.30×10³³ times the parent allowance. This discrepancy measures what the independent local matching costs. The calculation uses constant soft masses, neglects supergravity backreaction, z-dependent gauge matching, Higgs mixing, thermal effects and higher loops. It does not predict the physical vacuum on its own.

Both duration and length remain background inputs. A metric rival with identical records survives. Run bash replay.sh in this directory using the parent dependencies.

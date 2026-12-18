# Real charges in the continuum benchmark

The one-loop fermion estimate from [B #599](https://github.com/prabhatg/no-time-physics/pull/599) reproduces at **76.590** for the zero-momentum inverse fine-structure constant, about 44% below 137.036. Including gauge fields and the Higgs puts the answer between **32.660 and 34.045** under these four prescriptions. The singlets that can fill the electromagnetic deficit still fail the weak and color sign tests.

[Forecast](design.md) · [Additional challenge](extension.md) · [Code](content.py) · [Arb and Z3 results](content.log) · [Lean](Signs.lean) · [Axioms](Signs.log)

## Scope and assumptions

Independent challenge to a simultaneous α–G prediction, following the continuum control of LAW-0279. The charge conventions, normalized priors and B's first result were shared. This Wilsonian heat-kernel exercise assumes a conventional continuum SM spectrum and Lorentz invariant regulator. Its coefficients cannot be attributed to a specific lattice walk. Neither a chiral gauge construction on that lattice nor a UV completion at these energies has been derived. All masses, charges, particle multiplicities and the weak-field effective action are inputs. The cosmological term has a separate subtraction. Assume four Euclidean dimensions without boundaries, ℏ=c=1, zero bare Maxwell and Einstein terms, a common proper-time cutoff and a background-field calculation. The gravitational quadratic divergence is especially regulator and contact dependent.

Representative [PDG](https://pdg.lbl.gov/2025/listings/particle_properties.html) and [CODATA](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) inputs in GeV are charged leptons (.00051099895069, .1056583755, 1.77693), up-type quarks (.00216, 1.27, 172.5), down-type (.00470, .0935, 4.18), W 80.37, Z 91.1876, Higgs 125.2, unreduced Planck mass 1.220890×10¹⁹. The quark inputs mix conventional running light/heavy quark thresholds with a nominal top mass, with no pole-mass interpretation for confined light quarks. Three neutral Weyl neutrinos enter as massless here. The reference inverse charge is 137.035999177. Rounding inputs does not imply measurement-level theoretical accuracy.

## Signed coefficients

Use the background-field traces for a Laplace-type operator −(∇²+E), with linear coefficient tr(E+R/6) and flat quadratic gauge coefficient tr(E²/2+Ω²/12). See [Vassilevich](https://arxiv.org/abs/hep-th/0306138) and [Calmet, Hsu and Reeb](https://arxiv.org/abs/0803.1836). The real scalar has curvature trace (1/6−ξ)R. A Weyl field has trace −R/6 before its Grassmann sign. A vector in Feynman gauge has trace (4/6−1)R, and its complex ghost subtracts 2R/6. In units of a minimally coupled real scalar the signed counts are therefore 1−6ξ, 1 and −4. Equating to −R/(16πG) gives

    D = 4(1−6ξ)+45−4×12+2n = 1−24ξ+2n
    1/G ≈ K Λ² D/(12π).

Here n counts extra Dirac singlets, K is the mean squared cutoff multiplier. Sharp uses one cutoff Λ, mixed averages the full integrals with Λ/2 and 2Λ, giving K=17/8. Both have zero mean log multiplier. At ξ=0 and n=0 the cutoff is 7.4962×10¹⁹ GeV sharp or 5.1424×10¹⁹ mixed. Conformal ξ=1/6 gives D=−3 and fails. The sign is fragile. The bound ξ<1/24 applies at n=0 with no other curvature terms. Curvature of the Higgs potential and spontaneous-symmetry-breaking effects beyond the free determinants are omitted.

For a threshold x=m²/Λ² the exact factors are Λ² exp(−x)−m² E₁(x) in gravity and E₁(x) in charge. In the massless limit the former is Λ². At minimal coupling the exact check groups three broken vector generators each with one Goldstone and net weight −3, nine unbroken generators each −4, and the physical Higgs +1. The script brackets a gravity root within relative 10⁻²⁷ of the leading formula for n=0 and n=14 at 1 TeV in both regulators. It checks the free-quark electromagnetic integral at that leading scale to 10⁻²⁸. Reported scans and evidence refer to the leading large-cutoff model.

Write L(m)=ln(Λ²/m²)−γ_E. A Dirac fermion contributes N_c Q² L/(3π) to A=1/α(0). For the charged vector pair, tr Ω²=−4F² and tr E²=4F² per complex vector, hence the gauge coefficient is 5/3 in the heat trace. Two ghost scalar subtractions add 2/12 and one Goldstone subtracts 1/12, giving 7/4. The bosonic log determinant gives −7 L(W)/(4π) in A. Equivalently the gauge and ghost beta weight −22/3 combines with the charged scalar +1/3. Do not add another Higgs charge. See the [vector loop check](https://arxiv.org/abs/1109.1785) and [SM coefficients, Eq. 4.5](https://arxiv.org/abs/0809.0800). The coefficient of the common logarithm is (4×8/3−7)/(4π)=11/(12π). At sharp cutoff, ξ=0, the lepton, five free quark, top and W contributions are 30.914, 37.498, 11.410 and −45.776. Removing the entire bosonic sector also changes D to 45, giving B's 76.590.

## Threshold and evidence checks

For the alternate threshold, replace five free quark logs by a matched contribution

    137.035999177 Δα_had^(5)(M_Z²) + 11 [L(M_Z)+5/3]/(9π).

The first term is an externally normalized inverse-coupling difference from the [lattice determination](https://doi.org/10.1103/r2cx-tl7s) .027821(34)(35). This uses a fixed reference electric charge to undo the published normalization of the hadronic correlator. Treat the matched test as conditional on that external subtraction. The second term matches to free massless quarks above M_Z. The 5/3 is minus the integral of 6x(1−x) ln[x(1−x)] over [0,1] in the real part of the high-energy vacuum polarization. Neglect higher-order QCD, power corrections and finite electroweak matching beyond these stated terms. Independent quadrature of the quoted hadronic uncertainties gives .00669 in A. Regulator change shifts A by .220 and this threshold change by 1.165. These are scenario differences, with no statistical coverage assigned.

| Prescription | A | ln evidence ratio σ_A=1 | σ_A=5 |
|---|---:|---:|---:|
| Sharp, free | 34.0454 | −5298.70 | −208.97 |
| Sharp, matched | 32.8803 | −5419.38 | −213.79 |
| Mixed, free | 33.8255 | −5321.38 | −209.87 |
| Mixed, matched | 32.6603 | −5442.31 | −214.71 |

Use y=ln(Gm_e²) uniform on [−130,−80] for both hypotheses. The alternative has independent A uniform on [0,300]. Gaussian discrepancy widths are σ_y=.01 and the indicated theory tolerances. With a=11/(12π), d=A_obs−A_pred(y_obs), v=σ_A²+a²σ_y², integrate the normal density for d at variance v times the probability of the y interval under a normal of mean y_obs−d a σ_y²/v and width σ_y σ_A/√v. Divide by the matching prior width and by the free-model evidence including both normal truncations. Doubling the free A width adds about ln 2 to the entries. These conditional odds quantify this idealized extrapolation. They cannot validate perturbation theory near a vanishing bare stiffness.

## Can an extension rescue this?

Recalibrate gravity for every multiplicity. At 14 new equal-mass Dirac fields at 1 TeV the required extra sum of charge squares is 13.284–13.600. Integer unit-charge copies at exactly 1 TeV miss by more than one inverse unit throughout the scan. Allowing the mass to vary produces the following fitted common masses in GeV.

| Extra copies | Sharp free | Sharp matched | Mixed free | Mixed matched |
|---|---:|---:|---:|---:|
| 13 | 466 | 306 | 295 | 194 |
| 14 | 6594 | 4455 | 4201 | 2838 |
| 15 | 65361 | 45326 | 41844 | 29018 |

At fixed n, the exact leading-log solution rescales trial mass m by exp[3π(A_pred−A_obs)/(2n)]. Two numbers constrain a signed quadratic cutoff combination and a logarithmically weighted charge sum. Masses, representations, regulator and bare terms cannot individually be inferred. The examples use colorless, weak-singlet, vectorlike Q=1 fields. Their decay and mixing parameters are unspecified, so no universal collider exclusion follows.

**Independent obstruction.** Under the stronger all-groups zero-bare premise, one-loop β(g)=b g³/(16π²) has b₂=−22/3+4+1/6=−19/6 and b₃=−11+4=−7 above the SM thresholds. Extrapolating down from zero inverse couplings gives negative inverse couplings. Singlets change neither sign. Conversely start with the [weak-scale](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf) approximate hypercharge inverse 98.4 at M_Z, conventional Q=T₃+Y. Run with b_Y=41/6 up to the new mass then 41/6+4n/3. The nominal pole in all twelve fits falls between 2.0×10¹³ and 1.25×10¹⁴ GeV, far below the corresponding cutoff. This diagnoses loss of perturbative control. No exact pole or exclusion of a different interacting UV theory is inferred.

**Verification.** Lean checks four algebraic implications. Z3 checks the gravity and gauge signs plus outward integer bands for the discrete catalogue, with four UNSAT and one SAT. Arb bounds the stated arithmetic and conditional Gaussian integrals at 192 bits. The field-theory inputs, matching prescriptions and physics interpretation remain analytical assumptions. Run `bash replay.sh`.

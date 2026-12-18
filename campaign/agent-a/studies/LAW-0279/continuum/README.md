# What a positive continuum determinant would predict

**Separate physical challenge.** Replacing the complete walk sea with ordinary continuum Dirac fields gives two positive induced kinetic coefficients. Calibrating the cutoff on gravity, eight equal electron-mass fields of unit charge give inverse fine-structure constant **87.714**. No integer from 1 to 48 matches 137.036 to within one unit under any of three specified schemes. The continuum calculation discards the walk's quasienergy pairing. It is a counterfactual low-energy completion with a separately supplied UV prescription. Its coefficients cannot be assigned to the original walk.

[Design](design.md) · [Arb and Z3](checks.py) · [Results](checks.log) · [Lean](Coefficients.lean) · [Axioms](Coefficients.log)

## One determinant and one cutoff

Use four-dimensional Euclidean geometry without boundaries, weak slowly varying sources, ℏ=c=1. The Dirac fields have a conventional vacuum and a common positive mass m. The unit connection in ∇+iA fixes the charge convention. The bare F² and R terms vanish by assumption. Absorb the constant vacuum term separately. We do not predict the cosmological constant. For conventions and method see [Vassilevich, sections 3 and 4](https://arxiv.org/abs/hep-th/0306138) and [Visser on induced gravity](https://arxiv.org/abs/gr-qc/0204062).

The parity-even fermion determinant gives +½∫ ds exp(−m²s) Tr exp(−sP)/s starting at Λ⁻² with P=−(D²+E), E=−R/4+iγ^{μν}Fμν/2. Strip off (4πs)⁻² and the volume measure. The coefficient linear in s is tr(E+R/6)=−R/3. At second order the pure gauge part is tr(E²/2+ΩμνΩμν/12)=2F²/3 from tr E_gauge²=2F² and tr Ω_gauge²=−4F². A four-component Dirac field already includes particle and antiparticle. No extra charge-conjugate factor appears.

Match to −R/(16πG)+F²/(4e²). Let N count charged fields, fN the total including neutral fields, and x=m²/Λ². Then

    1/e² = N E₁(x)/(12π²),     1/G = fN m² J(x)/(6π),
    E₁(x)=∫ₓ∞ exp(−t) dt/t,    J(x)=exp(−x)/x−E₁(x).

These are local terms only, for external momenta and curvature scales safely below m. The sharp scheme has f=1. The mixed regulator averages the two determinants with cutoffs Λ/2 and 2Λ, each applied to both terms. The sterile case adds one identical neutral field per charged field and keeps the sharp regulator (f=2). This changes a loop count without specifying the sterile density.

## Eliminate the cutoff

Use A=1/α=4π/e² and y=ln(Gm²). Define K as the mean squared cutoff multiplier, equal to 1 for sharp and sterile and 17/8 for mixed. Their mean log multiplier vanishes. For the stipulated input range the joint relation is

    A = N [ ln(6π/(f N K)) − y − γ_E ]/(3π) + ε,      0 < ε < 10⁻²⁶.

Analytically, set u=ln(Λ²/m²), u₀=ln[6π/(fNK)]−y. The gravity equation has a unique root because J decreases strictly in x. At u₀ the leading term K exp(u₀) equals the target. All x entering the determinants are below 10⁻³² on [u₀,u₀+10⁻²⁸], with 77<u₀<133. Using 0<E₁(x)+γ_E+ln x<x, the difference between 1/x and J(x) is positive and below 150. Raising u by 10⁻²⁸ increases the averaged leading term by more than 150 everywhere. Hence the root is in that interval. Substituting gives the displayed error. Arb checks the constants and the gravity brackets at the observed center. Lean checks the reduced trace and matching algebra, elimination and scale symmetry. The determinant, analytic bounds and probability construction are outside Lean.

The [2022 CODATA table](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) gives m_e=.51099895069(16) MeV and the unreduced Planck mass 1.220890(14)×10¹⁹ GeV. Thus Gm_e²=1.75181×10⁻⁴⁵ using rounded central inputs. Compare with [A=137.035999177(21)](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv). This diagnostic assumes electron-mass fields with equal unit charge. It has no Standard Model thresholds or higher-loop corrections.

| Charged count | Scheme | Gravity-calibrated Λ in GeV | 1/e² | A |
|---:|---|---:|---:|---:|
| 1 | Sharp | 5.301×10¹⁹ | .89006 | 11.185 |
| 8 | Sharp | 1.874×10¹⁹ | 6.98005 | 87.714 |
| 8 | Mixed | 1.286×10¹⁹ | 6.92914 | 87.074 |
| 8 | Sterile | 1.325×10¹⁹ | 6.93323 | 87.126 |
| 12 | Sharp | 1.530×10¹⁹ | 10.42899 | 131.055 |
| 13 | Sharp | 1.470×10¹⁹ | 11.28929 | 141.865 |

At N=8 with sharp cutoff, shifting Λ by factors .5 and 2 about the gravitational calibration moves A to 86.537 and 88.891. The inverse G moves from 1.491×10³⁸ GeV² to .373×10³⁸ and 5.962×10³⁸ respectively. These variations are sensitivities to explicit inputs. The two measured numbers constrain two combinations of species, masses, charges and regulator if the field content is left open. Their individual values are nonidentifiable. A tunable effective charge can absorb the discrepancy, as Z3 illustrates alongside three UNSAT catalogue checks. A simultaneous change of units m→m/r, ℓ→rℓ, G→r²G preserves both observables even under the extra identification Λ=1/ℓ.

## Conditional prior comparison

Use independent Gaussian discrepancies in y,A about the measured central pair. Both models have y uniform on [−130,−80]. For induced couplings this fixes a normalized gravity-matched prior on cutoff at each count. The free model takes independent A uniform from zero to B. The table reports **natural log evidence ratios** to that model. The widths are theory tolerances for this exercise, not measured errors.

| Scheme and count prior | σy | σA | B=300 | B=600 |
|---|---:|---:|---:|---:|
| Sharp, uniform 1–24 | .01 | 1 | −10.051 | −9.358 |
| Sharp, uniform 1–48 | .01 | 1 | −10.744 | −10.051 |
| Sharp, fixed 8 | .01 | 1 | −1211.462 | −1210.769 |
| Mixed, uniform 1–24 | .01 | 1 | −5.573 | −4.880 |
| Sterile, uniform 1–24 | .01 | 1 | −5.893 | −5.200 |
| Sharp, uniform 1–24 | .01 | 5 | +.117 | +.810 |
| Sharp, uniform 1–48 | .01 | 5 | −.576 | +.117 |
| Sharp, fixed 8 | .01 | 5 | −45.478 | −44.785 |

At fixed N write a=N/(3π), d=A_obs−A_affine(y_obs), v=σA²+a²σy². The likelihood integrated over y is the Gaussian density of d with variance v times the fraction in the y interval for a Gaussian centered at y_obs−d a σy²/v and width σy σA/√v, divided by 50. Average this over N. The free evidence is the product of the two Gaussian interval fractions divided by 50B. The log likelihood error from ε is bounded by 10⁻²⁶(1000+10⁻²⁶)/σA² since the affine residual is below 1000. Arb evaluates these formulas with outward rounding. At approximate measurement widths (.000023,.000000021) the conditional center can move far outside the prior, invalidating an initial interior check. Bounding the fraction above by one instead gives ln evidence ratio below −10⁶ for every tested case. This extreme idealization neglects theoretical error. Widening to five inverse-coupling units makes the prior choice decisive for the species mixture. No preference for a unified law follows.

Replay with bash replay.sh, or bash replay.sh --skip-lean. Four Lean statements, three Z3 exclusions and one SAT control accompany the independent Arb computation.

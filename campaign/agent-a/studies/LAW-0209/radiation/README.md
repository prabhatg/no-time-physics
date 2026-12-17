# Does the soft charge fix annihilation?

**Decision.** Both order-α QED rates pass the 1% diagnostic, conditional on the imported hard matching. A single fitted multiplier also passes. Measuring two rates to 1% separately cannot establish the spin dependence. A lifetime-ratio experiment separates these hypotheses while eliminating a common normalization. The old light bath fails more severely when its actual current density is used. Neither a Coulomb energy nor the complete quadratic photon kernel fixes the four-current amplitude.

Run `bash replay.sh` in the LAW-0208 environment. The initial [protocol](plan.md) and [pooled-ratio extension](ratio-plan.md) have separate hashes. Lean proves integer order and common-factor implications. Z3 certifies the minimax, positivity and threshold algebra. SymPy checks the two integration primitives. Arb encloses the declared formulas and finite tests. All numerical inputs are fixed decimals. No uncertainty in physical constants or omitted diagrams is included. No synthetic event is presented as observed.

## Hard matching

**Published analytical inputs, certified evaluation.** Use the LAW-0208 Coulomb wavefunction |ψ(0)|²=m³α³/(8π), binding mα²/4 and partial widths Γp⁰=mα⁵/2, Γo⁰=2m(π²−9)α⁶/(9π). With Thomson α=1/137.036 and a point Dirac electron, use Γi=Γi⁰ Ki where Ki=1+Ai α/π. The potential-region Coulomb ladder belongs to the bound state. In the photon-mass scheme the shared 2π/λ singularity in the coefficient is removed in matching. Charge conjugation excludes adding just one real photon to either allowed final state. The next pure-photon multiplicity enters at relative order α². This statement excludes conversions to matter, treated separately below.

* [Adkins, McGovern, Fell and Sapirstein, Eqs. 52–53](https://arxiv.org/pdf/hep-ph/0305251) give Ap=π²/4−5.
* [Kniehl, Kotikov and Veretin, Eqs. 21–23](https://arxiv.org/pdf/0806.4927) give the closed form for Ao. The implementation in hard.py evaluates Eq. 21 before checking Eq. 23. With r=3−2√2, ordinary polylogs at ±r, ±1/3 and 1/2 use power sums cross-checked against Arb. For Nielsen S(n−1,2;x) the term is H(j−1)xʲ/jⁿ, from expanding log²(1−x). Since H(j−1)≤j the absolute tail after 240 terms is bounded by |x|²⁴¹/(1−|x|). This gives Ao=−10.28661480862826224015016921099125318 to shown precision, consistent with the independent [Adkins amplitude integration](https://arxiv.org/pdf/hep-ph/0506213). Certification applies to the expression, including the literature's choice of constants identified partly by integer-relation searches. We did not prove that reconstruction from the loop integrals.
* Keep the [singlet measurement](https://doi.org/10.1103/PhysRevLett.72.1632) and [triplet combination](https://arxiv.org/pdf/0805.4672) used in LAW-0208. Rates below are per microsecond. Inputs for the conversion are m=510998.95069 eV, ħ=6.582119569×10⁻¹⁶ eV s from the previous [constants record](../../LAW-0208/sources.md).

| spin | tree | K | matched | measured | residual | residual / quoted error |
|---|---:|---:|---:|---:|---:|---:|
| para | 8032.503 | .99411723 | 7985.2493 | 7990.9 ± 1.7 | −.07071% | −3.324 |
| ortho | 7.211167 | .97610605 | 7.038864 | 7.0401 ± .0007 | −.01756% | −1.766 |

The triplet tree miss remains +2.430%. Both matched rates still miss the quoted experimental error. Theory truncation is absent from those normalized residuals. The physical benchmark requires higher orders for a precision comparison.

## Positive alternatives with the same soft inputs

In an effective Hamiltonian the loss operators have the form −i δ³(r) Σi Γi⁰ Ki Pi/(2|ψ(0)|²), with orthogonal spin projectors Pi. Positive Ki define independent inclusive cuts. At this order varying Ko by +10α/π leaves the singlet, Thomson coupling and real Coulomb binding unchanged and moves the triplet to 7.20637, a +2.362% miss. This is a Wilson-coefficient counterexample within the effective theory. A unitary microscopic completion also needs dispersive matching. The delta notation is perturbative and does not resolve the earlier unregulated real-contact instability.

There is also a microscopic obstruction at one loop. Compare additional Dirac species of the same mass and common filter, one of unit charge versus four of charge 1/2. Their contributions to the entire two-current kernel agree by ΣQ²=1. The four-current box scales with ΣQ⁴=1 versus 1/4. At the equal-mass threshold the annihilation class in [Adkins, Fell and Sapirstein, Table I and Fig. 1](https://arxiv.org/pdf/hep-ph/0003028) contributes −.8140573(3)α/π to the triplet width fraction per unit box. This gives a **numerical** .14182% difference in this component alone. The equal-mass illustration is a scattering coefficient. Neutral flavor mixing would also matter in an exactly degenerate atom. Matching the two-current kernel does not match gravitational particle counts or higher correlation functions. On-shell external photons use the soft residue. In a perturbative gapped bath a polarization insertion into a virtual one-loop vertex costs another loop, while an additional four-current amplitude can already interfere at order α. A passive quadratic bath alone supplies no such amplitude.

## Dressed radiation through the previous light spectrum

**Certified conditional calculation.** Keep the external electron as a probe of the old LAW-0207 light bath. Tower masses and widened radii come from LAW-0208 atom.log and pair/bright.log. For timelike s≤s₀=4m² let a=4M² with M the old light mass, v=√(1−a/s), k=a/s₀, c=4W/Z and Z=4π/α. The original light density is J=2Wv, including the scalar part of the complete multiplets. This differs from the Dirac-only J=2Wv(1−v²/3) in the older free-particle check. Use W=8 for all light groups and W=3 for the unit groups with the missing soft coefficient restored by a kinetic term.

Subtract the soft value in the inverse kinetic kernel and set b=√(1−a/t). The principal value reduces to c∫₀¹ b² db/(b²−v²). Thus the real part is R=1+c(1−v atanh v), and the cut gives I=πcv/2. Define H=1/(R²+I²). Replacing the light tops by infinity in this difference and dropping the heavy variation costs less than s₀/(2−s₀)+16s₀/[Z(.1−s₀)] <10⁻⁴², since all light tops exceed .1 and the heavy thresholds start at 2. R decreases to a value above .9. Multiplying the error by four bounds its effect on H.

The triplet one-photon annihilation potential 2πα/m² times |ψ(0)|² gives Γbath/m=α⁴ I H/2 from twice the absorptive part. The transverse bath weight is I H ds/(πs). The singlet two-body conversion kernel for one real photon and a vector of mass √s is 2(1−s/s₀), including both placements. It follows from the spin tensor and intermediate propagator in LAW-0208 pair/ps. Hence

    Γconversion/Γp⁰ = c ∫ₖ¹ (1−y) v H(v) dy/y,    v=√(1−k/y).

For H=1 this is c[(2+k) atanh v₀−3v₀], v₀=√(1−k). Acb integrates in v with midpoint k. Differentiating after this change leaves no endpoint term and bounds the absolute derivative by 2c/k since H<2 and 2v²/(1−v²)² ≤ d[v/(1−v²)]/dv.

| W | Γbath/Γo⁰ bare | dressed | Γconversion/Γp⁰ bare | dressed |
|---:|---:|---:|---:|---:|
| 3 | 1667.07 | 1723.67 | 2.65252% | 2.68254% |
| 8 | 4445.52 | 4862.79 | 7.07337% | 7.28966% |

The older free Dirac-only excesses remain. The test assumes a passive continuum with no confinement or double counting of probe loops. If all thresholds are at or above 2m, these real bath cuts close at the bound mass. No virtual matching follows from that kinematic fact. These partial rates omit double conversion and bound-state and radiative corrections.

## A discriminating test

**Certified.** Write a>b for measured/tree para and ortho multipliers. Matching only a misses the triplet by +1.89938%. The best common factor is 2ab/(a+b)=.985461886. Its worst relative miss (a−b)/(a+b)=.940755% passes 1% and fails .5%. This universal factor is a phenomenological normalization rival, with no microscopic derivation.

In each pair of independent exponential lifetimes define X=Γo⁰ To and Y=Γp⁰ Tp. Unknown common normalization cancels. Under QED P(X<Y)=Ko/(Ko+Kp), versus 1/2. The likelihood test has each error bounded by the Nth power of the single-pair affinity via the square-root likelihood ratio. The 1% bound needs 440828 pairs with this binary comparison or 330614 using X/Y, whose density is z/(1+zt)² at t>0, z=Ko/Kp. Its affinity against z=1 is √z log(z)/(z−1).

The follow-up uses U=ΣX/(ΣX+ΣY) with n samples of each spin. Under common normalization U has Beta(n,n) law. Under QED zU/(1−U+zU) has that same law. Classify U>1/(1+√z)=.50228547133 as QED. Both errors equal Iₚ(n,n) for p=√z/(1+√z). This is the upper binomial tail from n successes in 2n−1 trials. Adding two trials decreases it by P(n−1 successes) p(1−2p)>0. ratio.py sums by recursion with remaining ratio at most √z. The first n below 1% is **129511 pairs**, with errors .0100000551 at 129510 and .0099998157 at 129511. This is a minimum for this threshold protocol. No backgrounds, dead time, spin misclassification, missing events or higher-order corrections are modeled.

Durations here would be read from calibrated survival records. The exponential law uses background evolution and the length scale is supplied by the Coulomb Hamiltonian. A fundamental metric remains possible. No regulated microscopic derivation of all matching coefficients, stress and partial widths has been obtained.

# Spectral asymmetry and a replacement for local Landau counting

[Protocol](plan.md) · [Algebra](Eta.lean) · [Axioms](Eta.log) · [Checks](check.py) · [Output](check.log)

**An axial anomaly can change charge before there is a single level crossing.** Ignoring the vacuum part is unsafe. For smooth fields in a sufficiently large periodic box I obtain a conditional replacement bound, including vacuum charge and spatial zero modes. The resulting fraction delivered in the [LAW-0250 single-vector model](../../LAW-0250/bound.md) is at most **7.80×10⁻⁷** through 5200/m for the fixed field envelope below. This is much weaker than the earlier cell estimate, yet the benchmark requires 7,430 times more. This calculation is an internal adversarial review of that model. No new observation or claim of priority is made.

## A counterexample to particle-only bookkeeping

Use one massless Dirac field of vector charge e>0. Its spatial Hamiltonians for the two chiralities are D and −D, with D=σ·(−i∇−eA). With the symmetric half-occupation subtraction, a filled instantaneous sea contributes −η(D) to axial charge. Here η is the signed spectral sum analytically continued to exponent zero, excluding the kernel. Each nonzero eigenvalue of D supplies one filled and one empty Dirac state. At zero assign actual occupations relative to half filling. The sign convention takes positive E·B to increase axial charge. See the [axial anomaly and APS relation](https://arxiv.org/abs/2103.10654), [vacuum contributions to anomalous production](https://arxiv.org/abs/1812.08021) and [uniform eta estimates](https://arxiv.org/abs/2207.04811). The calculation below is specific to a flat spatial slice.

Put flux N=e B Lx Ly/(2π)>0 through a rectangular torus, with longitudinal twist a including −e A_z Lz/(2π). The [lowest Landau band](https://arxiv.org/abs/1806.08769) of D has eigenvalues 2π(k+a)/Lz with multiplicity N. Higher bands pair. Away from zero the [Hurwitz zeta identity](https://dlmf.nist.gov/25.11) ζ(0,b)=1/2−b gives η=N(1−2 frac a). Starting at a=1/2 and tracking the same occupied levels, each forward crossing supplies 2N in axial excitations. For a between adjacent integers the total is

    Q₅=−N(1−2 frac a)+2N floor a=N(2a−1).

Its derivative is the integrated e² E·B/(2π²). At a=3/4 the excitation count vanishes but Q₅=N/2. At 3/2 the initial instantaneous spectrum returns with 2N units of excitation charge. At the crossing itself the unpaired zero modes carry the continuous limit for the tracked state. This combines a vacuum control, a large gauge transformation and spectral flow.

For N=e=1, Lx=Ly=200 Lz the a=3/4 vacuum density divided by (B²/2)^(3/4) is 10.68, larger than 1.4. Longitudinal level counting by a continuum integral fails here. This is a kinematic counterexample to a bound based only on magnetic energy in arbitrary volumes. The initial flux, finite-size energy, preparation work and vacuum stress differ from the empty cosmological problem. No energy-conserving cosmological trajectory violating [the earlier conditional result](../../LAW-0250/bound.md) follows.

## A uniform estimate for smooth spatial fields

Fix an energy scale L. Assume each physical torus side times L is at least 20, and on the instantaneous spatial slice

    sup |eB| ≤ L²,      sup |curl(eB)| ≤ L³.

Take a smooth classical Abelian connection, any quantized flux and arbitrary flat holonomies. Normalize lengths by 1/L, absorb e in the connection and write b=curl A. Below, both field bounds are one. Let V be the rescaled volume. I derive

    |η(D)|/V < 2,       count(|D|≤1)/V < 1.

Here count includes exact zeros. These are intentionally loose constants. The smooth classical connection and free instantaneous massless Dirac spectrum are essential. The following heat estimates are analytical, with constants checked separately.

### Short heat times

On the universal cover let K be the kernel of exp(−tD²), g_t(r)=(4πt)^(−3/2) exp(−r²/(4t)), and 0<t≤1/4. The scalar [diamagnetic inequality](https://arxiv.org/pdf/2004.09782#page=2) and product formula with the bounded matrix potential −σ·b give the operator norm bound ∥K(t;x,y)∥≤exp(t) g_t(x−y). Choose radial gauge about the evaluation point 0. The line integral A(z)=∫₀¹ u b(uz)×z du gives z·A=0, |A|≤r/2 and |div A|≤r/3 at r=|z|. In this gauge

    D²=−Δ+P,    P=2iA·∇+i div A+|A|²−σ·b.

First put P on the free kernel in the Duhamel formula K−gI=−∫K P g. With source 0 the first derivative term vanishes. Conditional on endpoints 0,z, the intermediate Gaussian has mean of norm ≤r and variance sum ≤6s at total duration s. Therefore

    ∥K(s;z,0)−g_s(z)I∥ ≤ exp(s) s g_s(z) [1+(r+√(6s))/3+(r²+6s)/4]
                        ≤ 3 s g_s(z) [2+r/3+r²/4].

Next differentiate K=gI−∫g P K at target 0 using D. Write τ=t−s for the free leg. Integrate A·∇ by parts before differentiation. Apart from signs, the derivative gives a gradient of g_τ times the zero-order potentials and a Hessian contracted with 2A. Radial gauge cancels the zzᵀ term of that Hessian. Taking the spin trace costs at most two, giving a bound on the factor multiplying ∥K∥,

    g_τ(z) [2r+r²/3+r³/4]/τ.

For source 0, substituting g_s I for K inside this integral gives zero traced derivative. All scalar terms contain a single traceless Pauli matrix. The magnetic term integrates z·b(z) against a radial Gaussian, zero by div b=0 and integration by parts. Thus the previous **difference** estimate applies to the diagonal. This cancellation makes the eta integral converge with the explicit constant below.

The normalized product g_τ(z)g_s(z)/g_t(0) has covariance 2sτ/t per coordinate. Its first five radial moments are bounded by (3,6,19,60,225) times the corresponding powers of √τ, via the even moments and Cauchy. As √τ≤1/2,

    E[r(2+r/3+r²/4)²] ≤ 24√τ,
    |tr D K(t;0,0)| ≤ 3·24 g_t(0) ∫₀ᵗ s/√(t−s) ds < 2.156.

For image sources y≠0 use the uncorrected bound ∥K∥≤3g_s. For j=1,2,3 the scalar maximum yields r^j g_τ≤30 τ^(j/2) g_(2τ). Including the derivative of the free term, each image is bounded in absolute trace by

    (30+540t) t^(−1/2) (4πt)^(−3/2) exp(−|y|²/(8t)).

Unitary transition phases at source y do not affect this bound. The nonzero image exponential sum is ≤exp(−25/t) since the remaining sum is at most [(1+q)/(1−q)]³−1<1 with q=exp(−100). The entire image contribution is below 10⁻⁶. Translations of the gauge center give the same estimates at every point.

### Long heat times and excitations

Use η=∫₀^∞ Tr(D exp(−tD²)) dt/√(πt), justified at zero by the preceding cancellation and the spectral definition. The absolute contribution from t≥1/4 after summing each eigenvalue separately is bounded by Tr exp(−D²/4) using erfc(x)≤exp(−x²) for x≥0. Divided by V the heat trace is ≤2 exp(1/4) g_(1/4)(0) [(1+q)/(1−q)]³. The count through unit energy is at most exp(1/4) times that heat trace. [Arb](check.log) gives upper estimates 1.678 for the total absolute eta density and .593 for the count density in these units.

Restoring dimensions, Pauli exclusion permits at most two changes per Weyl eigenstate, including holes. Above energy L bound their number by excitation energy divided by L. Assuming the positive excitation energy density is at most total received density ρ,

    |n₅| ≤ 2 L³ + 2 L³ + ρ/L ≤ 5 L³    when ρ≤L⁴.

This requires a renormalized charge equal to the spectral sea plus those excitations, and energy with no large compensating negative subtraction. Vacuum polarization, time-dependent ultraviolet dressing and gravitational counterterms need a consistent treatment in any real application. Bare positive particle energy relative to an instantaneous sea can itself have a UV problem. The estimate is conditional on a valid finite split. It does not establish such a split in an interacting quantum gauge theory.

## Implication for cosmological work

Use [LAW-0250's shifted momentum identity](../../LAW-0250/bound.md) with R=0, zero initial charge and received density, nonnegative pressure and duration ≤5200/m. For G=1500 GeV, d=2π²G/(e²f), M=2.435×10¹⁸ GeV, f/M≥.0025, m=5 meV, .3≤e≤1, first hit ρ=z⁴G⁴ and zG≤L≤G,

    z⁴ ≤ 5 (L/G)³ D,   D=d[2(√2+5d)+3G²·5200/(mM)] < 1.57×10⁻⁷.

The spatial conditions must hold on **every** preceding slice with this common L. At L=G the ceiling is 7.80×10⁻⁷. If the field and box permit L≤2zG, cancellation gives z≤40D and a 1.52×10⁻²¹ energy fraction ceiling. At large z one can use L=G whenever it meets the same conditions. Small boxes, intense concentration or hard gradients can void the hypotheses. The main advantage is explicit control of the vacuum term even when spectral flow is present. It cannot restore a single-charge obstruction when the driver lies outside the span of the anomalies. Opposite gauge helicities with zero cross term remain a witness in the two-vector proposal.

## Verification

Run `bash replay.sh` and `bash replay.sh --skip-lean` with the parent environment. Nine Lean lemmas check spectral bookkeeping, algebraic factors, moment and first-hit inequalities. Five Z3 exclusions and three witnesses check rational reductions. Arb at 128 and 192 bits checks the displayed envelopes. The field-theory interpretation, kernel analysis, integrals and smoothness assumptions are outside those formal certificates. Time and distance use the supplied metric and torus sizes. A fundamental metric with identical records remains possible. No measured likelihood is inferred.

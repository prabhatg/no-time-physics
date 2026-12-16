# A third momentum tests passive gravitational response

[Forecast](plan.md) · [Dispersion forecast](bound.md) · [Lean](Spectral.lean) · [Axioms](Spectral.log) · [Exact and Z3 checks](disperse.py) · [Results](disperse.log) · [Contact](contact.log) · [Screening](screen.log) · [Phase](phase.log) · [Replay](replay.sh)

**An additional positive mediator cannot fix the LAW-0225 excess.** Replacing the original shear coupling with a filtered positive continuum can fit both inherited targets with stable quadratic transverse dynamics. A third momentum defeats even that model. More generally, if the dynamical propagator has an unsubtracted positive spectral representation, the two normalized shear differences obey a sharp inequality. The original five-mass benchmark violates it by a factor exceeding two.

These are internal consistency tests in an external 3+1 dimensional metric. They do not exclude the five-mass **matter response** as an external-source calculation. The failure arises on additionally demanding that its inverse kinetic operator be the whole propagating gravitational channel. Gauge-dependent propagators, subtractions, extra response terms or a different physical field definition can evade that premise. No gravitational observation is asserted.

## Normalization and the extra datum

Use ℏ=c=1, proper-time cutoff one and Euclidean squared momentum Q. With the [previous convention](../../LAW-0225/shear/README.md), let B=A(0), Q=k² and

    p(k) = [A(4Q) − 4A(Q) + 3B]/B.

The two targets are B*=8 log(2)/3 and p(.5)=.44392331348. Compare p(.25), using Q=1/16 and the already sampled 4Q=1/4. The [five-mass heat reference](../../LAW-0222/weyl/README.md) has complex scalar counts S=(64,0,84,0,2), Dirac counts D=(0,64,0,11,0) and squared masses x=(.5,1,2,4,8). Up to constant and linear terms, expand A(Q) with coefficients

    aₙ = (−1)ⁿ (n!)² Σ [Sᵢ + (2n+1)Dᵢ] xᵢ^(1−n)
         / [(2n+1)! n(n−1)(2n+3)]   for n≥2.

This follows by expanding (x+z) log(1+z/x)−z for z=Qv(1−v) and integrating the scalar and Dirac angular weights. For Q≤1, z/x≤1/2. After angular integration each species has alternating decreasing terms by the coefficient ratios. [Exact fractions and Arb](disperse.py) through order 80 with first-omitted-term bounds give **p(.5)=.44392331348164** and **p(.25)=.02969309008393**. This is a held-out comparison to the same model, not independent laboratory data.

## A sharp obstruction across allowed positive spectra

**Analytical.** Assume D(Q)=1/[Q A(Q)] has the form Z₀/Q + ∫dν(s)/(Q+s) with nonnegative weights, s>0, finite D(1) and 0<B<∞. Then Z₀=1/B by taking Q down to zero. For a finite sum, QD(Q)=Z₀+Σ Zᵢ Q/(Q+sᵢ) is increasing between its poles, with one real zero between adjacent poles and one between the rightmost pole and zero. This exhausts all zeros. The inverse A has positive residues at these zeros and a nonnegative limit at infinity. Thus A/B is an average of s/(s+Q) plus a constant represented by mass at s=∞. The s in this last representation denotes the **zeros** of QD, generally different from its poles. Approximate a general positive measure by positive finite quadratures at the finite set of Q values, preserving Z₀. The inequalities pass to the limit by continuity.

For one term s/(s+Q), the paired kernel is 12Q²/[(s+Q)(s+4Q)]. Thus the two paired responses average f=3/[(s+1)(4s+1)] and f r, where r=(s+1)/(16s+1). Reweight the normalized measure by f/p(.5), assuming p(.5)>0. Under this new probability, p(.25)/p(.5)=E r. The atom at infinity drops out, so E(4s²+5s+1)≤3/p(.5). Two applications of convexity, first to the quadratic and then to the decreasing convex r, give

    s* = [√(9+48/p(.5))−5]/8,
    p(.25) ≥ p(.5) (1+s*)/(1+16s*).

The limit is sharp. A single stiffness atom at s* attains equality. Its propagator contains a constant contact, so for the strictly unsubtracted class use a sequence with positive constant stiffness b tending to zero, shifting the atom to maintain p(.5). For A=b+g s/(s+Q), the two positive residues of D are 1/(b+g) and g/[b(b+g)], at squared masses 0 and s(b+g)/b.

**Certified.** At the nominal first difference the floor is .06065760435. It increases with p(.5), so even at 99% of the target it is .05979363825, above 101% of the extra datum. [Lean](Spectral.lean) proves a separate finite-measure exclusion using 7436 f r≥1421 f−180. The difference has nonnegative numerator 45(4s−3)²(16s+45) over (s+1)(4s+1)(16s+1). The finite proof needs only weight sum ≤1. Z3 checks scalar identities, Jensen tangents, the threshold contradiction and pole decompositions. The spectral representation assumption and passage to continuous spectra are outside Lean.

## Contacts and additional mediators

Keep the intact massless free panel with two complex scalars, 45 Weyl fermions and 12 vectors including ghosts. [Arb calculation](contact.py) reuses the logarithmic heat expansion from LAW-0225. The paired numerator is 5.9047538295 against .820544515. An extra positive massive transverse mode with diagonal kernel Q+s and real off-diagonal kinetic mixing √w Q shifts the Schur complement stiffness by −w Q/(Q+s). Its paired shift is **positive**, 12 w Q²/[(Q+s)(4Q+s)]. The constant and linear contact terms cancel from the paired numerator. This eliminates the additive proposal for the intact panel. It does not eliminate every interacting theory.

Fitting B and the numerator instead by δA=1.68172581−6.77894575 Q² corresponds to adding a two-derivative term and a six-derivative term in the inverse propagator. The stiffness already changes sign between Q=1/16 and 1/4. It is −11.229 at Q=1 and eventually the negative term dominates any finite slope. The unrepaired panel also has negative stiffness at Q=1. [Contact scores](contact.log) retain both failures.

## Constructive replacement and predicted separation

**Model.** Treat the physical shear cut as the two-point input to a quadratic bath, and change how the gravitational probe couples to it. For one transverse polarization h introduce real modes Xₛ with quadratic form

    B* Q h² + ∫[(Q+s) Xₛ² + 2√w(s) Q h Xₛ] ds.

An overall factor 1/2 is understood. The kinetic matrix is positive if b=B*−∫w ds>0 by completing the kinetic square. Each mass term is nonnegative. The resulting stiffness A(Q)=b+∫w(s)s/(s+Q) ds is positive at every Q≥0. Positive quadratures give stable mixed oscillators with positive propagator residues, and the continuum is their response limit. This is a linear transverse model. It treats the bath as a representation of matter transitions, not an additional set of thermal particles to count twice. It does not construct local nonlinear gravity, a full spin-two constraint system or a microscopic theory realizing the modified stress vertex.

In squared cutoff units let w(s)=ρ(s)[λ/(s+λ)]². Here λ is the suppression scale, independent of the geometric ratio logarithm. Take the alternative w=ρ exp(−s/λ) as a rival. These are on-cut weights. Analytically continuing the rational multiplier itself as a bare off-shell form factor would introduce a Euclidean singularity. The assumed prescription uses its positive spectral integral instead.

For one complex scalar, Dirac field or vector-plus-ghost kernel, 30ρ is respectively u⁵, u³(5−2u²) or 15u−10u³+u⁵ with u=√max(0,1−4t/s). The first two follow from [the pair cuts](../../LAW-0223/response/README.md). For the vector integrate (y²−2)(u²−y²)/4+1/2 from 0 to u, using the discontinuities of the heat integral and its E₁ term. A free massive vector includes an extra real scalar. The massless total is C=283/60. The partial mass panel of LAW-0225 keeps nine massless vectors and three massless neutrino Weyl fields. The other three vectors with longitudinal components, radial scalar and 21 Dirac fields share t=.001. The massless part is 117/60. This quadratic proxy omits confinement, running and symmetry breaking interactions.

Fit λ only to the first normalized difference with B fixed independently. For fixed density the positive paired integral increases strictly with λ. [Code](screen.py) brackets each rational root by Arb integration after s=λx/(1−x) for massless components and s=4t/(1−x²) for massive components. Positivity implies monotonicity of each paired numerator and total bath weight. Direct SciPy quadrature checks the brackets and supplies the numerical exponential controls.

| Panel | Envelope | λ | b | Predicted p(.25) | w(1)/ρ(1) |
|---|---|---:|---:|---:|---:|
| Massless | Rational | .097799 | 1.387106 | .262415 | .007936 |
| Massless | Exponential | .077086 | 1.484802 | .280322 | .00000232 |
| Partial mass | Rational | .111378 | 1.351484 | .243607 | .010043 |
| Partial mass | Exponential | .087325 | 1.466193 | .261201 | .00001063 |

All four models fit the original two numbers and fail the extra one. The first two records do not identify the envelope. If only λ varies at fixed envelope, the predicted first difference P is strictly increasing with positive derivative. For an explicitly assumed Gaussian error σ on P its Fisher information is (P′/σ)². The interval and numerical errors here concern deterministic calculations. No sampling uncertainty or Bayes factor for physical data is implied.

**Electrical and thermal costs.** At t=.001 and timelike S=1, the unmodified charged fermion current is 8(6u−2u³)=31.99981 in LAW-0223 units. The corresponding unweighted visible shear of 21 Dirac species is 62.78937. For the rational completion the gravitationally coupled value becomes .630613. The free current-to-shear transfer fails for this observable unless the new envelope is supplied. At T=1/8 the separately computed ideal charged-fermion pressure is 36.2527 photon pressures. The charged-fermion contribution to inverse α is still 5.37438 against 137.036. The model keeps flat matter pressure and current fixed by assumption, and it neither fixes the missing charge terms nor preserves the unfiltered gravitational sum rules. These controls use externally supplied time, momenta, lengths and temperature. A fundamental metric with matching records remains possible.

## Conditional transfer to a finite beam

[Additional protocol](phase.md) · [Calculation](phase.py) · [All phase bounds](phase.log)

Assume only the scalar transverse Green function in the parent eikonal is replaced by Dᵣ=B*/[Q A(Q)] with the fitted rational response. Normalize its massless residue to one. The positive partial fractions then read Dᵣ=1/Q+∫dν(s)/(Q+s). In two transverse dimensions each extra propagator gives K₀(√s r) in the same units as the original −log r. Using K₀(x)=∫₀^∞exp(−x cosh u)du and exp(−v)≤1/(e v) bounds K₀(x)≤π/(2e x). The largest average of 1/r over any uniform disk of radius d is 2/d, by concentric rearrangement. The added smoothed potential is bounded uniformly in impact parameter by π/(e d) times ∫dν(s)/√s.

The fractional moment follows by integrating the propagator difference using ∫₀^∞dQ/[√Q(Q+s)]=π/√s. Since Dᵣ−1/Q=∫w(s)ds/[(s+Q)A(Q)] and A≥b,

    ∫dν(s)/√s ≤ (1/b)∫w(s)ds/√s ≤ C π√λ/(2b).

Positive quadratures and monotone integration justify this bound, or one can use the positive spectral limit. The resulting log-potential error ε≤π² C√λ/(2e b d) is ≤.00011514 throughout the tested designs. Here d is measured in cutoff lengths. We used the [prior Einstein convention](../../LAW-0222/weyl/README.md) G=2π/B* in cutoff units, so the Planck length is 1.84371 cutoff lengths. With χ=4GEp log R=π/3 and unit-integral nonnegative interaction time profile, the norm difference of the evolutions is at most 4GEp ε by integrating the interaction-picture difference. For a norm-one signed readout the absolute shift is at most twice this, below .000348 for R≥2. The relative bound with respect to .5 is below .0696%. This assumes positive momenta totaling E and p, common free propagation and the same coupling normalization. It does not constrain force gradients, total source energy, initial state changes or nonlinear backreaction. This conditional two-target estimate cannot repair the third-momentum failure.

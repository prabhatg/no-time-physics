# Physical audit · A two-relay response with a classical rival

**VERIFIED in the U(1) model.** A change at the source survives two updates even when no term at the receiver reads a source edge. **REFUTED** A single triangular receiver suffices here, the angle signal identifies quantum propagation, or summed squared electric flux is conserved. **UNRESOLVED** Autonomous readout, physical energy, metric locality and the continuum theory.

Internal independent reviewer. The parent supplied gates and weights. No shared code or scores. [First protocol](protocol.md), [parent-coupling transfer](transfer.md) and [parity follow-up](parity.md) were hashed separately before their scores. The last two are exploratory. Use `bash replay.sh` with Lean 4.19.0 in PATH and parent Python requirements. [Full log](audit.log) includes versions and refinements.

## Receiver with no direct control

Take 0<1<2, four incomparable relays r,s,u,v covering 2, and b covering them. Define A=q₂₁+q₁₀−q₂₀. Translate q₂₁ after 2, equivalently shift the initial cosine by the same magnitude with sign set by the translation convention. The cosine readings below are even in this shift. N(b,2)=4 kills every direct source control at b. Its twelve terms use the four relay stars with coefficients (1,−9,16) for (2,1,0). The two receivers read cos(q_br+q_r2−q_b2) and cos(q_br+q_r2−q_s2−q_bs).

| κ | Triangle, all arms | Four edges at 0 | At ±π/2 | At π |
|---|---:|---:|---:|---:|
| 1/20 | .031598665018 | .025989964778 | .025907613699 | .025825262620 |
| 1/2 | −.007711883262 | .000203642850 | .000202295123 | .000200947396 |

**CONDITIONAL.** The four-edge contrast exceeds 10⁻⁸ in both tests. A relay resampling common inputs independently of the intervention fails. The transfer triangle **fails** its predeclared magnitude >.01. The first assertion stopped there. Replay retains FAIL and continues without moving the threshold. A sign reversal ±π/2 remains indistinguishable with either reader. These are ideal per-preparation means. With lost trials treated as unknown values in [−1,1], a missing fraction f in each arm contributes up to 2f uncertainty to a contrast of zero-filled means. For the small 0 to π/2 transfer, even f=10⁻⁶ can obscure the effect. No detection model or laboratory sample is supplied.

### Calculation

Write the new angles as Q. For each pair e=(y,z), put d_e=e_y−e_z and old angle β_e=q_yz. The conditional characteristic function of the new star at integer m is

$$
F(m)=\sum_{\sum n_e d_e=m}\prod_e
 J_{n_e}(2κ c_e\sin(θ d_e\cdot m))e^{-i n_e β_e}.
$$

Indeed conjugating exp(i m·Q) by the free rotation translates Q by 2θm. Centering the Haar integral gives a difference of the two kick phases at Q±θm. Fourier expansion gives the formula. Write J(c,d,n) for the above Bessel term with d=d_e·m. At b the triangle leaves a tree of active terms giving J(1,2,1) J(−9,1,0) J(16,1,0) J(1,1,0)³. The four-edge loop leaves opposite windings t and −t on r,s with Σt=1. Thus sum over t with weights Π_i J(c_i,1,t_i)² multiplying the source average of |F_relay(t−e₂)|². The two relay draws are independent conditional on the source angles.

Gauge-fix q₂₀=q₁₀=0. For m=(p,q,h) of sum zero the relay amplitude is

$$
\sum_j J(1,p-q,j)J(-9,p-h,p-j)J(-9,q-h,q+j)e^{-ijA}.
$$

At θ=π/4 the source moment of order l is J(1,2l,l) times the shift phase. Only zero and odd orders contribute. [Interval calculation](witness.py) truncates |t_i|≤M, |j|≤R. For real x and n≥0 use |J_n(x)|≤(|x|/2)^n/n! from the integral representation. Bound each omitted tail by its first bound times a geometric sum. Three receiver tails add by Σ J_n²=1. A relay amplitude tail ε costs ≤ε(2+ε) because |F|≤1. Both refinements overlap, final radii below 10⁻²².

## What can be inferred

**VERIFIED analytically.** Each old configuration controls a normalized fresh wavefunction. Its product with the previous amplitude gives the new joint amplitude pointwise. A classical sampler can draw each star from its conditional squared modulus, storing angles and using the same parameters. This reproduces every joint angle record, including gauge-invariant coarse grainings. At a terminal star one may instead draw its electric outcomes from the conditional squared Fourier coefficients. This also covers terminal electric moments. The sampler assumes the same kernel calculations and unlimited precision. It supplies no cheaper dynamics. Independent gate ordering for incomparable x preserves these predictions because only commuting old controls overlap. The marginal of a remote star cannot change under a local choice at an incomparable star. This says nothing about arbitrary interventions on shared old electric operators. Those require exclusive access or later readout.

**CONDITIONAL discriminator.** In separate preparations insert exp(iλ cos A) after 2. It changes no angle law. Measure old E₂₁ parity after its last use. At θ=π/4 the source wavefunction up to constant phase is cos(κ cos A)+sin(κ cos A), by separating even and odd Fourier modes. Parity translates A by π. Each relay contributes J₀(2κ) to the overlap since its 21 term changes sign. The mean is

$$
J_0(2κ)^4 [J_0(2κ+2λ)+J_0(2κ-2λ)]/2 .
$$

At κ=1/2 [the drop](parity.py) for λ=0 to 1/2 is .052541393379. This rejects a fixed parity response using only angles. A second rival retaining λ and sampling this conditional parity law survives. No joint sharp angle and conjugate flux record is assumed.

**REFUTED conservation of the free sum.** The triangle adds a circulation, preserving vertex divergence. But each new star raises the expectation of Σ E² by exactly (3κ²/2) Σ c_e². Before the kick the fresh angles are uniform. Linear cross terms with old gradients vanish, different pair sines are orthogonal and each squared sine averages 1/2 on three affected edges. The rotation preserves the sum. Here Σ c²=2005 and the gain is 751.875 at κ=1/2 without extra kicks. Old E₂₁² alone rises from .125 after launch to .625. A work source, switching and interaction energy remain unspecified. No stress transferred to the order is computed. Four relays are optional in nature, and unbounded antichains allow unbounded fan-in. Even two short-count legs can span a long non-link. Neither a speed limit in meters per second nor finite local hardware follows. The audit supplies a source address, downstream wiring, controlled phase, preparation, and an externally selected terminal readout.

[Lean](Audit.lean) checks multNorm, pathLaw, marginal, noSignal and triangleNeutral for integer amplitude pairs, finite integer weights and integer shifts. A failed nonlinear grind was replaced by distributivity and omega. [Z3](support.py) verifies support on this order and Fourier constraints over integers, four exclusions and one checked path witness. Neither formalizes the continuum integrals or an apparatus.

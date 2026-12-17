# Can static work and a stable vacuum determine the coupling?

**Certified counterexample in an external field.** The same Gaussian matter spectrum in **every static background** admits different delayed responses. Even matching the linear current, the seagull and all Gaussian determinant derivatives through degree three leaves a fourth-order freedom. No hidden tags, resets, additional particles or gauge-prior retuning are required. A field-dependent rephasing of the wire is sufficient. This independent mathematical review received the canonical Hamiltonian, the proposed current and the previous studies before seeing any new moving gaps.

[Plan](plan.md) · [Additional rival](extension.md) · [Lean](Link.lean) · [Algebra and filter search](guard.py) · [Currents](currents.csv) · [Delayed readings](logs.csv) · [Verifier](verify.py)

## Three axial source choices

Use a=2π/W, dimensionless p,r and energies E,F with cosh E=3(2+cosh a)/(2+cos p)−2. For the proposed canonical complex field, the potential is w(T)², w=E/a, with T the covariant unitary wire shift. For nonzero axial transfer a pure-gauge link perturbation is an endpoint commutator. Dividing the eigenvalue difference by the link gradient and normalizing each leg by 1/√(2w) gives

    J = (F²−E²)/(2√(EF) d),  d=2 sin((r−p)/2)
    ρ⁺=(F+E)/(2√(EF)),  ρ⁻=(F−E)/(2√(EF)).

The charge density comes from the conjugate momentum. Reversing the incoming frequency changes the time derivative there. The spatial current is the same for both signs. At coincident momenta take the derivative. **Proved algebra** in Lean gives dJ=(F−E)ρ⁺=(F+E)ρ⁻ after clearing normalization. Planar transverse waves require an additional coupling prescription even with that identity.

**Certified, rounded to seven digits** for the minimal wire. Compare [the prior axial face continuation](../../LAW-0197/vertex/crossing.md) at physical 0→2. The old difference current has unit normal density. Appending a crossed face vertex leaves that forward value unchanged.

| W | Old J | Coarse face J | Canonical J | Canonical ρ⁺ | Canonical ρ⁻ |
|---:|---:|---:|---:|---:|---:|
| 8 | .6878105 | .7437861 | .7443958 | 1.0822688 | .4138910 |
| 16 | .6344530 | .6865942 | .6865342 | 1.0820884 | .4134191 |

The canonical current exceeds the old one by over 8% on this ray. Its much smaller difference from the face current reverses sign between these pitches. The [table](currents.csv) also covers reciprocal-energy degeneracy, equal momenta and two other transfers. The independent checker reconstructs the face spatial current from its crossed temporal insertion. These are bare matrix elements.

## Stable rivals

Let A denote compact link angles, absorbing the charge. Write ∇⁺=T−1 and ∇⁻=1−T⁻¹ here for differences of ordinary translated functions. On the wire replace A_x by A_x+∇⁺_xχ, where

    F_xj = ∇⁺_x A_j − ∇⁺_j A_x
    χ = h(Δ) ∇⁻_x Σ_{j=y,z} ∇⁻_j f(F_xj) / 32
    Δ = Σ_{j=y,z} ∇⁻_j ∇⁺_j .

Keep the scalar potential, electric field kinetic term and Maxwell action unchanged. All the corrections are local, invariant under integral windings, odd in A and symmetric in the two transverse axes. Only the wire direction is distinguished. The fixed filters spend extra operator structure and spatial range. The normalization 1/32 was fixed without fitting a measurement.

| Model | f(t) | h(λ) |
|---|---|---|
| Baseline | 0 | 1 |
| Lr | sin t | 1 |
| C | sin t (1−cos t) | 1 |
| Z | same as C | −(4+λ)/4 |
| Q | same as C | (4+λ)(8+λ)/32 |

**Proved endpoint and conjugation algebra, conditional operator deduction.** A wire link transforms by the diagonal unitary D=exp(iχ) as T→D†TD. Its spectral function obeys the same similarity at each field configuration. In particular w²≥1 still holds. Rotating both canonical variables by D preserves the static kinetic form, local charge densities and their Gauss energy, including a static diagonal source. This preserves static matter spectra, all static trace derivatives, bare external work and the zero-transfer charge. Positivity as a potential persists pointwise when the gauge field is allowed to fluctuate. This argument presupposes a nonnegative Maxwell and Gauss form. It gives no equality of *dressed* work in a dynamical vacuum. There the same change of variables would shift the electric conjugate momentum by a term involving the charge density and ∂χ/∂A. That shift was deliberately excluded. In a time-dependent external experiment the transformation would also change the temporal connection.

C,Z,Q start at third order in A. Thus their first two matter vertices remain identical. Their zero-source determinant through degree three also agrees for arbitrary source histories. In the trace expansion the only possible new third-order term is a single time-local commutator with the zero-field potential, traced against a commuting equal-time covariance. It vanishes by cyclicity. Lr instead changes the linear transverse coupling. The plaquette correction vanishes for every pure gradient, maintaining the longitudinal Ward constraint. This comparison addresses the canonical wire. The four-copy displaced three-dimensional operators of LAW-0197 remain separate rivals.

## A two-slab discriminator

Use a period 2τ of supplied Euclidean time with one slab at zero field and the other driven by A_x=−A_y=b(−1)^(x+y)g(z), A_z=0. Take g=1, (−1)^z, cos(πz/2) for wave 0,1,2. These spatial fields have zero lattice divergence. Put the wire at y=z=0. Its alternating links have amplitude

    θ = b − h(λ) [ f(4b)+f(sb) ] /4 ,
    (λ,s) = (−4,0), (−8,2), (−6,1).

The xy plaquette gives 4b and the xz term contributes sb. On each pattern the filtered divergence has the indicated transverse Laplacian eigenvalue. Along an even ring this alternating field has zero net twist. The matter operator rotates in each (p,p+π) block by cos(θ/2) I + i sin(θ/2) σₓ up to a sign choice.

For the free complex scalar in this imposed history read

    D = −log [ Tr(exp(−τH(θ)) exp(−τH(0))) / Tr(exp(−2τH(0))) ].

Equal slabs give D=0 by static similarity. In the unequal case use the Gaussian oscillator kernel. For the two endpoint variables the diagonal entries are w coth(τw), the cross entry −w csch(τw). Their symmetric and antisymmetric combinations yield d₋=w tanh(τw/2), d₊=w coth(τw/2). The prefactors cancel. For u=d(p), v=d(p+π), adding the two endpoint forms gives determinant 4uv+(u−v)² sin²(θ/2). The complex integral takes the inverse determinant. Summing over the two signs and one representative of each pair gives

    D = Σ log(1 + (u−v)² sin²(θ/2)/(4uv)) .

**Certified finite test conditional on this Gaussian reduction.** Z3 checks the determinant polynomial. Lean checks strict ordering for positive weights in directed integer units. At least the p=0 lower-sign weight is positive. Consequently D increases strictly with |θ| on [0,π]. For C on wave 0, θ=b−8b³+O(b⁵), changing D first by −4b⁴ times the sum of the weights. The sign and size are independently testable through finite readings.

| Wave at W=8, L=384, τ=1, b=π/8 | Base D | Lr | C | Z | Q |
|---|---:|---:|---:|---:|---:|
| 0 | 4.03420 | .54630 | .54630 | 4.03420 | 4.03420 |
| 1 | 4.03420 | .03127 | .22230 | .22230 | 4.03420 |
| 2 | 4.03420 | .05954 | .49216 | 1.85316 | 4.69908 |

**Failed forecasts retained.** The frozen design got the direction wrong. The independent checker rejected the initial wave-0 proposal at W=8,L=16,τ=1/4 with D≈.70318 proposed versus .03858 from direct stencils. The original reduction flipped the sign of F_xy and omitted F_xz. No link prescription was changed. Lr gives linear factors 0, −1/2, −1/4 on the three waves, instead of doubling the original amplitude. This includes a complete zero on wave 0 despite unchanged static calibration. C *increases* the trace ratio on the two primary waves by more than 1% at the designated point. Q increases the log attenuation on wave 2. The directions in the table and the corresponding verifier guards are post-score corrections. Null, sign reversal, hiding patterns and strict separation survive.

**Proved and certified identifiability limit.** On the branch 0≤θ≤π with positive b=π/8 and the specified cubic-start f, each reading fixes one value of h. The first two fields determine affine h. The second-degree ambiguity is proportional to (4+λ)(8+λ). The three fields fix degree at most two by Lean over rationals after clearing denominators and Z3 over reals. Reflection and phase winding defeat the argument outside the branch. At degree three the normalized product (4+λ)(6+λ)(8+λ)/192 hides on all three histories. As an exploratory fourth field take A_x,A_y equal to b(−1)^x times the respective y-period-four arrays (1,1,−1,−1) and (0,−2,0,2), with A_z=0. The curl amplitudes are (0,6,0,−6). The cubic filter gives 1/4 at λ=−2, correcting a rejected 1/8 control in the guard. Thus θ=b−f(6b)/32 lies strictly between zero and b at b=π/8. This separates that fixed cubic rival by the same monotonicity. Finite wave sets alone cannot rule out arbitrarily high filter degrees.

Run `bash replay.sh`. Both CSV files use 10⁻¹⁵ ticks after the input columns. The [verifier](verify.py) builds the real-space plaquettes and complex four-by-four endpoint matrices with Arb for 270 cases. It rejects all 1,420 single-tick mutations across both tables. [Proposals](predict.py) share the equations and test design, with separate code for the reduced product. The Euclidean trace needs an imposed time schedule, spatial pitch, orientation, field drive and access to a partition function. It does not establish a realizable autonomous detector, a real-time signal, a moving eigenvalue or a common vacuum including photon backreaction. A fundamental metric giving the same records remains allowed.

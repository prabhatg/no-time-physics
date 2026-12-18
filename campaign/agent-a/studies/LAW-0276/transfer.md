# A count, a gravitational source and a photon are three different readings

[Field check](pump.py) · [Signed results](pump.log) · [Classification](geometry/README.md) · [Distance evaluation](front.py) · [Intervals](front.log) · [Finite order](order.py) · [Witnesses](order.log)

## Start with an actual order

Use a locally finite causal order, elementary length ℓ, retention ε=(ℓ/L)⁴ and open-interval counts n. The [four-dimensional Benincasa–Dowker construction](operator/README.md) uses the thinned coefficients wₙ=E[c_K] for K binomial(n,ε) and c=(1,−9,16,−8,0,…). With b=4/√6, Wₓᵧ=wₙ if y precedes x and zero otherwise, let B=b(−I+εW)/L². A concrete candidate response functional for fixed order is

    S_order = −M²ℓ⁴ Σ B1 + ℓ⁴ Σₓᵢ ũᵢ(x)[(−B+diag(B1)+mᵢ²)uᵢ−pᵢJ](x).

Here u=(φ,σ), mᵢ²=(0,m²), p=(1,1)/√2, q=(1,−1)/√2. The detector is qᵀu. The B1 term selects minimal scalar coupling in the formal local curved limit. The adjoint ũ enforces retarded evolution with past data, and varying u gives a transpose equation requiring final data for ũ. This is a response functional. Its variation does not supply physical stress, a positive Hamiltonian or a rule for summing over orders. In particular variation of a single real quadratic form would give the symmetric part. We test the canonical continuum action below as a candidate completion. The finite-order and averaged-operator tests can falsify a proposed identification between the two.

### An eight-event obstruction without a manifold

One bottom event precedes three input sites. The first input links directly to a common detector. The second reaches it through one intermediate site, the third through two incomparable sites. No other covers. Fix the bottom as boundary. All inputs have the same diagonal response and all intermediate sites have the same one. This includes a diagonal subtraction depending on each past. The three transfer coefficients of any sum of scalar inverses take the form

    L₀=A
    L₁=(1−10ε)A+B₂
    L₂=(1−20ε+35ε²)A+2B₂.

Each direct path uses one layer weight. The two-step paths have identical weights. Arbitrary finite linear mixing at a site is also allowed if the three input blocks are identical and the three middle blocks identical. This calculation assumes invertible diagonal blocks and a common off-site stencil. Thus

    L₂−2L₁+L₀=35ε²L₀.

No positive ε reproduces the same nonzero response to every past event. The minimax relative error is at least 35ε²/(3+|1−35ε²|) by taking the norm of this constraint. Multiplication by a common receiver normalization, including count volume, leaves the contradiction. At ε=.1 the floor is 9.589%. The explicit two-inverse example with curvature subtraction gives relative responses 1, 1.25908 and 1.86816. Without that subtraction and normalized diagonals 1 and 1/v with 0<v<1, B₂/A=ε(1+v+v²)/(1+v)≤1.5ε. Even L₁ misses unity by at least 8.5ε after calibrating L₀. [Lean](Budget.lean) checks the residual and reduced bound.

This is an exact per-order test, not a claim about a smoothed expectation. The incidence matrix Z=I+past itself integrates counts. Its Möbius inverse gives a different retarded equation D u=J with u=ZJ and diagonal one. The code constructs it exactly. It supplies neither a positive stress nor a quantum action. On long chains the inverse is a first difference. Different stencils cannot be excluded by the eight-event argument.

## Canonical completion and energy

In signature −+++, take a continuum gravitational action with the unimodular constraint, ordinary minimally coupled matter and

    L_pair = −[(∂φ)²+(∂σ)²+m²σ²]/2 + J(φ+σ)/√2.

Use the free theory after preparation. An imposed J must have a work reservoir. Keeping the interaction in the source, the free scalars have divergence −J ∂ν(φ+σ)/√2 on shell. Equal kicks J₀ into both derivatives on opposite initial velocities cancel the linear kinetic energy but add J₀² in local inertial units. There is no free reservoir. The pair's physical stress is the sum of the two canonical tensors. In particular its null contraction is a sum of squares. A homogeneous freely evolving pair obeys ρ̇=−3H(φ̇²+σ̇²). It cannot realize a varying pure vacuum with ρ+p=0 or an unconstrained Brownian density by itself. Adding −λ(qᵀu) to the action changes the equations for u. The impulse responses must then be recomputed.

In four-dimensional de Sitter the free massless and m²=2H² retarded propagators have equal wavefronts. The first carries a constant tail. The cross response qᵀGp is H²Θ/(8π), where Θ is past-cone membership. This established tail makes the difference an exact signed integrator in the fixed-background probe limit. To get density one must additionally divide by volume and choose a coupling. A second drive of unit intensity could measure that volume. A difference of response residues here comes from using different source and detector vectors with positive kinetic energy for both fields. Interpreting it as the self-correlator of one field would change the positivity question.

There is also a gravitational consistency condition. Exact de Sitter requires Ḣ=0. In the minimal flat theory −2M²Ḣ equals ordinary enthalpy plus φ̇²+σ̇². With nonnegative ordinary enthalpy the exact solution needs vanishing velocities, vanishing ordinary enthalpy and σ=0 for a free massive field. Its first-order scalar stress vanishes. Thus an exact integrator with a stationary background cannot also have the desired linear active response here. Nonzero weak signals below are spectator expansions about a de Sitter solution sustained by the integration constant. They control the leading response while introducing higher-order geometry errors. The full isolated pair does not sustain that geometry.

## Distance test of the front, independent of the sound scale

[Front transport](geometry/README.md) requires an orthogonal source and detector to remove the prompt distribution. For a constant mass matrix the remaining response just inside the light cone divided by its coincidence value is

    R(s,t) = ∫ₛᵗ a² dη / [(t−s)a(s)a(t)].

Write D=1/a. Then u(t)=(t−s)R satisfies u(s)=0, u′(s)=1 and u″=(D″/D)u. Since D″/D=−a²Ḣ, the null energy condition in flat GR gives R≥1. A strictly positive matter enthalpy makes the inequality strict. For a variable mass matrix and a target constant to relative error ε_f at all pairs, coincidence forces its projected local coefficient into the same relative band. The finite front must therefore obey (1−ε_f)R≤1+ε_f. A successful detector needs ε_f≥(R−1)/(R+1).

Let Mᵢ=DM(zᵢ)/rd, M₀=z₀=0, zₙ=Z. On a flat light path with nondecreasing H(z), R=(1+Z)∫₀ᶻ(1+z)⁻²dM/Mₙ, with upper endpoint Z. The functions (1+z)⁻² and dM/dz are both nonincreasing. Their covariance on each bin is nonnegative by integrating the product of ordered differences. Thus

    R ≥ Σᵢ (Mᵢ−Mᵢ₋₁)(1+Z)/[(1+zᵢ)(1+zᵢ₋₁) Mₙ].

For each proposed lower value K the numerator minus K Mₙ is linear in the printed transverse coordinates. Invert its Gaussian test with their independent standard errors, subtracting the coefficient of Mₙ before propagating errors. [DESI DR2 II Table 1](https://arxiv.org/html/2503.14738v2) gives the following with 1.645 one-sided threshold.

| Sample | Central lower estimator | 95% lower R | Required uniform relative error |
|---|---:|---:|---:|
| Through z=1.484 | 1.10613 | 1.07868 | ≥3.78% |
| Through z=2.33 | 1.24800 | 1.22735 | ≥10.20% |

The final pair strengthens the geometric obstruction. This is a model-dependent bound on the hypothetical response from measured distances, without direct scalar detection. It assumes a common spatially flat metric, a fixed rd, the stated covariance, no endpoint gains and the null energy condition. The prior data were public. A dust example with engineered gains at both ends is in the geometry audit. It spends an externally supplied age dependence.

## What a photon actually reads

Normalize H=1 and use conformal time η from −1 to −1/2. Write d=η+1 and x=1−d=1/a. Let φ′=v x² and σ=v b with b=r x+(1−r)x²/2. The choices r=1,−3 have opposite initial positions and identical initial σ′=−v. Apply a common derivative increment J₀ cos(kX) to both fields at the initial plane. Compare each history with its own zero-kick background, using |J₀|≪|v| and small spectator energy. Work to order vJ₀. At linear order the free perturbations in units J₀ are

    S=sin(kd)/k, C=cos(kd), D=(S−dC)/k²,
    f=δφ/J₀=xS+D,   g=δσ/J₀=xS.

D is independent of the background sign. For stress in units vJ₀, A=x² f′+b′g′, B=x² f+b′g, δV=2bg, E=x²A+δV, P=x²A−δV. The covariant momentum component δT₀ᵢ/(vJ₀) is B times the spatial derivative of the cosine. With vanishing linear anisotropic stress the Newtonian potentials coincide. In units vJ₀/M² the potential is

    Φ=−(A+δV/x²+3B/x)/(2k²),    Φ′+Φ/x=B/2.

The [solver](pump.py) checks both stress conservation laws, the constraint and dynamical Einstein equations symbolically. It independently integrates the field equations and momentum constraint and compares the redshift integral to the expression after integration by parts to 10⁻¹⁰. Use minimally coupled geometric optics with two test beams arriving at the same crest, one along k, one perpendicular. Prepare equal emission frequencies on the initial unperturbed plane, with sources and receiver normal to the time slices. Endpoint potentials cancel in the difference, leaving the line-of-sight term

    Δ=2∫₀ᵀ Φ′(d)[cos(k(T−d))−1] dd,    T=.5.

This is a redshift contrast with the common expansion factored out. It needs an emission clock, aligned sources, path selection and a supported observer. There is no assertion of a CMB detection. The focusing coefficient E+3P is 2M² times the perturbation of Ricci focusing divided by vJ₀ at a crest.

| k/π | D | E+3P for r=1 / −3 | Photon Δ for r=1 / −3 |
|---:|---:|---:|---:|
| 2 | .0126651 | +.375 / −.625 | +.010789 / −.014541 |
| 4 | −.0031663 | −.375 / +.625 | −.002641 / +.003692 |
| 6 | .0014072 | +.375 / −.625 | +.001169 / −.001645 |
| 2.8605933 | 0 | +.095040 / −.230811 | +.007742 / −.010361 |

At the first three endpoints the potential-energy perturbation is zero, despite nonzero detector D. The last row solves tan(k/2)=k/2. The meter and even the difference of the two endpoint metric potentials vanish there, yet photon histories and focusing differ. The preparations can be distinguished by reading the initial sign or by one signed gravity or photon measurement. With that calibration the remaining modes are predictions. The full subsequent background history is not matched between the rivals.

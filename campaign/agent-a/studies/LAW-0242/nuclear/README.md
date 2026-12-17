# Nuclear response after a third scattering measurement

[Agent B #521 on the trace, composition and Fisher information](trace.md) · [Design](plan.md) · [Sum-rule extension](budget.md) · [Replay](replay.sh)

**The third transmission point rejects both extreme band models. Three phase samples, a bound pole and its residue can still coexist with distinct tidal strengths.** The latter statement is an existence test on smooth nonlocal kernels. It does not give a new prediction for the physical deuteron. The zero-momentum charge is fixed by the full trace independently of this ambiguity.

## A third energy

Keep [LAW-0241's triplet and singlet conventions, measurements and positive threshold branch](../../LAW-0241/matter/README.md). Use the filled point near 625 keV in [Fig. 6(a)](https://arxiv.org/pdf/1211.2203#page=5), from an independent neutron transmission experiment with carbon subtraction. The graph gives roughly 5.4 b. The paper quotes 1.1–2% total uncertainties across its measurements. The [predeclared](plan.md) broad reading interval [4.95,5.40] b enlarged by 4.5% on each side gives [4.72725,5.643] b. This is a graphical screen. It has no confidence-level interpretation. Even widening to [4.5,6] b leaves both extreme band models outside.

For each band model at the *central* Houk threshold, use the previous signed minors with e=−1,0,+1. The same pair of phases at 1.005 and 2.540 MeV gives the same totals 4.21728 and 2.52486 b at r_s=3 fm and P_s=0. The third nominal momentum falls inside the first perturbed band, so both the principal value and on-shell W change. The [Arb calculation](third.py) uses the real principal-value logarithm with absolute values, including inside a band.

| e | 625 keV total (b) | 600–650 keV enclosure, wide singlet (b) | Prospective 4 MeV total (b) |
|---:|---:|---:|---:|
| −1 | 3.76082 | [3.564,4.021] | .61981 |
| 0 | 5.42274 | [5.252,5.668] | 1.90093 |
| +1 | 7.91836 | [7.854,8.107] | 2.13359 |

[Results](third.log) use 200 interval cells in energy. The wide singlet range is 2–3.5 fm with |P_s|≤1 fm³. At fixed nominal singlet the entire e=0 interval passes, while part of its wide interval extends outside. A total cross section constrains phase magnitudes conditional on the singlet and S-wave assumptions. No individual phase is measured here. Higher partial waves, magnetic effects, smearing and threshold covariance require further treatment. The sharp models' discontinuities are deliberately adversarial.

## A smooth counterexample with the same pole and residue

A jump in radial momentum wave function gives a distributional first derivative outside L², invalidating even a finite mean square radius. Start afresh with the previous widened Gaussian case (σ₀=20.390 b, f=−3.774 fm, r_s=3.5 fm, P_s=1 fm³). It gives 5.38440 b at 625 keV. Keep L=140 MeV, s=2L/√π, t=s/2 and W₀(p)=exp(−p²/s²). Put h=ℏc in MeV fm. With reduced mass μ and threshold length a, use the reduced radial space L²(dp), p≥0, and

    H = p²/(2μ) + |pF⟩⟨pF|/(2π² Cinv),    W=F²,
    Cinv = μh/(2πa)−μL/π² < 0,
    u(p) = pF(p)/[(p²+γ²)√N],   N=∫p²W(p)/(p²+γ²)² dp.

The undeformed pole solves γ exp[(γ/s)²] erfc(γ/s)=h/a. The common B=γ²/(2μ)=2.76125 MeV **fails the known 2.224575 MeV deuteron test**. We ask whether specifying even this model's exact B and residue fixes its scalar response.

Write y=p²/t², y_i=p_i²/t² for the nominal lab energies .625, 1.005 and 2.540 MeV via the inherited nonrelativistic conversion. Set z=γ²/t². For e=0,±1 define

    W_e = W₀ + e A exp(−y) P(y),       A=6.103515625×10⁻⁶,
    P(y)= y (y+z)² ∏ᵢ(y−y_i) L₆^(1/2)(y).

Changing variables in ∫δW dp leaves exp(−y)√y times the generalized Laguerre polynomial times a polynomial of degree five. Its integral vanishes by orthogonality. Dividing by p²−p_i², p²+γ² or (p²+γ²)² cancels one or two factors and reduces the degree. Thus L, three real principal parts, the pole equation and N are unchanged. The pointwise zeros preserve the threshold and real on-shell numerators. The double zero at −z preserves the continued numerator at the pole. Since the energy derivative of the inverse separable propagator there is proportional to N, the **on-shell pole residue** is identical. The off-shell operator residue changes.

[Code](tidal.py) checks the six vanishing Gamma moments symbolically. Arb brackets γ and bounds |A exp(−3y/4)P(y)| below .8 using intervals of width 1/128 through 128. Beyond 128, each of the six roots outside the Laguerre factor has absolute value below one. The sum of absolute Laguerre coefficients times y⁶(y+1)⁶ exp(−3y/4) decreases there and bounds the tail before multiplying by A. Thus W_e is positive and the real square root exists. The attractive rank-one perturbation has at most one negative level by the variational principle on the orthogonal complement of pF. Real elastic unitarity and self-adjointness do not establish relativistic locality or microcausality.

## What the scalar can excite

For conserved symmetric compact stress, twice integrating by parts gives ∫ΣTⁱⁱ d³x=(1/2)∂ₜ²∫T⁰⁰r²d³x, as in the [quadrupole derivation](https://ocw.mit.edu/courses/8-962-general-relativity-spring-2020/07ec1f0c803a14a712004279dc892639_R2vL2wLqGYg.pdf#page=16). The integrated Hamiltonian has no off-diagonal entries in its eigenbasis. In the nonrelativistic center of mass, approximating the energy density by rest masses gives I≈μQ with Q=r². The leading homogeneous isotropic tidal perturbation is κ(t)μQ/2 in units c=1. For the trace, transition amplitudes thus have magnitude ω²μ|Q_n|/2 in natural units. This reduction omits the stress and energy-density corrections of a microscopic completion. We hold Q fixed across kernels. A transformation of the Hamiltonian together with the probe could leave all observables invariant.

Let m_j=Σ_{n≠0}(E_n+B)^j |⟨n|Q|u⟩|², including the continuum. Write v=Qu=−h²u″. Then m₀=‖v‖²−⟨Q⟩² and m_j=⟨v|(H+B)^j|v⟩ for j>0. This avoids discretizing final states. In natural units the two integrated stress budgets Σ|T_n|²/ω_n³ and Σ|T_n|²/ω_n are μ²m₁/4 and μ²m₃/4 respectively. Convert fm to MeV⁻¹ before using those formulas. For a coordinate potential the double commutator [Q,[H,Q]] gives m₁,local=2h²⟨Q⟩/μ. A nonlocal kernel contributes [Q,[V,Q]]/2 to the sum.

| e | ⟨Q⟩ (fm²) | m₀ (fm⁴) | √(m₂/m₀) (MeV) | m₁/m₁,local | m₃ (MeV³ fm⁴) |
|---:|---:|---:|---:|---:|---:|
| 0 | 15.26973 | 505.523 | 7.06008 | 1.03964 | 832381 |
| −1 | 15.27359 | 505.774 | 7.44387 | 1.05070 | 1139125 |
| +1 | 15.27366 | 505.809 | 7.47960 | 1.05221 | 1136010 |

[Quadrature](tidal.log) uses analytic derivatives and 1024/2048-point Gauss–Legendre rules through 12s with relative agreement to 10⁻⁶. This is a numerical check, without rigorous tail or integration errors. The higher moments emphasize ultraviolet structure. Even the inertia rule shifts by 4–5% if one applies its local version to these nonlocal dynamics. These differences test the assumed probe and dynamics, without a claim of measured nuclear gravitational response.

The inelastic threshold is at least B. Recoil of an initially stationary free target raises the required energy at nonzero incident momentum. A cold 20 meV scalaron cannot dissociate either this bound state or the physical deuteron in a single absorption. The moment inequality m₂≥B²m₀ alone would not establish the gap. Low-energy collective excitations in a material are a separate channel.

**Emergence.** The energy scale and frequency conversion use calibrated masses, beam settings and ℏ. Lengths use supplied momenta, h, geometry and the spatial metric. Uniform scaling leaves σ/σ₀ at fixed T/m_n and m₂/(B²m₀) unchanged. Neither duration nor length follows from order counts here. A fundamental metric with identical records remains allowed.

**Verification.** Run `bash replay.sh` with the parent dependencies. `--skip-lean` checks archived proof logs instead of compiling. [Lean](Tidal.lean) proves five reduced algebraic facts and Z3 checks three impossibilities and one positive example about positivity, support and spectral variation. They do not formalize the experimental reading, spectral theorem, analytic continuation or stress reduction.

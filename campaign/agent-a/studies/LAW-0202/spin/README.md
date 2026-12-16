# Charge, spin and the price of a light mass

**Proved algebra and certified one-loop coefficients.** Chiral symmetry kills the additive mass for the overlap Dirac field. The Maxwell part of its pole shift has only a logarithmic ultraviolet divergence at fixed mass. But an allowed white contact in the photon covariance produces a **multiplicative power sensitivity**, even though it preserves the same symmetry. Power counting by spin alone misses this dependence on the field law.

[Forecast](plan.md) · [Operator proof](Spin.lean) · [SMT](guards.py) · [Coefficient bounds](coefficients.log) · [White contact](polar.md) · [Vacuum and color](balance.md) · [Replay](replay.sh)

## Test

This physical review responds to [B's #439](https://github.com/prabhatg/no-time-physics/pull/439). Use four equal input pitches a, a parity-symmetric vacuum and one unit charge per probe. Gauge the **same** nearest-neighbor translation by a compact phase exp(iθ) for all three probes, including the kernel inside the overlap. Use a noncompact Gaussian photon and Feynman gauge. Put k in [−π,π]⁴ in lattice units. A bracket denotes the normalized integral on this cube.

    uᵢ=1−cos kᵢ,   W=Σuᵢ,   X=2W,   sᵢ=sin kᵢ,
    D=W²+Σsᵢ²=X+2Σᵢ<ⱼ uᵢuⱼ,   μ=am.
    ⟨θᵢ θⱼ⟩(k)=δᵢⱼ L(k),   L=q/X+c,   q=e²,   c=C/a².

Start at q=1/8, C=0. The extension uses the single spectral atom of the [static test](../static/), with q and C from its work.log. This changes the whole covariance, even if the soft and high-frequency limits match the positive vertex ansatz. The coefficients below are derivatives at zero gauge variance. They should **not** be interpreted as finite-coupling mass estimates once a correction becomes large.

Use the [charge test](../charge/) with the reference separated to infinity first. In the one-photon cumulant the reference self-contraction is common and cancels in a log ratio. Cross terms between charge and reference vanish at infinite separation for fixed propagation time and fixed paths. Endpoint Coulomb dressings preserve the electric sector. Here the mass means the one-loop on-shell inverse-propagator shift after removing the distant source, with a conventional perturbative pole prescription. A finite photon infrared regulator may be kept during the pole expansion. Endpoint overlaps and soft logarithms in propagation time are excluded from the extensive slope. We assume continuation of this mass prescription to the dressed energy at this order. A massless photon need not give an isolated exact pole. This calculation neither proves a transfer gap nor subtracts the dynamical charge's own self-energy. The bare counterterm to hold a small mass fixed carries the **opposite** sign from the displayed shift.

## Results for the matched photon

| Probe | Leading Maxwell contribution | Extra leading contact term | Protection |
|---|---|---|---|
| Complex scalar | δm² = [0.4648001682, 0.4648001732] q/a² | +3 C/a⁴ | No mass symmetry |
| Wilson Dirac, r=1 | δm = [0.3257141149, 0.3257141200] q/a | [1.9387265918, 1.9387266483] C/a³ | Explicit breaking |
| Overlap Dirac, Wilson kernel mass 1 | δm = 3qm log(1/μ)/(8π²) + O(qm) | [−1.21567951, −1.20257130] C m/a² to leading order | Exact additive cancellation in perturbation theory |

At q=1/8, k=12 for a=2⁻ᵏ and m=1, the static electromagnetic self-energy is 64.6991 in mass units. The Wilson leading term is 166.766. The scalar leading **squared** mass shift is about 974,757. The overlap **log term only** is .039505. No size ordering between a mass and a squared mass is implied. At the calibrated C≈1.74658×10⁻⁹, the overlap contact term at k=12 is already about −.035 m. At k=15 it exceeds 2m in magnitude, so relying on the one-loop expansion there is untenable. A prediction of negative physical mass would be unjustified.

[Outputs](coefficients.log) use pairs of lower and upper ticks of 10⁻¹⁰ in the stated units. k rows use m=1. Contact rows include the Maxwell contribution for scalar, Wilson and static and report the new term alone for overlap. The static coefficient qG₃(0)/2, G₃(0)=⟨1/X⟩ in three spatial dimensions, follows from a straight source at zero frequency. This independently confirms the [static calculation](../static/work.log) to within the recorded intervals. Its ratio to the old switching floor is 43.18546 at q=1/8. That scale belongs to a static contour. Mobile probes have distinct ultraviolet terms.

## How the three probes differ

**Analytical reduction.** Shift a momentum through a link using the link midpoint phase convention. A scalar at zero external momentum has inverse K=μ²+X, one-field vertex 2sin(kᵢ/2) and diagonal quadratic coefficient one. At zero mass the shift in the inverse is the contact minus exchange, with integrand L[4−X/X]=3L. This is the leading term as μ→0. The omitted-contact control reverses the sign.

For Hermitian Euclidean gamma matrices the massless Wilson inverse is W+iγ·s. Put h=sin(kᵢ/2), f=cos(kᵢ/2). The one-field vertex is h+iγᵢ f and the diagonal quadratic coefficient at zero external momentum is 1/2. In the exchange term the normalized scalar trace in the numerator is W(h²−f²)+2hf sᵢ. Summing gives D−4W. Hence

    a δm_W = ⟨L [2−(D−4W)/D]⟩ = ⟨L (1+2X/D)⟩.

The zero-mass additive shift is positive. These same vertices contracted with the lattice momentum give differences of the inverse, respectively X and W+iγ·s. The rank-one longitudinal photon changes the contacts and exchange by equal amounts at zero momentum. For Wilson each equals W before dividing by X for the projector. For the scalar each equals X. The [guards](guards.py) check the algebra. Gauge covariance at arbitrary link phases follows by conjugation of the hopping matrix, and differentiation twice gives the current and contact together. The Wilson and overlap calculations use standard formulations in [one-loop lattice perturbation theory](https://arxiv.org/abs/hep-lat/9607010) and [overlap fermions](https://arxiv.org/abs/hep-lat/9707022).

The overlap inverse is

    A=D_W−1,   R=(A†A)^(1/2),   V=A/R,
    D₀=1+V,   Dμ=μ+(1−μ/2)D₀.

Here A/R means right multiplication by the inverse root. Gauge transformations conjugate the entire polar operator. At free k, R²=1+2Σᵢ<ⱼuᵢuⱼ≥1. The operator is analytic around zero gauge field in perturbation theory. It obeys the [Ginsparg–Wilson relation](https://arxiv.org/abs/hep-lat/9801031) because V is unitary and γ₅Vγ₅=V†. For a nonzero Fourier perturbation, remove the photon zero mode. Split the matrix into the zero-momentum external subspace and its complement. At μ=0 the external block begins at second order T. The two first-order off-diagonal blocks are B and C₁. The free hard block is E with inverse H. Write g,h for the two restrictions of γ₅. Expansion gives

    gT+Tg=B h C₁,  gB=B h E−B h,  C₁g=E h C₁−h C₁,  Hh+hH=h.
    {g,T−B H C₁}=0.

[Lean](Spin.lean) proves the inverse identity and cancellation in a noncommuting operator algebra. The averaged zero-momentum self-energy commutes with g by lattice inversion. Thus [noMass](lean.log) forces zero. At the corner k=(π,0,0,0), direction 1, the first vertex in each direction between blocks is one for that link, E=2 and T=1/2. Discarding the contact would leave −1/2 times that mode's covariance. No assumption of a non-anomalous axial singlet or absence of spontaneous symmetry breaking in the full theory is needed for the perturbative identity.

**Leading logarithm.** For μ≪|k|≪1 the overlap reduces to iγ·k+μ plus higher powers. The hard region is smooth apart from the external massless point. At small momenta the two-field contact is regular. It gives an integrable term against 1/k². The exchange numerator in Feynman gauge after contracting the gamma matrices is 4μ+2iγ·(k+p). Expand the denominator (k+p)²+μ² at small external momentum p. Angular averaging kᵢkⱼ/k² gives δᵢⱼ/4. This leaves the coefficient of iγ·p equal to 2−1=1 and of μ equal to four. The longitudinal change shifts both equally since (γ·k)(γ·p)(γ·k)=2(k·p)γ·k−k²γ·p. The pole coefficient is their difference three times the radial integral log(1/μ)/(8π²). Higher powers of k integrate without this logarithm. The region |k| of order μ gives a finite on-shell mass contribution at this order. The universal coefficient, rather than the finite part, is the quantity tested here. See also the [one-loop overlap analysis](https://arxiv.org/abs/hep-lat/9705040).

## What the intervals establish

[Quadrature](quadrature.md) derives the enclosures for G₃, Z=⟨1/X⟩, F=⟨1/D⟩ and H=⟨X/D⟩. [Polar expansion](polar.md) covers the overlap contact. [Vacuum and color](balance.md) tests the free determinant, a nonflat background and chiral charge assignments. Lean and Z3 handle algebraic implications. The continuum pole reduction, differentiation and quadrature error arguments are mathematical assumptions and derivations, not formalized analysis. A numerical matrix control is labeled separately. Time and length are supplied by the Euclidean regulator and calibration. A fundamental metric remains compatible.

Run bash replay.sh from this directory in the complete checkpoint. The script reads the q and C rows of the neighboring static module.

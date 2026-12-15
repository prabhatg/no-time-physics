# LAW-0186 · gravity and vacuum challenge

**Partial success at the free vertex, two failures on extension.** The same link current yields a local, linearly conserved free stress. An additive continuation conflicts with elastic scattering. A separate attempt to improve the staggered graviton fails already in a physical free polarization. Neither the absolute gravitational normalization nor a common time follows from this construction.

Replay with `bash replay.sh` using Lean 4.19 and the parent Python requirements. See `protocol.md` and its local hash. The stronger orbit classification, extra small momenta and restricted one-link integration are follow-up checks. The model parameters are unit charge, scalar mass parameter .1, hopping .25, gauge β=2 unless varied, lattice spacing one and time last. Gravity is an external trial sector throughout. We keep the earlier negative results. There is no sampled metric backreaction.

## Free stress and the charged current

Write q(p)=2 sin(p/2), componentwise. For scalar incoming a, outgoing b put Q=q(b−a), r=(a+b)/2. The nearest inverse K=m²+hΣq² has photon vertex Jᵢ=2h sin rᵢ for links U=exp(iθ). For improved K=m²+6h(1−Πfᵢ), fᵢ=1−qᵢ²/6, multiply Jᵢ by the mean over 24 permutations of Π fⱼ(a) before i times Π fⱼ(b) after i. Each axis operator is (4+forward+backward)/6. Restriction of a uniform permutation to moved axes gives exactly the prescribed shortest-path average. Reversing all permutations leaves the mean unchanged.

Then Q·J=K(b)−K(a) by telescoping. A candidate symmetric source is

    Tᵢⱼ = JᵢJⱼ/(2h) − δᵢⱼ [K(b)+K(a)]/2
    (QT)ⱼ = K(b)[Jⱼ/(2h)−Qⱼ/2] − K(a)[Jⱼ/(2h)+Qⱼ/2].

This is a bilinear vertex, with the product taken in momentum space before multiplying by the scalar legs. Finite trigonometric support gives finite range. The half-steps sit on the two indices of the off-diagonal entry, diagonal entries on sites. Both on-shell legs give zero divergence. This source uses the kinetic stress sign. Reverse its sign if varying a Euclidean matter action with respect to the covariant metric. A conserved improvement proportional to (QᵢQⱼ−δᵢⱼQ²)|φ|² is freely available. Its curved counterpart ξR|φ|² shifts the linear curvature coefficient by ξ⟨|φ|²⟩ around a homogeneous state and is invisible on a flat background. Therefore a Newton constant cannot be extracted uniquely from the flat dispersion or determinant.

### Local test at arbitrary links

For the nearest action let E=(m²+8h)φ−hΣ transported neighbours. On a ν link a→b let A,B be the fields brought to a, and G the transported E at b. The current 2h Im(A* B) has outgoing divergence −2 Im(φ* E). For each signed perpendicular direction i form the square with c=a+i, d=b+i and links u=a→b, v=a→c, w=b→d, z=c→d. Set C=vφ_c, D=uwφ_d, P=vz(uw)* and W=C*B−A*D. Star denotes conjugation.

* On a site put Tνν=h(|φ|²−Re[(transported backward neighbour)* (transported forward neighbour)])−Re φ*E.
* On a square put Tᵢν=h Re[(1+P)W]/2. This averages both transports, is symmetric for positive i and ν and changes sign under reversal of one direction.
* The forward difference of Tνν plus the sum over signed perpendicular Tᵢν equals Re(A*G−E_a* B+A* E_a−B*G) plus Σ h Re[(P−1)W]/2. Expand E to see each transverse neighbour supply h Re W before the plaquette correction.

`force.py` checks these identities and local phase invariance on a 4⁴ box, including a random compact background. The last term tends to Σ Fᵢν jᵢ for smooth fields. At finite spacing it involves diagonal bilinears. For example A=D=0, B=i, C=1 gives zero edge currents on this square and a nonzero individual correction when P=i. No exact cancellation with a Wilson field stress has been established. The improved calculation checks the free and one-photon vertices, without assuming an all-link stress.

### Obstruction at exchange order

At zero transfer divide the on-shell T₀ν by ∂K/∂p₀ to normalize the one-particle pole (0 denotes time). The resulting soft charge is Jν(p,p)/(2h), namely sin pν for nearest and (1+m²/(6h)) sin pν/fν for improved. Test the two identical incoming scalars r(2,1,0), r(0,1,0) against their x,y interchange. Ordinary energy and momentum match exactly by permutation. The additive x charge difference is sin(2r)−2 sin r for nearest. For improved replace each sine by the corresponding improved expression. With c=cos r the remaining numerator after extracting positive factors is c(2+c)−(1+2c²)=−(1−c)². The defect falls from cubic to fifth order but survives any 0<r<π/2.

`current.py` sums direct and crossed tree kernels J·D·J, using the same charged vertices, with inverse photon βΣ wᵢⱼ(QᵢAⱼ−QⱼAᵢ)² as a quadratic form. For improved wᵢⱼ=1−(xₖ+xₗ)/12+xₖxₗ/48 on complementary axes k,l with x=Q² componentwise. Two gauge-fixing weights agree. At r=π/4 the sums are −.345446 and −.356777, with respective x defects −.414214 and −.067671. These are amputated kernels in a common convention, without external residues. A conserved additive charge commuting with scattering requires its incoming minus outgoing eigenvalue times the amplitude to vanish. Perturbative corrections to that eigenvalue cannot cancel the leading nonforward exchange. This rules out that continuation under ordinary asymptotic additivity and analytic weak-coupling assumptions. Massless dressing, absent particle states, a different charge or nonlocal realization remain open. In particular tree exchange does not prove a physical S matrix at β=2.

## Why improving both gravity polarizations costs positivity

Take a single real staggered tensor H, Hᵢⱼ at offset (eᵢ+eⱼ)/2 modulo sites. In midpoint Fourier conventions the linear gauge variation is Q⊗u+u⊗Q, suppressing i. The real quadratic action is B F/8 per mode, B>0 supplied, with complex modes paired by conjugation. Define

    F(H,Q) = Q² [tr(H²)−tr(H)²] − 2 |HQ|² + 2 tr(H) Q·HQ.

Every surviving monomial uses exactly three axes. Thus F=Σ F_without_i, each term the same expression restricted to the complementary three axes and separately gauge invariant. Consider F_a=Σ dᵢ F_without_i with dᵢ=1−a Qᵢ². Equivalently F_a=(Πdᵢ) F(LHL,LQ), L=diag(1/√dᵢ). This equality follows by counting two occurrences of each included axis. It also verifies invariance. On the physical transverse traceless branch after continuation the pole has

    R = Σ_spatial Qᵢ²/dᵢ
    4 sinh²(E/2) = R/(1−aR).

At a=1/12 the quartic error in Qᵢ²/dᵢ vanishes. But at spatial (π,π,π), R=18. A traceless spatial mode transverse to (1,1,1) remains an eigenvector under the common spatial rescaling. Its inverse divided by tr(H²) changes from 12+x₀ to 12−x₀/3, x₀=2−2cos p₀. The covariance then has a negative lag-one coefficient (pair cos p₀ with its negative). At period 12 the first lag for the reciprocal symbols is +.00518149 versus −.00260191. This violates positive one-step transfer in a physical mode, independently of the usual Euclidean trace problem.

### Scope of the no-go

`ward.py` extends the LAW-0184 coefficient test. Assume translation invariance on arbitrary periods, finite range, signed permutations of all four axes, the stated staggered tensor and exact linear gauge identity. Require nearest-time support for the spatial components after setting H₀μ=0. This requirement is stronger than positivity alone.

Reflection parity and half-step periodicity turn each kernel entry into a polynomial in Qᵢ. Even occurrences of i among the two H factors give cos(npᵢ), odd occurrences give sin((n+1/2)pᵢ). For each axis i use the gauge identity at Qᵢ≠0 to set Hᵢμ=0. Other components become

    Hⱼₖ − (Qⱼ Hᵢₖ + Qₖ Hᵢⱼ)/Qᵢ + Qⱼ Qₖ Hᵢᵢ/Qᵢ².

The spatial kernel in this gauge has degree at most two in Qᵢ by the nearest-time assumption and axis symmetry. Each restored i index costs one power. Clearing denominators gives a polynomial identity, so in every surviving monomial the total occurrences of i in H,H,Q factors are at most two. Four axes minus the four tensor indices leave degree ≤4 in momenta.

The signed orbits at degrees 0,2,4 have 2,4,5 coefficients respectively. Replace one H at a time by its gauge variation and set each coefficient to zero. Rational nullities are 0,1,2. Fix the quadratic normalization to F. On the axial continuum null ray (1,0,0,i)p use plus and cross in axes 2,3, each tr(H²)=2. Sine substitution gives −p⁴/3 in F at leading nonzero order. Mixing with constrained components does not change the first projected correction since both TT vectors annihilate the leading symmetric kernel. The quartic terms must each supply +p⁴/3 on these tests. In the two rational nullspace coordinates the projection rows are (1,1/2) and (1,0). They independently fix the coefficients. The corner slope row is (−4,−1) on top of 1. Z3 finds the Ward system with both cancellations and nonnegative slope unsatisfiable. F_1/12 above realizes the unique improved form.

This leaves multi-slice interactions, extra fields, other placements, nonlocal actions and different linear symmetries outside the argument. `Stress.lean` checks cleared polynomial identities over integers and the scaled final contradiction. Rational linear algebra, trigonometric assumptions and the scattering interpretation are separate.

### Matched rays

`metric.py` compares free poles in temporal gauge. The photon energies use the two nonzero generalized eigenvalues of its spatial potential and time coefficient. For the charge use √(E²−E(0)²)/|p|. At |p|=.4 the results are

| Ray | Nearest tensor and photon | Improved tensor | Improved photon pair | Improved scalar |
|---|---:|---:|---:|---:|
| 110 | .9901850 | 1.0000396 | .9999063, 1.0000396 | 1.0000391 |
| 123 | .9901864 | 1.0000375 | .9999356, 1.0000131 | 1.0000381 |

The fractional photon split shrinks by 16.0000 from .2 to .1 on both rays. The improved massive scalar tends to squared slope E(0) f(iE(0))/sinh E(0), slightly above one. The table is a small-momentum comparison of symbols. The gravity positivity failure prevents a physical common-speed inference.

## Vacuum, lapse and curvature

### Fixed-volume interacting identity

At any fixed lattice volume V the replacement S→S+cV multiplies Z by exp(−cV). With f=−log Z/V the exact derivatives are

    ∂f/∂c = 1,    ∂f/∂m² = ⟨Σ|φ|²⟩/V,    ∂f/∂β = ⟨S_g/β⟩/V.

For the improved action S_g includes the compact sine correction. Every normalized fixed-volume field observable, including the two derivatives on the right, is invariant. With β here a gauge coupling parameter, thermal extent N₀ and spatial volume V₃, V=N₀V₃. An absolute c shifts energy density by +c and pressure by −c with zero entropy shift. A zero-temperature subtraction at the same couplings removes it. These are partition-function identities, conditional on the usual thermal interpretation for energy and pressure.

`vacuum.py` uses the full complex Gaussian integral with measure d²φ/π at each site and one dynamical compact link integrated against Haar measure on 2⁴, all other links fixed at unity. This is a restricted test of the interactions, separate from the parent ensemble. Both signs of a hop remain in the operator at period two. The determinant weights the link and the shortest-path action includes the compact gauge term β sin(F)·(w−1)sin(F)/2. With 256 versus 384 Gauss–Legendre nodes the three reported quantities agree within 10⁻⁹. Finite differences verify the derivatives at β=2,4,8. For example the improved β=2 f=.07691847 increases by .125 with no change to .01292022 and 6.42518045 for the other derivatives. There is no extraction of an absolute physical vacuum energy from the arbitrary measure normalization.

### Gravity distinguishes some shifts

Add +H:T/2 to B F_a/8. The sign convention means T here is the source in a Euclidean action. At a=0 and nonzero momentum with TQ=0, a solution up to gauge is

    H = −2 [T−I tr(T)/2]/(B Q²)
    δN = H₀₀/2,    R_lin = Q² tr(H)−Q·HQ.

For the weighted trial use T′=L⁻¹TL⁻¹, replace Q by LQ and B by BΠdᵢ, then map H′ back by L⁻¹H′L⁻¹. `metric.py` independently checks stationarity in all ten components using finite quadratic differences. For static p=.15(1,2,3), B=1 as a reporting unit, use a unit time-time source and a vacuum profile with compensating support T=I−QQᵀ/Q². The latter has the same time-time component.

| Kernel | Time source δN | Time source R_lin | Supported profile δN | Supported profile R_lin |
|---|---:|---:|---:|---:|
| nearest | −1.6082825 | 1 | +1.6082825 | 3 |
| weighted trial | −1.6294334 | .9999729 | +1.6082389 | 3.0130341 |

A bare spatially varying vacuum difference cI has divergence cQ. It requires stress at a wall or reservoir. The displayed completion is one transverse choice, with the longitudinal pressure removed for a planar profile. A common subtraction leaves the difference unchanged. At Q=0 no periodic inverse exists for the uniform source. With a variable metric and ordinary volume coupling c√g, a common shift changes the cosmological term by c/B and demands a new background or counterterm. A strictly fixed total volume instead makes the same addition constant over allowed histories. Flat normalized records cannot select between these gravitational prescriptions.

### Why the 2.462 test survives the matter change

`curvature.py` regenerates all 24 LAW-0185 n=2048 Poisson diamonds with the parent sampler. It directly sums pair endpoints and interior weights via sparse matrix multiplication. For retention e, interval size k and w=(t−1)², let F_k be the binomial expectation of coefficients (1,−9,16,−8,0,…). With A=4√(2π/(3ne))/√6 the geometric action is A(eN−e²Σ F_k). Under site retention e(1+bw)⁴ the slope at b=0 with A held fixed is

    4A [ eΣw − e²Σ_pairs ((w_a+w_b) F_k + Σ_interior w (F_k−F_{k−1})) ].

An empty interior contributes zero. This is a conformal density probe with externally supplied coordinates, without added tips. The old finite-density bias remains.

| Retention | Flat ± standard error | Slope ± standard error | Continuum slope |
|---|---:|---:|---:|
| 1/16 | 9.29856 ± .11309 | 2.46156 ± .16450 | 4π |
| 1/4 | 11.58668 ± 1.09604 | 6.41958 ± 1.45911 | 4π |

The paired geometric difference between matter stencils is identically zero. No field or determinant enters this interval-count functional on the fixed samples. Changing smearing has a visible cost in variance. The separate static table tests a change to the Euclidean gravity stencil itself. There is no identification of those Euclidean sources with BDG point weights, no fitted bridge to G and no prediction for a self-consistently resampled geometry.

**Time.** The Euclidean calculation supplies the continuation axis, period and unit step. The diamond score uses an external duration and coordinate perturbation. An elapsed duration has not been recovered from a dynamical record. **Distance.** Box offsets and interval counts are discrete data. The isotropic symbol, link placements, spacing and prescribed diamond density enter separately. Neither calculation excludes a fundamental metric with the same record statistics.

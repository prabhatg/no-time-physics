# Where the momentum can go

Use the [covariant action](gravity.md) in a locally flat patch with Xᴵ=xᴵ, matter vacuum and unit scale factor. Expand to quadratic order. For a torus use affine shift boundary conditions Xᴵ(x+Leⱼ)=Xᴵ(x)+Lδᴵⱼ. The homogeneous gradients carry energy. Flat space with these gradients is a test-patch approximation, not an exact empty Einstein spacetime. A closed gravitational cell would also need compensating momentum for the incident packets. Read velocities relative to a common inertial reference.

## What succeeds and what fails

The light field mixes with heavy partners through γ kᵢ². Write Δ=M²−m²>0 and $D=\sqrt{\Delta^2+4\gamma^2\sum k_i^4}$. [Exact determinant and derivative check](action.log) gives

$$E_\pm^2=k^2+m^2+(\Delta\pm D)/2,\qquad
J_i=E_-\partial_iE_-=k_i-2\gamma^2 k_i^3/D.$$

Two orthogonal heavy combinations decouple. The light φ residue is (1+Δ/D)/2. The lower squared frequency is at least $m^2+(1-|\gamma|)k^2$. At m=1, γ=1/2, Δ=3 the lower branch agrees with the nearest-neighbor band through order k⁴, including its angular dependence, without a periodic band. A matter-only source still fails the symmetry test. Rod motion contributes the missing charge.

Two minimally coupled species with the same derivative mixing but different rest masses (for example m=1,2, each with Δ=3) share the coefficient of k² in E² with gravity and Maxwell. At γ=0 their free dispersion is relativistic exactly. At γ≠0 their higher-order response differs from the metric, even though they use the same covariant action. In the literal two-derivative completion the fastest characteristic in direction n has squared speed $1+|\gamma|\sqrt{\sum n_i^4}$. Axially the speed is √(3/2) at the benchmark. Restricting the action to an effective domain leaves the ultraviolet speed unspecified. Neither reading establishes a universal light cone.

**Why a simple retuning fails.** In any fixed direction consider canonical quadratic models with squared-frequency matrix $M^2+sK$, s=|k|², simple light eigenstate 0, heavier squared gaps Δⱼ and 0≤K≤I. These inequalities express stability of the principal part and a metric upper speed. Perturbation at s=0 gives

$$E_0^2=m_0^2+v^2s-C s^2+\cdots,\quad v^2=K_{00},\qquad
C=\sum_{j>0}|K_{j0}|^2/\Delta_j
\le v^2(1-v^2)/\Delta_{\min}.$$

The bound is the 00 entry of K²≤K. The [Lean and Z3 tests](gates.log) check its algebra. At v²=1 the off-diagonal elements vanish, so this branch is exactly linear in s. For C=1/12 and Δₘᵢₙ≥3 only the boundary v²=1/2, Δₘᵢₙ=3 can work. An explicit two-mode control with v²=3/4, heavy slope 1/2, squared gap 1 and mixing 1/√12 stays strictly inside the cone and gives C=1/12 along that ray. Its low-momentum speed differs. Frequency-dependent mixing and interacting continua are outside this bound.

## Recoil record

Set Xᴵ=xᴵ+χᴵ(t), $U=\dot\chi$, and I=VF² for cell volume V. The conjugate rod shift charge includes the matter term
$\gamma(\dot\phi\,\partial_i\psi_i+\dot\psi_i\,\partial_i\phi)$ at U=0. Equivalently, inserting uniform velocity in the pole replaces kᵢ in the mixing by $k_i+U_i E$. Implicit differentiation gives $\partial E/\partial U_i=J_i-k_i$. For well-separated, dilute light packets the shift charge is therefore

$$Q_X=I U+\sum(k-J),\qquad P_{\rm physical}=\sum k-Q_X=\sum J-I U.$$

The mechanical momentum of the rods has sign −IU in these coordinates. The first charge follows from shift invariance and the second from spatial translations in the chosen patch. Both can be conserved while the matter current changes. This evades the additive isolated-particle hypothesis of [the fixed-lattice theorem](ward.md). An unchanged spectator would not do it.

For the swap with u=2π/L and the benchmark parameters the vector change is $(\delta,-\delta,0)$, where

$$\delta=\frac{u^3}{2}\left[\frac7{\sqrt{9+17u^4}}-\frac1{\sqrt{9+u^4}}\right]
=u^3-\frac{59}{54}u^7+O(u^{11}).$$

The fixed lattice gives $u^3-u^5/4+O(u^7)$. The [seven-box comparison](boxes.log) uses 160-bit Arb intervals, no fitted coefficients.

| L | Fixed x defect | Improved stencil | Rod x transfer | Rigid cost at F²=1 |
|---:|---:|---:|---:|---:|
| 8 | 0.414214 | 0.200646 | 0.352043 | 2.421×10⁻⁴ |
| 16 | 0.058260 | 0.007473 | 0.059037 | about 8.51×10⁻⁷ |
| 32 | 0.007497 | 0.000243 | 0.007558 | about 1.74×10⁻⁹ |
| 64 | 0.000944 | 0.00000767 | 0.000946 | 3.415×10⁻¹² |

The rigid mechanical energy from rest is $|\Delta J|^2/(2I)$ to leading order in inverse inertia. A direct two-state control multiplies the transition by a momentum translation of the frame by −ΔJ. Its total charge then commutes exactly. Preparing initial frame momentum ΔJ/2 restores degeneracy. This is a control for kinematics, not a local field completion.

The zero-mode term is a lower bound on kinetic cost for fixed total impulse and uniform inertia by Cauchy–Schwarz. Radiation, nonuniform modes, source work and inertia corrections matter. A spontaneous transition with a positive detuning cannot conserve the unadjusted total energy of the two degenerate states. Resolve the recoil by a controlled drive or compensate the incident energy. At fixed mode number the cost scales as L⁻⁹ whereas the contact mixing per λ scales as L⁻³. At L=64 their ratio for unit λ is about 271478. In an isolated two-state truncation the line splitting is $\sqrt{\Delta E^2+4|V_{fi}|^2}$ for equal diagonal shifts. The rigid cost is not that splitting. Charge uncertainty, wave packets, and an observation time short compared with the expansion time can prevent its resolution entirely.

## A conditional link to expansion

The three canonical gradients in a homogeneous spatially flat FLRW solution give $\rho_X=3F^2/(2a^2)$ and $p_X=-F^2/(2a^2)$, hence w=−1/3. At unit scale factor, the contribution of those rods to the Raychaudhuri equation is $(-\dot H)_X=4\pi G F^2$. Here H denotes the cosmological expansion rate. Eliminating F² gives

$$(-\dot H)_X\,\Delta E_{\rm rigid}=\frac{2\pi G}{V}|\Delta J|^2.$$

For any isolated isotropic first-derivative solid with Lagrangian P(B), $B^{IJ}=\partial X^I\cdot\partial X^J$, put $P_{IJ}=c_0\delta_{IJ}$ at unit strain. Then ρ=−P, p=P−2c₀ and the inertia density is −2c₀ by expanding B=I−UUᵀ. Thus the formula is a common enthalpy identity under these assumptions. See [solid field background](https://arxiv.org/abs/1210.0569). It supplies neither a cosmic fit nor accelerated expansion.

**Counterexample.** Add a timelike field Y with kinetic coefficient A and background Y=t at the event, and $+\ell\sum(\partial X^I\cdot\partial Y)^2/2$. This interaction and its background stress vanish at rest, and the light band is unchanged. It increases uniform inertia density to F²+ℓ. The quadratic energy contains positive coefficients F²+ℓ for rod velocity and A−ℓ for the Y gradient when 0<ℓ<A. Even after subtracting the separate Y background the predicted product acquires F²/(F²+ℓ), equal to 1/2 for F²=ℓ=1, A=2. Other cosmic components independently obstruct identifying the total observed rate with the rod contribution. The charged, neutral and cosmological tests share a candidate action, not an observed common medium.

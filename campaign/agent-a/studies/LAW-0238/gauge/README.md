# Gauge placement, clocks and the cost of a common photon

[Protocol](plan.md) · [Derivation checks](photon.py) · [Results](photon.log) · [Earlier common-connection test](../../LAW-0235/matter/README.md)

**A universal gauge charge can coexist with varying electric forces, clock ratios and photon speeds.** If the visible charges and their photon all move together to the hub, local minimal electromagnetic measurements keep the same ratios. If visible charges remain on a leaf while their photon lives on the hub, the moving central solution changes a leading atomic frequency relative to a fixed massive oscillator by a factor .2601. This is a conditional probe prediction. The center has no measured clock or independent electromagnetic data here.

## One charge and three possible Maxwell terms

Take a compact U(1) connection A and vectorlike matter on sites i=L,H,R with minimal derivatives ∂−i n_i A. Use the action

    S = Σ_i S_matter,i[g_i,A] − Σ_i (Z_i/4) ∫ √−g_i g_i^μα g_i^νβ F_μν F_αβ d⁴x,

with constant Z_i≥0 and Z=Σ Z_i>0. The normalization fixes integer weights n_i, with one common unit coupling 1/√Z on coincident metrics. The link action supplies neither Z nor the representation weights. A single gauge transformation changes all charged phases by n_i times its parameter. Varying A gives a divergence of the sum of Maxwell flux densities equal to the sum of signed matter current densities √−g_i j_i^ν, with the source sign fixed by the current convention. Its ordinary divergence vanishes identically. Integration gives a common Gauss charge independent of which metric carries the flux. Different copies of U(1) with independent photons would have separate Gauss laws. Equality of charges on the copies would need another assumption. The kinetic weights Z_i have no required relation to the Einstein share p.

The Lorentz force on site i is proportional to F_νμ j_i^μ. The Maxwell stress divergence on that site compensates it only if the site Maxwell equation holds **separately**. In the split placement a source with no Maxwell term on its site generically transfers momentum through the shared field. The sum obeys the diagonal diffeomorphism identity. Individual conservation used in the stellar link equations must be revisited. At zero background field and vanishing net current the free photon symbol can be tested as a probe. No nonlinear stability or absence of extra gravitational degrees of freedom is inferred for split matter. A photon and all its charges minimally coupled to one site avoid this exchange ambiguity. Visible matter moved onto the hub altogether also changes the sourced gravity solution.

## Local symbol and Coulomb readout

In a leaf rest patch with vanishing relative shift take the leaf metric flat and the hub line element

    −a² dt² + ζ² dr² + b²(dX²+dY²).

Use a radial axis and two Cartesian tangents. With spatial factors g_j=(ζ,b,b) and V=ζ b², the hub contributes Z_H V/(a g_j²) to electric permittivity and Z_H a g_j²/V to inverse magnetic permeability. Add all terms componentwise for aligned axes. Set Z_R=0 for the transfer test, w=Z_H/Z and factor Z out. The resulting electric and inverse magnetic matrices are diag(e_r,e_t,e_t) and diag(m_r,m_t,m_t), where

    e_r=1−w+w b²/(aζ),    e_t=1−w+w ζ/a,
    m_r=1−w+w aζ/b²,      m_t=1−w+w a/ζ.

Positive entries give positive free electromagnetic energy on the common rest slices. For wave vector (k_r,k_t,0), after Gauss removes the longitudinal factor, the two physical branches are

    ω_o² = (m_t/e_t) k_r² + (m_r/e_t) k_t²,
    ω_e² = (m_t/e_t) k_r² + (m_t/e_r) k_t².

The ordinary electric vector is perpendicular to the propagation plane. SymPy checks the full spatial determinant and

    m_r e_r − m_t e_t = w(1−w)(a²−b²)(ζ²−b²)/(aζb²).

A pure hub photon has no polarization splitting. Its radial and tangent speeds in leaf units are a/ζ and a/b. Mixed kinetic terms generically split tangential propagation. Using the rounded [compressible shell](../fluid/README.md) eigenvalues at h=.70 gives the following numerical local predictions.

| Hub fraction w | Radial | Ordinary tangent | Extraordinary tangent |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| .5 | .713529 | .713820 | .714100 |
| 1 | .509123 | .509738 | .509738 |

The mixed fractional splitting is −.0003921. It could be tested by a differential arrival measurement over the same independently surveyed tangential path, with known polarization and instrumental delays. Gradients, drift, absorption, scattering and plasma dispersion are absent.

The static Green function follows by rescaling axes in the anisotropic Gauss equation. Write α₀=1/(4πZ) in ℏ=c_leaf=1 units. For E=diag(e_r,e_t,e_t) the electrostatic potential energy of charges n and n′ at separation vector x is

    n n′ α₀ / √[det(E) xᵀE⁻¹x].

For w=1 this becomes n n′ α₀ a/√(ζ²r²+b²X²+b²Y²). Thus the same quantized charge can have a direction-dependent Coulomb force. A vacuum hydrogenic n=2 orbital gives a second test. For d=ζ/b−1 small the perturbation relative to −α_eff/|x| is −d cos²θ, α_eff=α₀a/b. The angular averages are 1/3 for S, 3/5 for P with magnetic index zero and 1/5 for P with index ±1 about the radial axis. Hence the first-order P energy difference E₀−E_± is (2d/5) μ_red α_eff²/n², with 2d/5≈.0004834 here. This spinless Coulomb calculation ignores fine structure, higher-order terms and environmental splittings. The small anisotropy calculation is confined to n=2 to avoid same-parity mixing with higher orbitals.

## Would a clock actually drift?

At isotropy ζ=b write u=a/b. Then e=1−w+w/u and m=1−w+wu. A photon travels at v=√(m/e) and a Coulomb transition of fixed reduced mass scales as e⁻² relative to a co-located massive reference insensitive to electromagnetism. Two ideal transitions both proportional to α_eff² hide this effect. A neutral rest-mass phase or second transition with different dependence is required. A fixed path length in leaf rods gives travel time proportional to 1/v. For e≠1 the two ideal measurements determine u=(1−m)/(e−1), with m=e v². They fail to distinguish conformal metrics, co-location, or a sufficiently flexible change in standards. Even a common rescaling of the kinetic normalization to keep the electrostatic force fixed leaves v unchanged. These statements assume fixed charged masses, negligible retardation at binding velocity and one coupling calibrated in the coincident vacuum.

| Isotropic patch | w | v | α_eff/α₀ | Atomic rate ratio |
|---|---:|---:|---:|---:|
| Co-located | 0 | 1 | 1 | 1 |
| Cold limiting center | .5 | .714144 | .675498 | .456297 |
| Cold limiting center | 1 | .510001 | .510001 | .260101 |
| Expanding endpoint | .5 | 1.020205 | 1.020001 | 1.040403 |
| Expanding endpoint | 1 | 1.040819 | 1.040819 | 1.083305 |

These are different [central data](../../LAW-0237/center.md) with b=.99. No evolving stellar history connecting them has been demonstrated. Co-location on the hub gives the same unit entries **in hub standards**. A relative proper rate a alone is invisible to co-located laboratories without transfer between sites. Even a large lapse change with a=b would be invisible to the four-dimensional Maxwell kinetic term.

## Kinematic stability

Take a leaf particle with energy H=√(p²+m_e²) and photon energy v k on the isotropic patch. For spontaneous emission, energy and momentum conservation require 2(p cos θ−v H)=(1−v²)k. For v<1 there is a soft collinear onset at H=m_e/√(1−v²) and positive phase space above. For v>1 a photon has positive invariant mass squared (v²−1)k² in the leaf metric, opening conversion into a particle pair at energy 2m_e v/√(v²−1). At the pure hub cold center the first threshold is 1.16256 m_e. At the pure hub expanding event the second is 7.21225 m_e. Equal speeds remove both finite thresholds. These kinematic channels require charged states, vacuum propagation, suitable interaction matrix elements and validity of the dispersions through threshold. They are neither measured rates nor proof of instability below the physical cutoff. In particular, a light gravitational effective theory does not by itself license an extrapolation to atomic or particle momenta. The plasma of a real star cannot be treated as an evacuated clock cavity.

SymPy checks the Green function, dispersion identities, charge-to-speed inversion and angular averages. Z3 checks eight exclusions and three satisfiable controls. Numerical examples use rounded input ratios. Run bash replay.sh with the parent dependencies. Physical duration uses metric rates plus clock calibration. Length uses metric rulers or atomic scales and ℏ. No scale is deduced from order counts here. A fundamental metric with the same records remains allowed.

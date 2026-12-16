# A physical-mass alternative and its price

**Certified conditional construction.** Use the [same dispersion conventions](../kernel/README.md) but keep all on-shell masses physical at t=1. Multiply every vacuum-to-pair vertex by one scalar form factor F(s) with F(0)=1. The free Ward contractions still vanish on shell. Write r=√(1−1/u), ρ=r|F|², R₃=r²ρ and R₅=r⁴ρ. All channels are positive Gram matrices and Z=2B survives. The signed-mass averaging recurrence no longer applies. The vacuum cancellation must be assumed separately. This is a two-point prescription with a supplied metric. It has no derived off-shell vertices, contact terms for higher Ward identities, or proof of an interacting local completion.

[Plan](plan.md) · [Lean](Check.lean) · [SMT](guards.py) · [Data](data.csv) · [Elastic failure](elastic.py) · [Revision](extension.md) · [Calibration](calibrate.py)

## Stress and charge

Set A(z)=zNZ(z), C=1/A(∞), κ=1/(16πG). Apply the [independent stress contractions](../gravity/README.md) with the new R₃. The trace-density block determinant in those units is R₃(ρ−R₃). Use the twice-subtracted tensor inverse

    H₂(z)=κz/2−Nz²/(384π²) ∫₄^∞ R₃(s/4) ds/(s+z).

For nonnegative H₂ at z>0 the minimum κ is N(M−J)/(48π²), by taking the high-z limit of H₂/z. A smaller positive κ gives a Euclidean zero by continuity. A larger value adds positive linear stiffness. **Assume saturation** at the minimum. Then

    3/G = 2π/C − 8π/e²,
    H₂(z) = z [A(∞) − (1+4/z)A(z)]/48.

Indeed subtract the integral with factor z/(s+z) from its total. The remaining tensor is a positive mixture of zs/(s+z), with a massless inverse-propagator zero. Its spectrum differs from the photon by the nonconstant factor 1−4/s. The contact relation differs from the signed-mass result because the stress spectrum changed. Without saturation G is free within the inequality.

For minimal trace C₂₂=(4+5/u)ρ put T=N∫₄^∞ C₂₂(s/4) ds/(s+z)/(384π²). Removing the constrained massless Einstein exchange from the inverse of H₀=−κz−z²T gives

    1/H₀ + 1/(κz) = 1/(κz+κ²/T).

T is Stieltjes, so the denominator maps the upper half-plane into itself and is positive on the positive axis. The continuum has the positive sign. A subthreshold zero in this denominator is excluded when 4T(−4)/κ=∫₁^∞ C₂₂ du/(u−1)/[2(M−J)]<1, checked in the calibration. These tests concern exchange between conserved probes at quadratic order.

## Elastic challenge

Let w=√(1−s/4) on the physical sheet, x=w/L. First use F proportional to the degree-four Taylor polynomial of (1+x)ⁿ divided by (1+x)ⁿ, n=7,8,10. The phase at threshold begins at order k⁵ in relative momentum, whereas the bare denominator alone gives order k. Test the elastic continuation S=F(w)/F(−w) in a single eigenchannel. It has unit modulus on the cut. Exact polynomial and Hurwitz tests find **four uncanceled complex poles** in Re w>0 for each n. This fails the stipulated continuation without additional singularities or coupled channels. At n=7,L=64 all five charge and running tests pass despite that failure.

[Exploratory replacement](initial-extension.md) takes F proportional to ∏(1+aᵢ x)^(−αᵢ) with aᵢ=8ⁱ for i=0…4, αᵢ four times the Lagrange basis at zero. [Exact weights](outer.py) sum to four and kill powers one through four of the log expansion. Now |F|² decays as u⁻⁴. S has only real additional branch points at w=L/aᵢ>1 for L>4096, integrable since αᵢ>−1. This removes the complex poles of this test. Crossing, partial-wave unitarity beyond the elastic test and a common scattering action remain open.

[Arb evaluation](evaluate.py) maps u=1+x²/(1−x)². Decimal fields in data.csv use lower 10⁻⁹ ticks, pass counts the soft charge and four changes. Rows n=0 denote the replacement. All three new trial scales fail soft charge with nearest integer N. Afterward fix N=28 and use only soft charge to bracket a solution in L∈(14603,14604) by continuity. At L=14603 [readings](calibrate.log) give e²=.125000666, G≈8.33932×10⁻¹⁰ and C≈1.74658×10⁻⁹ in mass units (G,C lower ticks 10⁻¹⁸). The trace ratio is below .000000135. Work at P=1,2 is .062924436 and .015974109 in lower 10⁻⁹ ticks. The four subtracted changes relative to the continuum are within 1.303 parts per million of one. The two alternative neutral costs relative to B(0) are 1.022348508 and 1.075568207. They remain fits. This scale hierarchy is chosen by calibration.

## Recoil falsifier

Use exactly this C as a contact floor in the [equal-pitch Gaussian path bound](../transfer/README.md) with pitch a. This extra hypothesis treats matter as quenched probes of the measured covariance. [Feedback](feedback.log) gives k, lower ticks 10⁻⁷ for the energy floor −log[1−3(1−exp(−C/(2a²)))/8]/(4a) at a=2⁻ᵏ and whether the floor exceeds one. It exceeds 5.60 at k=12. This includes the cost of the reference with no perimeter subtraction.

**Certified necessary scaling.** A visible unsubtracted energy E requires (3−32aE)C≤64a³E. If 16aE≤1 and e²≥8C, saturation implies G=3Ce²/[2π(e²−4C)]≤64a³E by [Z3](../ledger.py). Thus at fixed finite E and fixed nonzero charge, even allowing this vertex to run cannot save nonzero limiting G under these assumptions. The obstruction can change with a bare term, feedback, or a differently dressed and renormalized observable.

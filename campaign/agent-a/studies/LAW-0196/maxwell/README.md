# A moving pair in a periodic Maxwell field

**Certified finite comparisons under the form reductions below.** Static images cannot account for the excess in this Hamiltonian at the three tested sizes. Even a signed continuum soft correction in the specified leading approximation leaves it outside 1%. We have no bound on the remainder. The infinite-volume question stays open.

| Cubic L | Raw κℓ | Raw S ≥ | Remove axial curvature | Replace work curve | Replace Coulomb kernel | Also subtract leading soft term |
|---:|---:|---:|---:|---:|---:|---:|
|384|13.419–13.639|1.04051|1.04014|1.04032|1.05670|1.03187|
|512|17.996–18.287|1.03646|1.03625|1.03636|1.04878|1.03015|
|768|27.149–27.589|1.03066|1.03056|1.03061|1.03901|1.02660|

Every score column is a **lower limit**. Cubic upper limits before the soft comparison reach 5.13 when rounded up. The 10% test remains open there. The raw and static-corrected effective speeds differ by less than .42% across the charge edge, neutral level and transverse field. This weak speed test masks a large relative uncertainty in a small binding energy.

[Plan](plan.md) · [Certified table](scores.csv) · [Signed correction](infrared.md) · [Arb score](score.py) · [Independent check](audit.py) · [Lean](Pole.lean) · [SMT](guard.py) · [Replay](replay.sh)

## What is held fixed

Keep the [LAW-0195 linear Maxwell model](../../LAW-0195/pole/README.md), a wire of two mobile charges with opposite signs inside a three-dimensional periodic field. The pitch a=π/4 is fixed by W=8. L counts axial sites, M counts sites along **each** transverse axis. Physical length ℓ=aL and volume V=ℓ(aM)². Momentum labels, pitch, clock and Coulomb polarization are supplied. Work and force constrain the couplings. Neither time nor length emerges here.

Write h=8/L, k(j)=2 sin(πj/L)/a, ω(j)=acosh[9/(2+cos(2πj/L))−2]/a. The matter energy w replaces 9 by 3(cosh(a)+2). Use M on transverse axes. A mode q=(j,y,z) has D=Σ k² and Ω²=Σ ω²+μ². QED_L omits q=0 with uniform compensating charge. At e²=1/8, μ=0 set

    A_j = e²/V Σ_{y,z}' 1/(D+μ²)
    g_q² = e²(1−k(j)²/D)/(2VΩ)
    H_R(i,l) = δ_il [w(i)+w(R−i)] − A_{i−l} .

For emission the charge at i contributes J_j(i)=[w(i)−w(i−j)]/k(j), with the physical derivative at j=0. The signed pair map sends |i⟩ to J_j(i)|i−j⟩−J_j(R−i)|i⟩ in the residual momentum R−j. Couple by g times photon creation and add its adjoint and free oscillators. Photon number is unrestricted. There is no pair creation, nonlinear current, moving wire or induced transverse stiffness here.

The comparison T is the infimum over independent dressed charges and free photons sharing total momentum. E is the lowest neutral energy with a shared field. Add 1−λ₁(0) to each charge, with λ₁ the single-charge zero/one-photon compression. Keep it fixed when lifting the cap. Energies in [verified.txt](verified.txt) omit these constants. The deficit B=T−E is invariant under their restoration. Use physical momentum subscripts 0 and 2, with equal partitions 0 and L/8 in index units.

    κ²=B₀(2T₀−B₀)/4
    K=√(T₀²+4)−√((T₀−B₀)²+4),    S=B₂/K .

T₀ with constants is at most two by compression and at least two minus the unshifted threshold bracket width. S=1 is the localized relativistic binding prediction relative to the dressed edge, assuming both invariant masses disperse covariantly. Speeds use √(E₂²−E₀²)/2, the same formula for T, and ω(L/4)/2 for the field after removing any regulator mass in quadrature. Localization here is the κℓ proxy. Neither an asymptotic continuum nor a unique peak follows.

## Correcting the operator before scoring

**Proved and certified.** The [Green derivation](../green/README.md) gives the correction to add to the neutral Hamiltonian at both momenta,

    I(r) = σ r²/ℓ,    σ=e²/[2(aM)²],

with shortest physical separation r. Hold the independent charged reference fixed. For a normalized state the first-order shift would use the state's own second moment. We avoid assuming contraction or linear response. Positive I preserves every lower bound. For a dressed trial with vacuum amplitude u, photon component χ and normalized energy at most Y, the new upper bound is

    Y + [Σ_r |Fourier(u)_r|² I(r) + ||χ||² σℓ/4] / ||u||² .

This covers readjustment of the minimizing state. At L=M=768 the extra allowances at rest and in motion are at most 1.056 and 1.600 times 10⁻⁷. They bound a trial. The actual ground-state shifts are unknown.

Let d(r) be the infinite minus periodic electrostatic Green energy and C=d(0). Replacing the work curve adds C−d(r) to H. Replacing the attractive kernel itself adds −d(r). On the cubes, every nonzero separation satisfies I/4 < C−d(r) < I/2 by the independent Arb check, with zero at coincidence. Use the same trial allowance divided by two. For the second convention also subtract C from both endpoints. Kinetic winding, recoil, finite field modes and the independently calibrated line remain. [Rational cross-check](audit.py) uses just the extrema of d and K≤B₀/√2. Even these coarser limits exclude one percent.

## Width and regulator interventions

**Certified.** At L=384 vary both transverse periods. The work slope at 35 links crosses from the one-dimensional regime through a transition to the three-dimensional regime. After removing the axial quadratic alone we obtain the following bounds.

| M | 8 | 16 | 32 | 64 | 128 | 192 | 384 |
|---|---:|---:|---:|---:|---:|---:|---:|
| S at least |1.4623|1.4436|1.3581|1.2039|1.0907|1.0636|1.0401|

The decreasing sequence concerns the floors. Thick-box intervals overlap the thin ones. Thin boxes retain the large constant term of the charged background.

**Certified, inconclusive on agreement.** As a second prescription take μℓ=2 and retain q=0, with one axial oscillator there of weight e²/(2Vμ). Keep two transverse modes at all other momenta. This regulator omits additional massive vector dynamics. First rescale e² in A and g² by the massless to massive force ratio at r/a=1+floor(√(L/2)). Then add a constant contact divided by L to each A_j to reproduce the one-link work. This changes only coincidence in the attractive potential. The force difference at the nonzero test sites is unchanged. The scales are approximately 1.002614 and 1.002161, with contacts −.00006915 and −.00005721. The two works alone cannot select the regulator. Recalibrate λ₁ as before. At L=384 and 512 the S brackets are [.9774,4.8470] and [.9700,4.8511]. Neither success nor a physical difference is resolved.

## Three-box fit

**Certified arithmetic, descriptive fit.** Fit S−1=A+B/(κℓ) by unweighted least squares. [fit.log](fit.log) reports intercept then slope intervals in millionths. For raw lower endpoints using midpoint κℓ the intercept is .021355–.021356 and the slope .263236–.263237. With axial subtraction the numbers are .021511–.021512 and .256252–.256253. These fits concern a bound method. Different valid certificates change them. Applying the same fit to intervals for the levels gives a conservative raw intercept enclosure [−8.907,12.787]. Even a constant .10 excess and an excess 2/(κℓ) both fit inside the separate score bounds. The boxes cannot decide decay or a nonzero intercept. No exponential ansatz was used.

See [verification details](verification.md) for form arguments, trials and error controls.

# Can finite, weak, reciprocal packets see the exterior trace?

[Design](plan.md) · [Code](packet.py) · [Results](packet.log) · [Parent](../../LAW-0228/clock.md)

**Negative within this geometry.** The near-source calculation gives substantial conditional phase visibility but severe dispersion and recoil. Changing both momenta can bring the mechanical ratios below threshold only at such large separations that even the optimal state measurement has negligible information on the gapped exchange. The five-mass bound is a follow-up to the atom test.

## Two-sided calculation

Use μ=1, G=2π/(8 log(2)/3), two distinguishable rays of null momentum p each, one opposing source of E. At the encounter all three have independent transverse positions with each coordinate wavefunction cos(πx/(2w))/√w on |x|≤w=.05, zero outside. This specifies an exact compact waist, with free backward propagation to the required input. Nominal ray centers are b±a exp(iθ), a=.25, or both b in the reference arm. Source center is zero. Under the [sheet model](../../LAW-0228/transfer.md) apply the joint position-diagonal unitary

    exp(−i γ Σⱼ F(|rⱼ−s|)),    γ=4GEp,
    F(d)=log d−W K₀(md),   (W,m²)=(114.541400359016,13.2910390806844).

Use W=0 as null. Each impulse fⱼ=−γ∇F acts on the ray. Its opposite acts on the source. Thus transverse momentum is conserved identically. This is a reciprocal eikonal approximation with fixed longitudinal momenta. When angles become large, on-shell longitudinal recoil, delays and deformation of the field are uncontrolled. The calculation deliberately screens out those cases.

For each body write P=p or E and f for its net impulse. A real initial waist has per-coordinate variance σ²=w²(1/3−2/π²) and momentum rms π/(2w). Under free null evolution over distance L the incoming squared width is σ²+(Lπ/(2wP))². The outgoing second moment about the nominal center is

    σ² + 2L ⟨x fₓ⟩/P + (L/P)²[(π/(2w))² + ⟨fₓ²⟩].

The phase gradient gives the boost of the momentum operator. The anticommutator of the incoming momentum with any real position function has zero expectation. Source impulse variance includes the cross term computed by conditioning both rays on the same s. The code reports L=1 and θ=0 drift in the displaced branch for the positive-side ray and the source. Free propagation is the same on both branches after translating the nominal arm centers back. The large widths below would require large collectors even to attempt this translation.

**Erasure.** Coherently undo the known displacements, then ignore all three outgoing positions. The measured complex coherence is the position expectation of the exponential of the difference of the two phases, evaluated at the same incoming coordinate offsets. At fixed source position the two ray integrals factor. Both the field-induced which-way information and the source recoil remain in this trace. An additional unobserved label with overlap ℓ multiplies the answer by ℓ. An orthogonal label kills the signal for both quadratures. The calculation grants perfect path relabeling, ℓ=1, and no free reversal of a conditional momentum kick. A separately adjustable phase can mimic the residual.

For 4GE=1 and p=32, average the complex coherence over 16 angles, reducing by reflection and exchange. The following are numerical values. The maximum absolute output change under 12 to 20 Gauss nodes per coordinate was below 10⁻⁷. The finite sine mean differs from the unwrapped angular phase mean even under pure log exchange.

| b | Mean sine, log | Mean sine, atom | Minimum atom visibility over angles | Source rms kick/E, atom | Source outgoing rms offset |
|---:|---:|---:|---:|---:|---:|
| 2 | −.000130 | .320595 | .97682 | 627.38 | 759.00 |
| 4 | −.00000052 | .00024181 | .99992 | 218.49 | 479.80 |
| 8 | −2.02×10⁻⁹ | −1.94×10⁻⁹ | .99999 | 108.88 | 440.82 |
| 10 | −3.38906×10⁻¹⁰ | −3.38857×10⁻¹⁰ | .99999 | 87.08 | 435.95 |

The incoming source rms offset at unit drift is already 427.16. The outgoing values are formal extrapolations. They do not predict a realizable signal.

## Why varying the power fails here

Require incident per-axis rms momentum/P ≤.1, per-axis rms impulse/P ≤.1 in either branch and 2p/E≤.1. These are three separate design criteria. The launch screen forces p≥100π>314, E≥20p. In the reference branch the horizontal kick on either ray always has the same sign, with magnitude divided by p at least

    4GE (b−.1)/[(b+.1)²+.01].

The massive term increases this magnitude. Z3 with 4G>13.59 excludes every 2≤b≤800000. At larger b this same bound implies E≤b, so pE≤b²/20. A nonempty mechanical window exists. At b=10⁶, p=320 and E=6400 the incident ratios are .09818 and .00491 rounded up, and the atom kicks are bounded by .08703 and .00871. Use all separations d>b−1, and zK₁(z)≤2 exp(−z/√2) from [the parent bound](../../LAW-0228/transfer.md). Compactness at the encounter alone does not guarantee source preparation or readout.

For any accepted packet, the difference of atom and massless joint unitaries on the indicated support has norm at most

    2(4G)pE W K₀(m(b−1)) ≤ 2×14×(b²/20)×115 exp(−3(b−1)).

Use |exp(ix)−1|≤|x| and K₀(z)≤√(π/(2z)) exp(−z) from cosh t≥1+t²/2 in its integral. This norm also bounds output trace distance (half the trace norm). It survives any common free propagation, processing and erasure. Add the allowances for n uses by telescoping, provided every input satisfies the same support and energy restrictions, including adaptive uses. For n≤10¹² the maximum over b>800000 is below **10^(−1000000)** by monotonicity. Even equal-prior optimal discrimination succeeds with probability at most (1+distance)/2. This is stronger here than an exposure calculation for one analyzer.

The [five-mass spectrum](../../LAW-0228/transfer.md) has density at most C=12.5/B above squared mass 2. Integrating the exponential bound over squared mass gives at most 2C(√2/d+1/d²) exp(−√2 d) in place of W K₀(md). The prefactor is below one on this domain. The corresponding 10¹²-use trace distance is below **10^(−490000)**. Arb checks the scalar margins and two Z3 exclusions check the momentum inequalities. The norm argument is analytical.

For independent single-quadrature signs with mean μ, information in a differentiable parameter is μ′²/(1−μ²) at regular points. The empirical mean has error ≤√(2 log(2/δ)/n) at confidence 1−δ with no selective loss. Neither repeated weak shots nor ideal phase erasure evade the state bound for the stated geometry. A light extra pole, a wider aperture, a different momentum or waist budget, paths that enter the source, or a different interaction have separate bounds.

Durations, propagation lengths and aperture come from the supplied null frame. An identical-record metric remains viable. Neither this module nor [the recoil design](../recoil/README.md) supplies spacelike-private switching or a physical combiner with bounded residual stress. This result grants that control and still fails.

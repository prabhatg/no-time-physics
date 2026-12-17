# Which clock and arm survive the fastest cone?

[Old protocol](../../LAW-0238/counts/README.md) · [Curved plan](plan.md) · [Fastest addendum](extra.md) · [Curved checks](transfer.py) · [Cone checks](fastest.py) · [Curved log](transfer.log) · [Cone log](fastest.log)

**The old 100-event signature disappears.** The old spatial method survives but measures the geometry of the selected cone. A different experiment, counting between visible flash endpoints, can discriminate the old radiation cone from a single optical cone without knowing a common local event density. All likelihoods here are synthetic and conditional. The action alone gives no detector for fundamental events.

## Agent B #514, items 2 and 5

In a locally flat aligned visible frame with identical leaves and hub lapse and spatial factors a,b, the least common future cone has speed v=max(1,a/b). Any concatenation of these future signals has displacement at most v times elapsed visible time. Assume a common time orientation and arbitrarily short conversion delays. A cone that merely contains all signals could be wider. Include any faster nonmetric **front** before calling an order universal. The auxiliary action's superluminal mode on some states violates a universal photon prescription there.

For the old metric control, write the selected line element as

    ds² = A²(−dt² + |dx|²/v²),     dV = A⁴ v⁻³ dt d³x.

Its order fixes v and leaves A free. One choice is the fastest metric's own volume, A=1 for the leaf and A=a for the hub. Ties require a rule and switching can introduce a jump in this choice. With constant event density ν in this volume, integrating the two halves of a rest diamond gives

    n = (π/24) ν A⁴ [Δt² − |Δx|²/v²]₊²

for future ordered tips, zero for spacelike or null tips. A visible-volume intensity instead sets A⁴=v³. Unit lapse sets A=1. These are inequivalent sampling rules for the same order. In non-nested cones one may lack any fastest metric. Two velocity sections x²+16y²<1 and 16x²+y²<1 allow (.9,0) and (0,.9), yet their average lies outside both. Locally, arbitrarily switched trajectories fill the convex hull, which need not be ellipsoidal. Global causality and a volume prescription require more input.

For the repair, g=Φγ with Φ>0 gives the same metric cone everywhere. Assume hyperbolic matter with fronts inside it and a metric optical front. The field constraint gives F=q vol_g=vol_γ because q=Φ⁻² in four dimensions. Adopt Poisson mean ν∫F, **hypothesizing** ν=K=3M²m²/8 in natural units. For an independently predicted matter energy E and a rest interval τ, the dimensionless count law in a small flat patch is

    n = (π/64) (M/E)² (m/E)² (Eτ)⁴.

A line gap E supplies angular frequency E, so one period has Eτ=2π. M,m need independent determinations. For M=2.435×10²⁷ eV and m=6.3,13.4,20 meV respectively, the predicted means at τ=1 eV⁻¹ are 1.1552×10⁴⁹, 5.2261×10⁴⁹, 1.1642×10⁵⁰. This is a four-volume intensity. A one-dimensional clock worldline alone receives zero events almost surely. The large means underscore the unresolved cost of access.

### Clock panel

Use externally marked, disjoint equal-duration vertical intervals at the [old local endpoints](../../LAW-0238/counts/README.md), with b=.99. The cold and radiation speeds are now 1 and 1.04081917. The old classifier flags drift for at most 25 cold events conditional on exactly 100 total. For a ratio of means r, the conditional cold count is binomial with probability r/(1+r). Equal-prior optimal error sums the lesser of each pair of probabilities under r and unity, then divides by two. These are simple synthetic hypotheses with nominal gates.

| Convention | r | Probability of flag | Optimal error |
|---|---:|---:|---:|
| Old hub only | .05764783 | >.999999999 | 5.74×10⁻⁹ |
| Fastest own volume | .88707042 | 5.00×10⁻⁶ | .3820 |
| Fastest, visible volume | .88689898 | 5.02×10⁻⁶ | .3818 |
| Fastest, unit lapse, or common optical repair | 1 | 2.82×10⁻⁷ | .5 |

Exact rational sums give a flag range 7.62×10⁻⁷ to 2.82×10⁻⁵ for fastest own volume with ±1% independent gate errors. The inherited 1% miss target fails. Ratios use idealized local patches, with no matched star-to-radiation history.

### Spatial panel

Use fresh vertical tips O,F separated by 2L in visible time, and the offset P near .4L at midpoint. Set s=√(n_OP/n_OF), j=√(n_PF/n_OF). The normalized displacement ξ obeys

    t_P/(2L)=(1+s−j)/2,   ξ²=(1+s−j)²/4−s,   ξ=|Δx|/(2Lv).

Thus n_OF^(1/4) ξ measures (πν/24)^(1/4) A|Δx|/v. The cold subinterval fraction becomes .0441 for **both** b=.99 and 1. With either value the faster leaf controls the geometry. The own-volume reference retains A/v=b. The reference subinterval fraction is .04540136. At ±.1% arm mismatch per panel and exact vertical preparations, compare each reconstructed arm with a third independent unit-map panel. A simultaneous 99% bound uses nine count envelopes as in the parent, with fractional width √(3 log(1800)/μ) at each mean μ. The squared ξ decreases in s and j for |s−j|<1, so use their extreme corners.

| Expected cold vertical count | Cold / unit | Radiation / unit |
|---:|---:|---:|
| 10⁶ | .9266–1.0793 | .9165–1.0692 |
| 10⁸ | .9906–1.0095 | .9806–.9995 |
| 10¹⁰ | .9972–1.0028 | .9872–.9928 |

The attempted separation at 10⁸ failed with these conservative bounds. The exploratory increase to 10¹⁰ separates the panels under this convention. It cannot recover the slower hub's b from cold counts.

### A more sensitive cone test

Pair a visible photon emission and reception with a disjoint vertical standard of the same nominal duration, prepared in one homogeneous patch. The expected ratio of flash interiors to standard interiors is

    r = [Δt²−(Δx/v)²]₊² / Δt₀⁴.

At exact null separation it vanishes for the common optical cone. The old fastest radiation cone gives .00591339. Allow independent ±.1% timing and separation uncertainty in all three inputs, including effective tagging offsets. Monotonicity gives worst null r=.0000160642 and worst alternative r=.00531536. Conditional on 100 total, flagging any flash interior gives false alarm .001605 and miss .58853. At 10000 total, flagging five or more gives **false alarm 7.80×10⁻⁷ or less and miss below 3.41×10⁻¹⁸** by binomial tails. These counts condition on delivery and availability of both tagged intervals. A common local efficiency cancels. Differential losses, dispersion, incorrect endpoint associations and unknown optical delays invalidate the advertised errors. This is a designed test of the assumed signals and sampling rule. It does not establish that the order carries the photon. Indeed two random sprinkled points are almost surely never exactly null related. The flash endpoints are planted tags.

## Curvature from one clock and three interval counts

Assume a constant positive curvature patch in γ, Poisson counts conditional on the geometry, and independent preparation of all tags. Counts from overlapping regions share their intersection. The [first plan](plan.md) means independent increments on disjoint regions only. No interval has an independent resprinkling. Follow a marked freely falling reference O,M,F. Only the calibrated first clock on OM is read. Infer the duration MF for a second clock of independently predicted frequency ratio 3/2. A second disjoint apparatus supplies the spatial holdout.

For geodesic age x=Hτ in 3+1 de Sitter space the mean is

    n(x)=(4π/3) C D(x),    C=ν/H⁴,
    D(x)=2 log cosh(x/2)−tanh²(x/2),     D'(x)=tanh³(x/2).

The [earlier volume rule](../../LAW-0222/diamond.md) is checked independently by integrating min(z−exp(−x),1−z)³/z⁴ from exp(−x) to 1 in conformal coordinates. Positive H and its constancy are assumptions. A uniform vacuum can support such a patch in the auxiliary branch. With vacuum energy W and zero integration constant, q=1+W/K and the Einstein-frame energy is W+W²/(2K). The repaired constant-curvature branch has Φ=1+4H²/m². The test scales below are synthetic geometries, without a claim of realistic H or validity of a high-curvature effective truncation.

**Identifiability at the mean level.** Put α=n_OM/n_OF and β=n_MF/n_OF. For T=Hτ_OF solve

    D⁻¹(α D(T))/T + D⁻¹(β D(T))/T = 1.

For x>0, xD''/D'=3x/sinh x is strictly decreasing. Integration by parts makes e(x)=xD'/D equal to one plus the D'-weighted mean of that decreasing function from 0 to x. Thus e strictly decreases. For U=D⁻¹(αD(T))<T the log derivative of U/T with respect to T on a log scale is e(T)/e(U)−1<0. The two terms therefore decrease from α^(1/4), β^(1/4) to α,β respectively. There is one positive solution exactly when α+β<1<α^(1/4)+β^(1/4) for positive fractions. The flat limit loses curvature sensitivity. Recover H=U/τ_OM, C from n_OF, and ν=CH⁴.

### Independent duration and length tests

Use true ages .8,1.2 for OM,MF. A first reading of 100 cycles yields a holdout prediction of 225 cycles on MF. The flat fourth-root age ratio would give 1.45572 in place of 1.5. The frequency ratio, clock stability, geodesic motion and calibration reading are supplied. No launch gate at F triggered by the second clock is allowed.

For an independent static-patch central geodesic O'F' with age T', let Q have unknown dimensionless time displacement d from its midpoint and dimensionless areal radius r=HR. Invert the three new counts for T',u=Hτ_O'Q,w=Hτ_QF' using C. The de Sitter embedding gives cosh u and cosh w as √(1−r²) cosh(T'/2±d). Hence

    X=(cosh u+cosh w)/(2 cosh(T'/2)),
    Y=(cosh u−cosh w)/(2 sinh(T'/2)),
    r²=1−X²+Y²,     ℓ/τ_OM=asin(r)/U.

Here ℓ is proper radial distance on the orthogonal static slice, obtained by integrating dR/√(1−H²R²). The test uses T'=2.4, d=.2, r=.4 and predicts .51439606 in OM light units. No midpoint label for Q enters the estimator. Static support, a rod comparison and the choice of rest line are external. Neither direction nor global spatial topology follows.

For each of six Poisson counts use the envelope μ±√(3μ log(1200)) with the true mean μ. Chernoff tails and a union bound give at least 99% simultaneous coverage, allowing overlap. Arb propagates the entire count box, uses monotonicity in α and β and brackets the inverse roots. These are forward design bounds on plug-in estimates, **not** confidence regions from observations. Displayed bounds are rounded out.

| C | Estimated cycles | Estimated ℓ/τ_OM | Certified within 1% |
|---:|---:|---:|---|
| 10⁶ | 211.48–239.41 | .1361–.7354 | Neither |
| 10⁸ | 223.61–226.40 | .4902–.5376 | Duration |
| 10¹⁰ | 224.86–225.14 | .5120–.5168 | Both |
| 10¹² | 224.98–225.02 | .5141–.5147 | Both |

At 10¹⁰ the inferred ν/ν_true also lies within .99774–1.00226. Low exposure failures are inconclusive bounds. With empty counts, no positive inversion, an unphysical radius, missing labels or failed delivery, abstain. The design envelopes exclude inversion failure on their covered event. Hardware loss, readout errors, work cost, memory stability and delivery yield per preparation are unknown. The forecast is a blinded reconstruction after records arrive. It supplies neither an autonomous earlier prediction nor a microscopic recording dynamics.

## Independent challenge to the proposed bridge

This is an independent identifiability review of the parent proposal using the supplied actions and the old count protocol. The parent supplied the two candidate normalizations. The new inversion and attacks are internal work. The flash experiment was frozen separately after the initial curved test. No independent experimental replication is claimed.

| Objection | Witness and disposition |
|---|---|
| Unobserved turn at M | Halve C, invert the same three mean counts for ages a,b,t, keep the calibrated OM reading by changing H. A turn with cosh χ=(cosh t−cosh a cosh b)/(sinh a sinh b) gives χ=.751001 and predicts 228.036 cycles. This matches the entire three-count calibration law because OM and MF are disjoint subsets of OF. Accelerometry or extra tags could break it. It does not match an arbitrary full order. |
| Unknown gates and orientation | Double all flat gate times and divide the density by 16 for identical vertical counts. A separately measured arm breaks this degeneracy unless also rescaled. Reversing all causal labels preserves interval sizes. The apparatus supplies an arrow and a rest frame. |
| Hidden stress with retarded support | In the linear flat Einstein limit add δT_ab=(∂_a∂_b−η_ab □)f for a smooth bump f entirely in the future of calibration. Its divergence vanishes identically. The linearized Einstein tensor of h_ab=−η_ab f/M² equals δT_ab/M². Such a causal continuation changes subsequent intervals while preserving past records. A retarded source can be assigned by applying □ to f with zero past data. This challenges extrapolation without a source prior. No energy condition or realization by the repair's own matter is claimed. |
| Uniform or variable loss | Poisson thinning with probability 1/2 turns intrinsic 2K into K with identical retained records. Arbitrary independent acceptance η(x) yields effective intensity η(x)ν(x). A sufficiently large positive intensity can mimic any bounded smaller target. A trusted efficiency or independently visible missing records are needed. |
| Interaction calibration | In a separate cold, pressureless auxiliary patch with no vacuum load, q=1+ρ/(4K), P=K(q−1)²/2, E=qρ−P. The adiabatic slope s=dP/dE=ρ/(16K+7ρ) fixes K at known ρ. At ρ=K/10 the slope is 1/167, versus 1/87 if a half-retained count is mistaken for K. This test depends on the material law and is inapplicable to the propagating repair. There the independent test uses M,m in the line-energy equation above. |
| Same-record metric | Keep γ fundamental and use exactly the same Poisson intensity, dynamics, tags and readout. All joint record distributions agree. Global rescaling of lengths and durations by λ, energies by 1/λ and ν by λ⁻⁴ also leaves dimensionless records invariant. A fixed external scale permits a conversion. Neither time nor length is forced to emerge. |

Run **bash replay.sh** with the parent dependencies. The [logs](transfer.log) and [fastest checks](fastest.log) use exact rational sums, SymPy identities and Arb arithmetic. Seven Z3 exclusions and five satisfiable controls cover reduced real algebra only. The elasticity sign follows analytically, with Z3 checking its algebraic implication. No solver establishes the physical detection rule, conservation beyond the stated linear test, the Poisson premise or uniqueness outside this geometry. The strongest remaining test is simultaneous agreement of an independently calibrated count rate, a second material clock, a rod and a null-flash panel with audited losses.

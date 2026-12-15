# Scalar sign under balanced momentum sharing

**Certified for the specified finite rings.** Doubling the original spin ring while keeping h=1 and t=5/8 reduces the no-sea moving/rest deficit ratio from **1.449 to 1.0264**. The balanced split wins. The sign B₂>B₀ survives and excludes every positive common speed in the uncorrected shell comparison. At the same couplings, putting both tags through a half twist increases the moving deficit by **more than 53%**. This strong size and boundary sensitivity blocks extrapolation.

**Failed forecast.** In a separate staggered model, adding an unrestricted charged sea at matched rest work, first moving work and rest binding *reduces* the ratio from 3.002 to 2.261. The alternative charged momentum split becomes cheaper. Forcing equal sharing gives 3.017 and misses that reversal. These are different hard contacts from the four-site full rotor model. No suppression or enhancement theorem for an arbitrary sea follows.

[Plan](plan.md) · [Matched extension](extra.md) · [Levels](poles.log) · [Scores](compare.log) · [Lean](Share.lean) · [Z3](guards.py) · [Replay](replay.sh)

## Measurements

Use eight periodic sites of pitch π/4 and a supplied Hamiltonian time. Both tag hopping operators get a sign flip on crossing the seam in twisted runs. Momenta of one net tag shift by 1/2, total pair momentum stays integral. The tags have opposite electric signs. A simultaneous half twist gives the same seam for either sign. V is the ground energy of the empty net-charge sector. C(p) and E(P) are the lowest one-tag and two-tag costs above V. The separated threshold T(P) minimizes C(p)+C(P−p) over **every** allowed momentum partition, subtracting each reservoir's vacuum. Neutral momentum carriers cannot lower the minimum, as checked below. Define B(P)=T(P)−E(P), K=√(T(0)²+4)−√(E(0)²+4) and S=B(2)/K. Rest values in the tables always use the periodic seam. Twist comparisons are interventions and do not establish dispersion within one boundary condition.

| Variant | C(1) | C(2) | Periodic B₀ | Periodic B₂ | S | Twisted B₂ | Twisted/periodic B₂ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spin, no sea | 1.3302 | 2.0885 | .1189 | .1220 | 1.474 | .1871 | 1.533 |
| Staggered, frozen | 1.4142 | 1.8284 | .1250 | .3753 | 4.315 | .3753 | 1.000 |
| Staggered, full | 1.4142 | 1.7339 | .1250 | .2826 | 3.250 | .3230 | 1.143 |

Entries rounded within .001. All three periodic tests fail both 1% and 10%. If T(0)>E(0)>0, rationalizing the common-speed square roots shows B₂<B₀ for any positive speed. [Z3](guards.log) excludes the opposite ordering for a common speed and admits a rival with unequal shell costs. A factorized noninteracting control has zero deficit at its minimizing split by the tensor sum identity. The [previous four-site sign reversal](../../LAW-0198/scalar/README.md) under balanced seam conditions and [older scalar failures](../../LAW-0197/scalar/README.md) remain.

### Direct continuation

Retain the [LAW-0198](../../LAW-0198/scalar/README.md) Hamiltonian, scalar Pauli operators X,Z, and tag numbers aᵢ,bᵢ. In this projection each species has either zero or one surviving particle. The tag density is dᵢ=aᵢ+bᵢ. Use

    H = Σᵢ [(Δ−Zᵢ)dᵢ − Xᵢ − ZᵢZᵢ₊₁/8] − (5/8) Σ nearest tag hops .

Both hopping directions are counted. Keep all 256 spin configurations. The level checker reports Δ=0 before the linear mass adjustment. Set Δ=2.56899702 to fit C(0)=1 using the periodic vacuum only. The sign margin B₂−B₀ exceeds .003. The 0+2 split costs more than 3.088 while 1+1 costs less than 2.661. A twist precludes equal sharing and the 1/2+3/2 split wins. The dimension of the largest momentum block is 2048. This test does not repeat the unrestricted rotor sea on eight sites.

### A full staggered sea rival

Give each species one hard-core bit per site. The reference has all odd sites filled and even sites empty. The number of bits minus four is the species charge number, and each deviation from the reference is either a particle or a hole. Let aᵢ,bᵢ now denote the two deviations. Use onsite energy Δ(aᵢ+bᵢ)−U aᵢbᵢ, hopping −t across two sites and −s across one site, both directions. Minimizing U[F²−2F(aᵢ+bᵢ)+aᵢ+bᵢ]/2 over a local real scalar F yields precisely this attraction. This rival is instantaneous. The full case includes all configurations at fixed net charge, including every allowed particle-hole pair. The largest net-neutral basis has 4900 vectors before symmetry. The frozen case keeps odd sites filled. Physical translations are by two sites, momenta modulo four, so P=2 probes the zone edge. This makes it a test of finite regulator sensitivity.

| Sea | Δ | t | s | U |
|---|---:|---:|---:|---:|
| Frozen | 1.41421356 | .20710678 | 0 | .37527293 |
| Full | 1.11570472 | .03979997 | .625 | .41633638 |

[Numerical proposals](fit.py) adjust three inputs to C(0)=1, C(1)=√2 and B₀=1/8. The [verifier](compare.py) checks each at .0001 precision. In the frozen theory all four partitions cost 2√2 to this precision. In the full theory, 0+2 costs 2.7339, well below 2√2. The twisted vacuum rises from −2.46185 to −2.45342 in the full case. All twisted readings include that shift. Sea effects and the required refits are inseparable here.

### Exploratory matched instantaneous challenge

Give a second rival all periodic C(p) and B₀. Interpolate the single charge with its real finite Fourier polynomial, dividing any maximum-range hopping equally between both windings. At half-grid momenta use the same polynomial. Assign a local attraction fixed only at rest. In each total momentum block the relative-coordinate contact has rank one. Its inverse strength is the mean of 1/(C(p)+C(P−p)−T(P)+B(P)) over the n allowed splits. The function strictly decreases with B>0. [Arb bisection](compare.py) equates this mean to the rest value. The rival overpredicts periodic B₂ by 20.889–20.902% on the spin ring and 17.311–17.319% with the staggered sea. Both fail even at 10%. The frozen control agrees within .01%. This checks a specified contact, with the vacuum treated as an additive background. A more general interaction with extra momentum dependence remains possible.

## Certificate boundaries

- [Spectral checker](poles.py) generates orbit representatives by bit rotations of one site for spins and two for staggered bits. For orbit length r and n translations, retain k only if kr=0 modulo n. In the uniform seam gauge the entry from representative i to the z-th translate of j has multiplier √(rᵢ/rⱼ) exp[−i(2πzk/n+πhσ/8)] for hop h and twist σ. The staggered background of eight filled bits across both species shifts the total by four momentum units, trivial modulo four. Reflection and complex conjugation of the seam identify k and −k−σQ, with Q the total excess. A [separate numerical implementation](independent.py) constructs the full matrices by sets, including boundary signs and signed translations. It projects onto conjugate phase pairs and agrees on all 41 levels within 10⁻⁸.
- The [vacuum checker](vacuum.py) uses the periodic ground per net sector as a lower bound for each seam by taking absolute amplitudes. Species interchange and simultaneous particle-hole conjugation plus one translation cover all sectors from the tested representatives. The full and frozen ground states lie in the designated vacuum. Every other net sector costs more than .99 above either vacuum, and every non-unit sector costs more than 1.86. Thus three or more charged reservoirs and any two with one larger net assignment exceed the observed staggered threshold below 2.84. For each measured case the lowest nonzero neutral momentum plus twice the lightest charge also exceeds T(2). Any number of extra neutral reservoirs cannot improve the minimum. These checks refer to separated reservoirs. An infinite-volume pole, its overlap and radiative isolation have not been established.
- [Conditional interval certificate](poles.log) in ticks of 10⁻⁸, columns model, excess Q, seam, translation index, dimension, central energy. Enlarge by 20 ticks on each side. Arb encloses each elementary complex coefficient to within 10⁻¹³ of its binary64 representation. At most 36 additions per row, absolute row sum below 100 and symmetrization fit inside 10⁻¹⁰ matrix error. For the centered matrix Q, require a normalized Rayleigh witness below one tick, then a Cholesky proposal L for Q+10 ticks times identity. Check the maximum absolute row sum of its product residual plus 10⁻¹¹ times the row sum norm of |L||L†| below 9 ticks. These allowances exceed ordinary complex binary64 dot-product errors at dimension ≤2048, assuming conventional IEEE operations. This proves the bracket by positivity and the variational principle. One-dimensional sectors use direct rounding. [Lean](lean.log) checks seam arithmetic, sea counting, the periodic balanced minimum, reservoir and Gram implications and the factorization null. The spectral reduction itself is analytical. [Score intervals](compare.log) use ticks of 10⁻⁵.
- No duration or length emerges from this calculation. A prescribed time evolution, energy unit, lattice spacing and seam are supplied. A fundamental metric with identical records is allowed. These rings supply no detector history or gravitational dynamics.

**Verifier correction during review.** The first residual allowance of 18 ticks plus the 10-tick shift did not imply the printed 20-tick radius. The final checker requires 9 ticks, leaving one extra tick for matrix assembly and rounding. The signed seam cross-check was independent of that correction. Earlier spectra and failed forecasts remain unchanged.

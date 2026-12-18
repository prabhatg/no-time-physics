# Equal initial stress and matched terminal geometry can hide opposite optical signals

**Independent physical challenge.** Even for a locally stable charged orbit, the linear initial stress, final charge and final momentum fail to determine a photon's history. At the parent benchmark two admissible preparations give normalized timelike Ricci focusing **±.658986** and a fractional photon frequency contrast **∓.00242551**. The endpoint potentials and their first derivatives vanish for both. This is an engineered degeneracy in a local experiment. It does not predict a cosmological signal of that size.

[Protocol](design.md) · [Transfer and independent integration](beams.py) · [Outputs](beams.log) · [Arb](interval.py) · [Certified intervals](interval.log)

## Stress and photon transfer

Use the [charged model](../plan.md), signature −+++, reduced Planck mass M, natural units and local mass unit F≪M. In units F set s=R=m=1, λ=g=1, h=v²=2. These data solve the local circular equations with θ̇=2 and positive charge. The radial stiffness matrix has diagonal 2,4 and off-diagonal 2, hence is positive. The perturbation at finite k has positive quadratic rotating-frame energy including its gradient and kinetic terms. This is a propagation control on the broken side, without the cosmological calibration. In a homogeneous expanding universe of density O(F⁴), H/F is O(F/M). On an interval .5/F the unperturbed fields, scale factor and frequencies differ from the local solution by relative order F/M or less. Subtract the homogeneous reference. Compute metric perturbations to leading order in F²/M² and linear order in preparation amplitude ε. Expansion corrections to this signal are suppressed by H/F. Metric feedback on the fields enters the signal at higher order. Exact flat spacetime with a finite gravitating homogeneous source is not assumed.

With ε cos(kX) factored out, write u=δs, r=δR and b=δθ in local dimensionless variables. Linearizing the field equations gives

    u″ = −(k²+2)u − 2r
    r″ = −(k²+4)r − 2u + 4b′
    b″ = −k²b − 4r′ .

Charge perturbation N=4r+b′ obeys N′=−k²b. The energy and isotropic pressure coefficients are E=2N, P=2b′ in εF⁴. The covariant momentum T₀ᵢ has coefficient 2b multiplying the spatial derivative of the cosine in local coordinates. The absence of linear anisotropic stress follows from the homogeneous background. Both conservation equations follow immediately, E′=−2k²b and (2b)′=P. In Newtonian gauge both potentials in εF²/M² are Φ=−N/k². Thus Φ′=b and Φ″=P/2, consistent with the momentum and pressure Einstein equations.

At the observer's crest, Foc=E+3P is the perturbation of the Ricci contraction with the slice-normal timelike vector in εF⁴/(2M²). The photon record is a separate scalar. Emit two identical proper frequencies from supported sources on the initial slice, one ray along the wave and the other transverse, both arriving at the crest at T=.5. The observers have no peculiar velocity relative to the slicing. The metric potential vanishes at emission and is common at reception. In geometric optics the parallel minus transverse fractional frequency shift in εF²/M² is

    Δ = 2∫₀ᵀ b(t)[cos(k(T−t))−1]dt
      = (2/k)∫₀ᵀ N(t)sin(k(T−t))dt .

The second identity uses N(0)=0. The redshift change defined with inverse frequency has the opposite sign. Supports, phase alignment to a reference crest, gate, baseline and clocks are external test equipment. Neglect probe stress, use the unperturbed paths to this order, and assume no direct scalar coupling to the emitters. The comparison is a local linear-response coefficient, requiring sufficient frequency and alignment precision for the small physical prefactors.

## A two-constraint preparation

Set r=b=b′=0 initially and use q=(u,u′,r′) as initial data. Every q has zero linear perturbation of initial stress, including momentum. The preparations cost quadratic energy. The calculation starts after preparation and requires no continuing drive. Fix k/π=2.860593306. Take q to be the normalized cross product of the terminal N and b rows of the linear evolution. Their singular values are .11806 and .01869 numerically. The result is q≈(−.948811,−.169639,−.266422). Thus both signs match terminal charge and momentum exactly at linear order. The phase and density records need a spatial Fourier measurement or a calibrated array. Reading the initial field sign, final pressure or an intervening record would distinguish these states.

| k/π | N(T) | b(T) | Foc | Δ |
|---:|---:|---:|---:|---:|
| 2.860593306 | 0 | 0 | +.658986 | −.002426 |
| 2 | −.006111 | −.011296 | +.119964 | −.003453 |
| 4 | +.006114 | +.003174 | +.003311 | +.000938 |
| 6 | −.006109 | −.001443 | −.028297 | −.000424 |

This table uses +q throughout. All columns after k change sign for −q and vanish for the null input. Unlike [LAW-0276](../../LAW-0276/transfer.md), the first k is a fixed control value in units F and the degeneracy comes from the available preparations. No exact de Sitter count kernel or root of a tangent equation is required here. No equality of the previous detector D or full charge histories is claimed.

**Numerical.** The matrix exponential includes a driven harmonic oscillator for the cosine integral. A separate DOP853 solve in charge variables tests both integral formulas at absolute tolerance 10⁻¹⁰. **Certified.** Arb at 192 bits proves that the primary cross product norm exceeds .002 and encloses the two signals in (.65898,.65900) and (−.002426,−.002425), even with componentwise errors ±10⁻⁷ in q at fixed k. Normalized terminal |N| and |b| are then below 2×10⁻⁸. This last robustness check is exploratory. The intervals cover the linear equations only. Neither an experimental noise model nor a finite-amplitude Einstein evolution has been certified. Run `bash replay.sh` for both checks.

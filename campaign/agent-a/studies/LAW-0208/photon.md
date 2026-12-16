# Can a massless photon pay for its own binding?

[Agent B #451](https://github.com/prabhatg/no-time-physics/pull/451) · [Plan](atom-plan.md) · [Threshold amplitudes](pair/ps/README.md) · [Mass and stress](stress/README.md) · [Spectrum constraints](budget.md) · [Data sources](sources.md)

## A binding test with a physical benchmark

**Analytical model.** Replace both massive vectors by a single U(1) field without a mass term. Gauge symmetry and this choice of field content permit the massless pole. The fit of the kinetic coefficient does not itself select a massless gauge sector. Work in the tower units of [the line calculation](line.py), with M_P=√[B/(2π)] the unreduced Planck mass, B=8 log 2/3. For conserved external currents let

    Z=4π×137.036,   q=16π²/Z=4πα,   α=1/137.036,
    z(Q)=∫ J(t)dt/(t+Q),   z(0)=(1−η)Z,
    Dγ(Q)=1/{Q[η+z(Q)/Z]},     physical exchange = qDγ.

The free-particle loops and common spectral filters define a passive quadratic action. η is the independent fraction of the soft kinetic coefficient. For η>0 the positive kinetic mixing construction in [the massive case](continuum.md) applies directly. At η=0 the limiting propagator has a local term. The equality z(0)=(1−η)Z fixes a hierarchy given an externally selected low-energy charge.

**Certified leading-order calculations.** Take the measured electron mass as input. The 1s Coulomb state for relative Hamiltonian p²/m_e−α/r has B₀=m_e α²/4, |ψ(0)|²=m_e³α³/(8π). The [separate amplitude derivation](pair/ps/README.md) sums the interchange diagrams and physical polarizations. The leading partial widths and [results](atom.log) are

| Quantity | Leading value | Comparison |
|---|---:|---|
| B₀ | 6.80284648 eV | Coulomb reference with supplied m_e, α |
| Para Γ₂=m_e α⁵/2 | 5.2870893×10⁻⁶ eV, 124.4942 ps | Rate 8032.50 vs 7990.9 per μs, +.521%, within 1% |
| Ortho Γ₃=2(π²−9)m_e α⁶/(9π) | 4.7464762×10⁻⁹ eV, 138.674 ns | Rate 7.21117 vs 7.0401 per μs, +2.430%, fails 1% |
| Γ₂/B₀ and Γ₃/B₀ | 7.771878×10⁻⁷ and 6.977191×10⁻¹⁰ | Both below 1% |

These are known leading QED results. Neither leading rate meets experimental precision. The triplet miss alone is no test of complete QED. Radiative matching corrections are missing. External real photons sample the soft residue. Inserting a coupling evaluated at the electron mass into every power of α would confuse the binding, annihilation and on-shell scales.

**The old hierarchy fails a physical interpretation.** If its mass sets the electron mass, it gives only about 34.34 keV under the assumed conversion and wrong lifetimes. If a physical electron is a probe of those lighter species, z at spacelike Q=m_e² gives a 3.32% enhancement of q, while the Bohr momentum gives only about 4.6 parts per million. Three free light leptons would add a triplet decay rate 1,114 times the three-photon width. Even one adds about 371 times. They also permit internal conversion of a photon in the singlet decay. For three leptons this adds 1.917% at leading order. An invisible-channel bound is unnecessary for this lifetime comparison. The equal-mass charged sector cannot be a literal spectrum of additional free particles coupled in this way.

## A binding estimate and its failure mode

Let L=∫J(t)dt/(Z t²), M_j=∫tʲJ(t)dt. The weighted harmonic-mean inequality applied to 1+Q/t, with any bare term at t=∞, gives

    1 ≤ QDγ(Q) ≤ 1+QL.

The 1s density transform is [1+Q/(m_e α)²]⁻². The ratio of its Q-weighted and unweighted integrals in d√Q is (m_e α)². Thus the fractional increase in attraction in this fixed trial state divided by B₀ is bounded by 2L(m_e α)². [Bounds](atom.log) give <.00366% for the old mass with the exact soft normalization, and [the split visible construction](split.log) has bounds below 2×10⁻⁸ as fractions for k≥5. A trial expectation alone cannot exclude a much deeper state.

For η=0 the actual high-Q limit Dγ→Z/M₀ produces −q Z δ³(r)/M₀ in the static potential. On normalized packets of radius 1/K the contact energy scales as −K³ and the kinetic term as K². The **unregulated nonrelativistic** Hamiltonian with this attractive contact has no lower bound on such test functions. This diagnoses a missing ultraviolet prescription. Neither arbitrarily short distances nor an unregulated delta potential are justified extrapolations of a low-energy atom model. A subtracted contact needs matching. A positive bare kinetic fraction removes this specific defect.

## Whole-spectrum ground-energy bound

**Analytical proof with certified coefficients.** In the positive representation write Dγ=1/Q+C+∫dν(t)/(Q+t). For η>0, C=0 and ∫dν=1/η−1. At η=0, C=Z/M₀ and ∫dν=Z M₁/M₀²−1, bounded above by 34 Z/M₀ with the stated supports. The calculation at η=0 below applies only to the modified Hamiltonian after removing C. In either case ∫dν/t=L−C≤L. The two limits follow by expanding the same Stieltjes integral at zero and infinity.

For the separated attraction, exp(−r√t)≤1/(e r√t). Let S=∫dν/√t. The 3D Hardy inequality ∫|ψ|²/r²≤4∫|∇ψ|² follows by expanding the nonnegative square of ∇ψ+ψ r⃗/(2r²) and integrating by parts. Consequently in quadratic-form order

    (1−c)p²/m_e−α/r ≤ H ≤ p²/m_e−α/r,   c=4αm_e S/e.

When c<1 the energy is bounded below and the positive binding satisfies B₀≤B_atom≤B₀/(1−c). The [Lean gate](Ground.lean) certifies the finite 1% implication from c<1/101. [Cauchy bounds](stability.log) with S≤√(L∫dν) pass at η=.01,.005,.001. The .0001 upper bound of 1.3544% is inconclusive. It is not an observed shift.

**Improving the bound without a wavefunction fit.** Put Y(K)=K²Dγ(K²)−1. Positivity implies ∫_{t≤K²}dν≤2Y(K). Even an unsubtracted positive contact makes this a valid upper bound for the separated measure. With K=1 GeV and P=M_P,

    S ≤ √(2Y(K)L)+2Y(P)/K+(∫dν)/P.

Split at K² and P², use Cauchy below K² and the inverse square-root maxima on the other two ranges. [Interval checks](improve.log) retain the failed one-split controls. The two-split estimate passes even at η=10⁻¹² for the stated spectra. This is a bound in a static Hamiltonian, with no assertion of a causal ultraviolet completion. It does not give the wavefunction at coincident points.

**Joint example.** With five extra unit multiplets, the magnetic-log assignment and η=.01, the fitted common mass is 127.59026 GeV. The independent 10⁸ GeV split gives c<.00014458 and an energy shift below .000984 eV. Thus the sole correction from this exchange leaves the binding between 6.802846 and 6.803831 eV. The paired gravitational crossover is .11342335 M_P for these same filtered rows. The true regulated electromagnetic spectrum, finite size and relativistic corrections would have to be computed before comparison at this precision.

## Does the origin amplitude change?

**Analytical first insertion.** To first order in vacuum polarization, the extra Yukawa weight is J(t)dt/(Zt). For a unit Yukawa insertion write x=m_e αr, a=1+√t/(m_e α), and δψ=ψ f(x). With the energy shift removed and ∫|ψ|²f=0,

    (x²e^(−x) f′)′=−x e^(−ax)+x²e^(−x)/(2a²),
    f′=[(1+ax)e^((1−a)x)−1−x−x²/2]/(a²x²),
    f(0)=[log a+3/2+a−1/a]/a².

The last step integrates −f′(x)e^(−x)(1+x+x²/2), using the integral of (e^(−x)−e^(−ax))/x. At a=1 the result is 3/2 as required by Coulomb rescaling. Using log a≤a−1 gives f(0)≤2/(a−1). [Exact checks](production.py) and positive integration limit the old light spectrum's first-order change in |ψ(0)|² to .404% and the extra five heavy multiplets in the split model to much less. These do not bound the hard annihilation vertex, real conversion channels or arbitrary added local currents.

## Weighing the binding

For the Coulomb point-source propagator the pole residue is 2M|ψ(0)|² in the convention of [the gravitational check](stress/README.md). Variations of the normalized inverse give RΓ⁰⁰/(2E)=E. At rest, M/m_e=1.99998668716. The virial balance 2T+V=0 gives the same electromagnetic mass defect. Resolving 1% of binding needs a relative forward measurement near 6.66×10⁻⁸. The Ward identity uses universal minimal coupling as an input. It is a consistency test of the energy ledger. Nonminimal curvature terms are independent. The second-wave limits on |ξ| of .7071, 1.6832 and 3.504 require the stated hypothetical null and zero, one or two adjustable contacts. There is no measured bound here.

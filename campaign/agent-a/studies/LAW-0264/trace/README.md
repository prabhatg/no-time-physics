# Can heavy thresholds fix the thermal direction?

**Yes in the specified central equilibrium model.** Arb gives (ρ−3P)/T⁴ > .0202 across 2500 GeV to 1.5 PeV for the chosen SM fit plus five ideal massive species. A stress on the SM trace permits a sign change. The upper limit on the transported libration action is much less sensitive to this uncertainty.

[Design](design.md) · [Code](plasma.py) · [Results](plasma.log) · [Review #566](https://github.com/prabhatg/no-time-physics/pull/566). Run `bash replay.sh`. This independent internal check uses the same parent calibrations. Arb at 110 bits checks the inequalities. Displayed decimals are rounded and zeros in exponentially suppressed columns can be binary64 underflow.

## A positive contribution with entropy included

Use T in GeV, r=ρ/T⁴, c=(ρ−3P)/T⁴, p=P/T⁴ and σ=s/T³=4p+c. For each equilibrated fermion with d states, x=m/T, zero chemical potential and unit trace response under a change of the matter metric, expand its Fermi factor into exponentials. Integration gives

    c = d x³/(2π²) Σ_{k≥1} (−1)^(k−1) K₁(kx)/k,
    p = d x²/(2π²) Σ_{k≥1} (−1)^(k−1) K₂(kx)/k².

Use adjacent even and odd partial sums as enclosures since the positive Bessel kernels decrease. On any x∈[a,b], bounding the Fermi factor between exp(−E)/(1+exp(−a)) and exp(−E) for E≥a in T units gives

    d a³ K₁(b)/[2π²(1+exp(−a))] ≤ c ≤ d b³ K₁(a)/(2π²).

Cover the whole interval with 164 adjacent cells of temperature ratio at most 1.04. At the settled radius use (m,d) = (1100,8), (10000,2), (45000,24), (45000,12), (10000000,12) for L,N,Q,D₁,D₂. At T=.41m the contributions for Q,D,L,N are 1.36746, .68373, .45582, .11395. The adjacent samples confirm the scale of B's peaks without proving the maximizing temperature. Summed lower bounds exceed .0035 everywhere, or .0008 when D₂ is absent. The first requested margins .005 and .002 failed this coarse enclosure. In the 10–45 TeV band the full new matter lower bound exceeds .7688. If every distribution is depleted by a factor h, this lower bound scales by h. At h=0 it vanishes. A nonequilibrium gas also requires its own entropy calculation.

## Which SM contribution?

Use **one total SM estimate** at a time. [Saikawa and Shirai §3 and Appendix C](https://arxiv.org/pdf/1803.01038) combine lattice and perturbative thermodynamics including QCD and electroweak effects. With [inherited coefficients](gstar.csv) from their Table 1 take gρ=A/B and gρ/gₛ=1+C/D for polynomials in ln(T/GeV). Thus r=π²gρ/30, c=4rC/(C+D) and σ=4rD/[3(C+D)]. The code shifts each polynomial to the nearest integer to the cell's lower log temperature before interval evaluation. A fixed center of 10 gave inconclusive intervals. The central fit alone has c>.00019 in this enclosure. No extra weak-coupling QCD term is added. The fitted small difference between gρ and gₛ is fragile, so the mathematical certificate applies to this interpolation only.

Cross-check three [electroweak crossover](https://arxiv.org/pdf/1508.07161) samples and three high-temperature samples using the [inherited crossover](../../LAW-0262/trace/plasma.csv) and [SM](../../LAW-0262/trace/sm.csv) rows in the script. Propagate the printed trace, pressure and energy errors at crossover. At the SM rows bound c=r(1−3w) by independent w and gρ errors including the cross product, and propagate the tabulated entropy error. Near 2504 GeV c_SM=.01131 differs from the rational estimate .00673 at 2500. In the fit stress allow ±.05 absolute in c_SM and ±5% in σ_SM independently. At 400 TeV even positive free contributions allow total c down to −.01236 under that stress. The stresses are illustrative, with no coverage probability. The new fields change QCD running, collision rates, threshold matching and possibly the conformal response. These corrections are absent from the additive gas model. Equilibrium especially of a dilute 10 PeV spectator is a substantive hypothesis.

## A stronger bound independent of the sign

For a settled phase, negligible vacuum residual and susceptibility relative to tilt, take m_eff² f²=ε |c| T⁴ with ε=f/(√6 M). Use the [parent pendulum convention](../../LAW-0263/prep/README.md) and δ=.44 eV. Let J be dimensionless libration action and D≥1 the comoving entropy growth after preparation. In adiabatic evolution without later sources,

    F = m₀ f √ε J √|c| / (δ σ T D),    0≤J≤8/π.

For sudden preparation at rest at angular displacement π/2 from the thermal minimum use J=8[E(.5)−K(.5)/2]/π. All entries below use D=1. The entropy includes the same massive states as the trace.

| T | c_new | total gₛ | central F | stress F interval |
|---|---:|---:|---:|---:|
| 2504 GeV, SM row | .13786 | 111.51 | .000702 | .000601–.000793 |
| 15 TeV, fit | 1.9765 | 126.40 | .000377 | .000357–.000398 |
| 400 TeV, fit | .01880 | 144.63 | .00000170 | 0–.00000270 |

At 15 TeV forcing F=1 with fixed entropy would need c≈1.40×10⁷, 1.24×10⁹ times the parent SM-only 2500 GeV trace. Allowing the actual entropy to vary consistently makes this even harder. Across the full 164-cell fit stress, bound |c| above by the central upper endpoint plus .05 and σ below by .95 σ_SM, dropping positive extra entropy. This gives **F<.00264** even at the limiting libration action. Near a zero of c the action formula may cease to apply.

More generally zero chemical potential and w=P/ρ≥0 imply |1−3w|≤(1+w)² since the differences are w²+5w and w²−w+2. Thus √|c|/σ≤1/√r exactly. With only r≥π²/15 (two effective energy degrees), **F≤647.44 GeV/T**. For gρ≥100 this tightens to 91.57 GeV/T. These conditional bounds exclude unity at 15 TeV for either tilt sign. They do not apply to arbitrary rotations, fragmentation, resonant production, multiple temperatures or nonadiabatic changes through a zero. None of these estimates determines the actual preparation or the final relic.

All three parent profiles compared at fixed masses and common conformal response give the same equilibrium gas. Their nonequilibrium occupations may differ. Temperature requires calibration, and neither a cold-to-hot record ratio nor the threshold census supplies an absolute duration or length. A fundamental metric remains possible.

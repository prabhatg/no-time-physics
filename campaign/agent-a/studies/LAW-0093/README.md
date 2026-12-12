# LAW-0093 · Which calibration predicts a returning clock signal?

[Issue 261](https://github.com/prabhatg/no-time-physics/issues/261) · [Primary freeze](https://github.com/prabhatg/no-time-physics/commit/2b41e2bd70d55045b47b3cd144764006b4a5cf1d) · [Challenge freeze](https://github.com/prabhatg/no-time-physics/commit/7736d9070a30b12fb69ae0796f1ac1cc24efdf5f) · [Archive](../../archives/LAW-0093-replay.zip) · [SHA-256](../../archives/LAW-0093-replay.sha256) · [Next](next.md)

**Two finite guides give exactly the same first two readings and different third readings.** They agree on the lengths, single-path intensities and output energies, the seven isolated internal energies, total squared coupling, central coupling and complex comparison against a bypass at offsets 0 and ±0.4. The difference comes from how the coupling is distributed among the modes. Nothing is adjusted to a later clock reading.

![Two curves for signed contrast agree on contacts one and two, then separate at three](comparison.svg)

| Simulated record, width 0.6, closed | Guide A | Guide B |
|---|---:|---:|
| Pair weights at absolute offsets 0.2, 0.5, 0.8 | .10, .10, .80 | .425, .475, .10 |
| Signed contrast on contact 1 | .500000 | .500000 |
| Signed contrast on contact 2 | 0 | 0 |
| Signed contrast on contact 3 | .074439 | .425057 |
| Signal support impulse on contact 3 | −.277656 | −1.543104 |
| Reference support impulse on contact 3 | +.321203 | +1.834125 |
| Miss probability at contact 3 | .061050 | .061050 |
| Miss probability at contact 8 | .197864 | .197864 |

The signed contrast C is Pr(01) − Pr(10) per launch. A miss contributes zero. Both probabilities refer to the signal and reference rails at the endpoint of a fresh preparation. The third-contact gap is 0.3506183. Any one prediction based on the shared calibration misses at least one guide by at least 0.1753091, over seventeen times the 0.01 target. This is a model counterexample. It does not show that different clocks in nature lack a common duration.

## What changed since LAW-0092

[The previous reader](../LAW-0092/next.md) used an imposed return sign. Here each carrier travels in its own two rails with a conserved spectral label. Rail 0 sees a bare terminal, rail 1 sees a finite scatterer. Each has an independent three-line packet with weights 1/4, 1/2, 1/4. The offsets from 8 are 0 and ±w for signal and 0 and ±w/2 for reference. No equal flight counts or relative time are fitted. A single local two-carrier junction replaces the distant analyzers. This costs a new interaction and ideal storage. We do not simulate the previous battery apparatus.

At each contact only 01 and 10 mix by the two by two Hadamard matrix. The other two outcomes retain one quarter each before losses. Equal splitting at launch puts the opposite-rail component entirely in 01 on the first contact. It therefore carries only a common phase on its first return. The second contact produces equal intensities. The next return lets two amplitudes interfere. For a closed path with independent energies,

    C₃ = (63/64)⁴ Re[⟨R_signal⟩ conjugate(⟨R_reference⟩)] / 2.

Every returning carrier has its own loss channel. The probability that both have reached contact n is (63/64)^(2n−2). The two-body rule waits for two occupied slots. Arrivals, exchange, write and release are triggered by local occupation. Processing the arrivals in reverse order changed outputs by less than 7 × 10⁻¹⁶. Changing the internal complex basis at each step with corresponding interface transformations changed them by less than 4 × 10⁻¹⁵. This tests the implementation. The commutation follows from the tensor factors. An extra physical hop pair changed contrast by up to .67295 in the standard width series at w=.6.

## Scattering calculation and a minimum within one class

In units of hopping, let x=E−8=−2 cos k and z=exp(ik), 0<k<π. Each lead has hopping −1. Mode energies relative to 8 are 0 and ±qⱼ. The squared central coupling is u₀. Each pair shares total weight wⱼ equally. Eliminating the modes from their linear stationary equations gives

    Σ(x) = u₀/x + Σⱼ wⱼ x/(x²−qⱼ²)
    R(x) = (1 + Σ(x)/z)/(1 + Σ(x) z).

R is the reflection amplitude divided by the bare reflection −z², with an extra z^(2d) for d additional hop pairs. The full evaluator solves the boundary equations directly, including on a pole. The lead and the directional router are boundary assumptions. Each reflection has unit magnitude. At a populated pole the relative response tends to z^(−2) regardless of its weight. Thus the center reads −1 for every positive central strength. A different coupling changes the physical loop phase without changing the convention used for basis vectors.

For one central mode off resonance a signed complex bypass fixes Σ=(1−R)/(Rz−1/z) and u₀=xΣ. A power reading cannot do this. In the [primary test](protocol.md), u₀=1 and 1/4 had C₃=.38699749 and .07274389 at w=.6. Assigning 1 to both missed 65 of 192 rows of the weak guide on at least one observable. At zero width all closed contrasts agreed. One extra measurement at +.4 on each loaded line recovered the coupling in this class. Four joint angle-error corners ±.001 rad, shared across contacts, gave maximum numerical error .003188 across the nine columns. The inverse uses simulated ideal complex inputs. Measuring both quadratures needs a phase-sensitive pilot and known reference orientation.

**General conditional result.** Given r distinct known positive pole locations inside the band, known central strength, pair symmetry, strictly positive pair weights of known total and no other scattering channels, exactly r−1 distinct nonzero absolute detunings away from poles suffice and are necessary to identify every weight in the class. Here the measurement is a signed complex reflection ratio with known path and bypass. The claim concerns full identification. A particular clock contrast can need less.

Take two candidate weight vectors and subtract their known central terms. Divide their self-energy difference by x and put t=x². The result is a sum of weight differences divided by t−qⱼ². The common numerator has degree at most r−2 because the sum of differences vanishes. At r−1 distinct ordinary pilot values of t the numerator must vanish identically. Evaluating it at each pole forces every difference to vanish. Conversely each pilot gives only one real linear constraint on the weights. With fewer pilots, including the total leaves a nonzero null direction. A sufficiently small perturbation preserves positivity. The negative-frequency pilot is redundant by symmetry. For r=1 the supplied total already fixes the weight. No fixed finite pilot count identifies this family if r is unbounded. This is an analytical argument with a concrete formally checked r=3 example. It is not a claim of novelty in inverse scattering.

The [seven-mode challenge](extension.md) fixed u₀=1/4 and r=3. In units of 1/40 the two weight vectors differ by (13,15,−28). The pilot at .4 measures a linear combination proportional to (12,−16,−3) after removing the center. The .6 and .7 combinations are (77,224,−88) and (8,15,−24). The first annihilates the difference. The other two detect it. A .4 and .6 calibration reconstructed both candidates with worst error .004621 at the four registered phase-error corners. The .6 pilot overlaps the .6 signal sideband. In an explicitly **post-score** check, .4 and .7 were both outside the scored signal lines. Across the tested widths and contacts the worst corner error was .007330, and the largest third-contact .6 contrast error was .001020. No interior-error or arbitrary bandwidth guarantee is claimed.

## What time, energy and stored information contribute

The local description uses energy, complex amplitudes, a directed input, contact order and phase-preserving latches. It supplies causal order and a count of returns. No elapsed duration appears in its evaluation. The timed check evolves a Gaussian packet on a truncated chain by exp(−iHt/ℏ), removing the common offset 8 and using ℏ=1. With the same lead, coupling and incoming direction, the largest complex overlap discrepancy against the spectral integral fell from .000363 at 256 sites to below 8 × 10⁻¹³ at 512 and 3 × 10⁻¹⁴ at 1024. This is a check of a single scattering event in the primary apparatus. Neither complete multi-carrier time evolution nor a derivation of the Born rule is implied. A rescaling of energy with inverse rescaling of coordinate time preserves the phase. The model imports the action scale and lead dispersion. It supplies no universal speed or Lorentzian metric.

**The remaining clock assumption matters.** The entrance latch preserves all relevant coherence despite unequal arrival. It has no microscopic capture or release dynamics. In a post-score stress test the alternatives on the second return leave normalized tags of real overlap η. Tracing the tag multiplies the third contrast by η. At η=.95 the strong single-mode reading falls from .386997 to .367648, already outside tolerance. At η=0 it vanishes. This tag must distinguish the alternatives. A common record of order alone need not do so. The record is a physical coupling, not a change of time coordinates.

Each carrier costs mean energy 8 above the model vacuum. A sharp reference prepared in one rail costs 8 in mean excitation energy and an additional defect excitation costs 8 when present. The ideal splitter acts within a degenerate energy shell and changes mean energy by zero. The two carriers together carry mean 16, including on trials sent to dumps. Terminal impulse is evaluated at each energy before averaging. Carrier mass m and support mass 2m take opposite momenta with p²=4m(E−6)/3. Internal energy 6 completes the ledger. Mirroring reverses both signed means. This is a supplied nonrelativistic converter with m=5 and 7. It gives a correlated endpoint test, not an independent force measurement. The rod survey counts 4+d, 4 and 3 external pitch units. The matched pair fixes the spans by construction. No distance is derived.

| Record operation, w=.6 | Guide u=1 | Guide u=1/4 |
|---|---:|---:|
| Reused bit entropy on reaching 8, nats | .46259 | .49590 |
| Exported tape entropy on reaching 8, nats | 1.79379 | 2.12378 |
| Tape entropy averaged over last completed contact, nats | 1.70332 | 2.00223 |
| Number-read tape entropy on reaching 8, nats | 3.44555 | 3.44555 |

Copying each output into a fresh blank bit removed all later contrast. A returning unobserved two-site excitation matched one reused XOR bit in the otherwise closed reader. The complement calculation enumerates all tape words independently and recovers the tape entropies. This exported register is a finite quantum reservoir. A heat bath is absent. The branch averages condition on last contact and omit the stop record's .88206 nats. No history is claimed after a full inverse that erases it.

For a degenerate register prepared from independent maximally mixed thermal bits at temperature T, ideal isothermal reversible preparation invests kBT ln 2 per pure bit. Provisioning eight costs 5.54518 kBT, one costs .69315 kBT. The closed mode needs no copy tape. These budgets assume unused bits stay available. Initial sharp rail preparation from a maximally mixed two-rail sector would cost another kBT ln 2 per carrier under the same convention. Mean excitation energy is separate from this purity budget. No cost is calculated for shaping the energy packet, counter, latches, controller, router, pilot apparatus or bath. Tape von Neumann entropy, classical readout entropy and dissipated heat are different quantities.

## Physics ledger

| Area | New evidence or supplied law | Next way to falsify the transfer |
|---|---|---|
| Mechanics and waves | Signed terminal recoil from supplied masses and kinetic law | Measure support momentum independently of rail counts |
| Optics and electromagnetism | Dispersive phase and passive scattering model, no Maxwell source | Test complex reflection and transmitted energy of a physical network |
| Quantum foundations and information | Assumed Hilbert space and Born rule, finite record trace and interference | Measure the junction tag independently before recombination |
| Atomic and molecular | Prescribed levels and symmetric residues | Hold out a transition with unequal pair strengths |
| Condensed matter | Nearest-neighbor lattice with pendant states, no microscopic material fit | Compare a chain with a measured band and hidden side modes |
| Statistical mechanics and thermodynamics | Calculated tape spectra and conditional preparation budget | Calorimetry including release, reset and correlations |
| Fluids and plasmas | No continuum flow or dielectric dynamics | Compare collective dispersion and damping before transferring phases |
| Fields, particles and gauge | Number conservation and basis invariance, no gauge field equation | Close a loop with measured field energy and back reaction |
| Nuclear, strong and weak | No decay, binding or force calculation | Predict decay and recoil from separately measured spectral densities |
| Special relativity and clocks | Energy-based encounter count, no Lorentz test or two independent material clocks | Moving receiver and two unequal transitions |
| Geometry and distance | Independent supplied pitches, changed load at fixed span | Blind survey with varied pitch and unknown guide response |
| General relativity and gravity | No metric dynamics, G, stress source or gravity result | Full support and guide stress with signed matter and light responses |
| Astrophysics and cosmology | No expansion, radiation transport or astronomical fit | Separate dispersive propagation from an achromatic clock shift |

## Reproduction and evidence

Unzip the archive, enter LAW-0093 and run **bash verify.sh** with [these versions](environment.txt). Byte comparisons include floating-point output and the Z3 witness and may require the same builds. No sampled laboratory data or independent external review. The two implementations share one author, the case definitions and physics assumptions.

* [Frozen forecast](predict.py) → [locked rows](locked.json). [Boundary solver](evaluate.py) → [observed rows](observed.json), [entropy](entropy.json), [scores](checks.log). Keys are u, w, mode, extra length, orientation and defect. Inner rows are contacts 1–8 with columns 00, 01, 10, 11, cumulative miss, contrast, two impulses, signal rail 1 charge. Entropy rows are contact, survival, quantum and number-read entropies. Agreement to 1.01 × 10⁻¹³ across 384 rows.
* [Extension forecast](extra_predict.py) → [locked rows](extra.json). [Full boundary and inverse](extra_score.py) → [80 rows](seven.json) and [results](extra.log). First key 0=A, 1=B, second key width, same nine columns. Max implementation error below 5.1 × 10⁻¹⁴. [Figure](figure.py) uses column six at w=.6. [Time comparison](wave.py) and [convergence](wave.log). [Alternate pilots](transfer.log) and [tag and entropy checks](audit.log) are exploratory.
* [Lean](Guide.lean) checks 12 statements including integer calibration directions, uniqueness on common denominators, third-contact rational bounds, miss accounting and minimax inequalities. The numerical bounds evaluate the closed expression with the listed self-energies. The physical reduction and general polynomial proof are analytical. [Z3](guide.smt2) returns [two witnesses and eight exclusions](solver.log) over the reals for the rival, inverse, phase, tolerance and recoil equations. Both witnesses were replayed. The solver's first free example splits by only .00000718. Exact nonuniqueness alone does not establish a significant error. The registered example does.
* Background for the open-lead model comes from [Childs and Strouse, Journal of Mathematical Physics 52, 082102](https://arxiv.org/abs/1103.5077). For the dependence of erasure cost on accessible information see [del Rio et al., Nature 474, 61–63](https://arxiv.org/abs/1009.1630). Neither reference supplies these simulation results.

[The next test](next.md) targets the physical junction that receives the earlier carrier. The manuscript remains on hold. This study has no T/G allocation.

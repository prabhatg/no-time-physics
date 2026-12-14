# LAW-0095 · Which information predicts the two-particle signal?

[Issue 265](https://github.com/prabhatg/no-time-physics/issues/265) · [Design](https://github.com/prabhatg/no-time-physics/commit/b911636166b9197981dbe3bd784e7a493e900a75) · [Frozen currents](https://github.com/prabhatg/no-time-physics/commit/e9038462f3199c43455d5e575f7b7907f108f1d7) · [Frozen coupled models](https://github.com/prabhatg/no-time-physics/commit/02eb06d64b8969e28ef4b3f55a8908c2f588e204) · [Replay](../../archives/LAW-0095-replay.zip) · [SHA-256](../../archives/LAW-0095-replay.sha256) · [Next](next.md)

**A fixed-energy scattering calculation recovered the overlap signal.** The previous late-position calculation gave +.03236049. The new stationary detector forecast was +.0323610 and direct evolution gave +.03236085. The old result was known. The new test changes the detector and holds out packet and interaction settings. Across 15 settings, including controls, all six primary readings agreed within .000536 per launch. The tolerance was .01.

**An interaction invisible to separated calibration still changed the answer.** Reversing one link sign only when the other particle was beside the junction changed release by 4.26 percentage points and more than tripled the chance of a first detection on the incident side during overlap.

![Both models agree for separated launches and split during overlap. The joint phase increases incident-side detections.](flux.svg)

| Stationary prediction | Original junction | Joint phase changed |
|---|---:|---:|
| Release, S launched closer | .719961 | .719889 |
| Release, R launched closer | .719715 | .718728 |
| Release, overlapping centers | .707943 | .665378 |
| First detection on incident side, overlap | .025492 | .080628 |
| Signed contrast, overlap | +.032361 | +.052046 |
| S support impulse, overlap | −.083556 | −.134382 |
| R support impulse, overlap | +.098864 | +.159002 |

The separated controls differ slightly because the packets have tails. Their maximum primary difference was .001085. With a .01 calibration tolerance these particular controls cannot resolve the models. Exact single-particle scattering is unchanged. If the two candidates are identified at this calibration precision, one common overlap-release forecast must incur an error at least half their gap, .02128. An experiment with better precision or additional two-body data can distinguish them. We have not proved that one sign determines every possible local interaction.

## What the time comparison establishes

For this static open system, knowing the full complex input packet, Hamiltonian and detector law lets us compute integrated records without stepping a clock. The predictor still assumes the energy and length units, spatial lattice, an initial preparation surface, complex phase, an outgoing boundary condition, and irreversible detection. The time evaluator uses the same inputs and ℏ=1. The two descriptions are mathematically connected. Their agreement tests our implementation and identifies sufficient data for this observable. It does not decide whether time is fundamental.

### The bounded system

Two distinguishable carrier slots occupy sites (x,y) on a square configuration lattice, with 160 sites on each axis in the primary calculation. Hopping is −1/2 times a unitary matrix, with the adjoint in reverse. The bare band is bounded within [14,18] including the center 16. Five internal channels give 128,000 complex components before rail copies and 512,000 for four incident rail amplitudes. The closed lattice contains no controller schedule.

The first arrival can leave a charge in a memory and a neutral outgoing excitation. The second can convert that charge into a traveling pair. The five channels are empty memory, S stored, R stored, release after S storage, release after R storage. A record identifies the final successful edge, not necessarily the first passage on a trajectory with recrossing. Number-conserving rotations S and R on bonds (0,1) have squared capture and release amplitudes .9 and .8. A rail mixer with angle +π/6 or −π/6 acts in the released channel. The [protocol](protocol.md) and [case file](design.py) specify the full matrices, signs and input boundary. All are assumptions or calibrations. No output was fitted to a clock reading.

Changing the order of the two matrices by exchanging the assigned links reversed C from +.032361 to −.032361. Setting both equal, a deliberately unmatched control, gave zero release. The matched hidden rival changes only the x bond at y=1 by a factor −1. It changes a joint loop phase. Flipping an internal basis and transforming every attached link and analyzer cannot do so. With a basis choice on each quadrant the only nontrivial seam has matrix K=S†R†SR for y>0 and identity otherwise. Its eigenvalues were used in the solver. Neither single-particle dispersion nor the loop matrix by itself fixes a packet result. The input amplitudes and their relative phases matter.

### Detectors and spectral calculation

The two coordinate lines each terminate in two absorbing layers. W is the sum of four nonnegative local rates Wₛ. The detector active on a given launch removes both slots, recording its side, memory channel and output number rails. It is a model for the first detection. The incident-side rate differs from a count of negative final positions and from an asymptotic reflection probability. The stationary solver treats the sink as a physical boundary condition. It is not an infinite lossless exterior.

With H measured relative to 16, set A=H−iW. Define the resolvent G(E)=(E−A)⁻¹. For a detector projection P that commutes with its rate, the total probability computed in the two representations is

    ∫₀^∞ 2 ‖P √Wₛ exp(−iAt) ψ‖² dt
      = ∫₋∞^∞ ‖P √Wₛ G(E) ψ‖² dE / π .

This follows from the one-sided Fourier transform and Parseval's identity. Every eigenvalue of the finite A has strictly negative imaginary part. If an eigenvalue were real, the imaginary expectation would force zero amplitude on the absorbing layers. At a zero outer row the lattice equation and invertible hopping force the adjacent interior row to vanish. Repeating this gives the zero eigenvector. Thus there is no permanent dark state of this finite detector problem. It does not exclude bound states if the detector is removed. The finite-time remainder is explicitly retained.

The [stationary solver](stationary.py) diagonalizes the one-dimensional open half-chain and both y parity sectors using complex-symmetric normal modes. The two half planes are joined on a seam. For the left and right boundary vectors L,R, the uncoupled left response b, half-plane surface Green matrix g and diagonalized link U, solve

    L = b − g U† R / 2 ,     R = −g U L / 2 ,
    (I − g U† g U / 4) L = b .

The right half has no source. Reconstruct the four detector layers, rotate back to physical channels and integrate their individual rates. A small-box sparse inverse checked the implementation. Its guided pulse has negligible launch norm in that tiny box, so the full-scale guided comparison below is the informative check.

The [time solver](timed.py) instead uses the [physical lattice equations](motion.cpp), factors out i^(x+y), and advances real and imaginary components by fourth-order Runge–Kutta. It integrates all absorbing currents at the same four stages. It does not call the seam solver. The Gaussian shapers are independently evaluated with a rational polynomial in one calculation and an explicit partial-fraction sum in the other. Both implementations have one author.

| Numerical check | Maximum absolute difference |
|---|---:|
| Six primary outputs, stationary and timed through 560 | .000536 |
| Same comparison through 280 | .002467 |
| All reported transport outputs through 560 | .000800 |
| Time step 1/4 versus 1/8, four selected settings | .000069 |
| Time-run probability closure including residual | .0000175 |
| Largest remaining probability at 560 | .001774 |
| 320 versus 640 energy samples, including side rates | .000143 |
| Wider and more distant detector, four settings, including side rates | .004613 |
| Integrated flux versus admitted weight on the primary grid | 4.31 × 10⁻⁸ |

The midpoint integration uses [−2.2,2.2]. Numerical closure does not certify every spectral bin. Detector changes are physical as well as numerical. Times and widths are in model units. Rates are deterministic expectations with no laboratory uncertainties. The mixture of 3/8 S-earlier and 5/8 R-earlier has forecast C=−.076372 and maximum error .0000093. Its agreement is a linearity check. Guide A and B inputs from [LAW-0093](../LAW-0093/README.md) gave C=.070051 and .121508. Their second signed impulses were −.01128 and +.20736. Aperture losses were .16537 and .14035. The guide contrast is therefore not a pure phase measurement. The swapped B preparation reversed C at identical admitted weight. All per-launch scores keep those failures.

The primary impulse readout spends two kinetic units on two independent carrier/support pairs, with masses m and 2m, m=5,7. The impulse per rail is ±√(4m/3). It is a correlated output of number counts. The spatial survey uses assigned site counts. Changing launch distance from 48 to 59 moved C to .036319. We did not derive the pitch or reconstruct distance from clock phase.

## Two material clocks sharing a finite energy budget

The [second registration](coupled.md) makes a stronger test of changing one clock while keeping the other calibrated. Each counted release enables a precharged Q=2 module *instead of* the original impulse analyzer. A two-level clock has gap .21. A three-level oscillator has excitation energies 0, .135 and .246. The spectra are idealized. These are not measured lines of named substances. The detector supplies the release and output rail probabilities. A coherent conversion of the full lattice wavefunction to clock matter has not been derived.

In units c=ℏ=1, two masses 5 and 7 and a shared mobile support M=10 or 30 start with zero net momentum. For rail directions u,v=±1 their momenta are up,vp,−(u+v)p. The fixed total energy requires

    √((5+a)²+p²) + √((7+b)²+p²) + √(M²+(u+v)²p²) = 12 + M + Q .

For each pair of rest excitations a,b there is a unique positive p because the left side is strictly increasing for p>0 and both gaps together cost less than Q. Momentum cancels in every sector. The outgoing guide constrains one coordinate X=u(x₁−x₀)+v(x₂−x₀). Independent pitch marks set L=0,7,19,43. Each of six paths accumulates phase pL before inverse flux-normalized Fourier mixers. All paths have equal energy and the apparatus must preserve their coherence. The input and inverse mixers, ideal support dynamics and mechanical lengths are supplied.

The independent calculation integrates the mass derivatives of the action. Put V=∂E/∂p. Changing rest mass mᵢ gives ∂(pL)/∂mᵢ=−L mᵢ/(Eᵢ V). Here L/V is the transit time in the collective coordinate and mᵢ/Eᵢ converts that to a proper-time factor along a ray. No common transit time is imposed on the six sectors. With time-run weights the maximum transfer error was .000589 across 240 configurations. At fixed port the two kernels agreed within 4.4 × 10⁻¹⁴. The 240 rows reuse the same detector results and channel laws. They are not independent experiments.

**One-clock calibration fails to predict the joint phase.** Grant the rival the exact phases with only the first clock excited and with only the second excited, including their recoil corrections. Its prediction is φᵢⱼ=φᵢ₀+φ₀ⱼ−φ₀₀. This allows separate phases even for the oscillator's different levels. A scalar interval acting through additive, branch-independent phases is a special case.

For the original, zero-extra-force model this rival missed joint return by more than .01 on 48 of 120 rows, including null and control cases in the denominator. For S earlier, M=30 and L=7 the stationary joint probability was .347822, the checked result .347817 and the rival .367984. The same-weight gap .020163 only narrowly cleared the registered .02 prediction. Adding an uncalibrated .035 i j rest-energy term changed one joint return by .08485 despite identical one-clock calibrations. These tests cannot uniquely identify a new interaction.

### Why there is a joint effect even without an extra force

For the unmodified energy E(p,a,b), define positive i=−pₐ and j=−pᵦ. At fixed total energy, Eₐᵦ=0 when p is held fixed. Implicit differentiation gives

    Eₚ pₐᵦ = −(Eₚₚ i j + (−Eₚₐ) j + (−Eₚᵦ) i) < 0 .

Every term in parentheses is positive for the massive carriers and p>0. Integrating the mixed derivative over the two gaps shows the unwrapped phase rectangle L(p₁₁+p₀₀−p₁₀−p₀₁) is strictly negative at L>0. This result comes from fixed energy shared by two clocks and a support. It survives when the support has no net kick. It does not require gravitational coupling. A nonzero phase could still be a multiple of 2π. The tested basic rectangles at L=43 were between −.644 and −.217 rad across the two support masses, signs and oscillator excitations. The signed effect tends to zero with the gaps.

A phase matrix with a nontrivial rectangle cannot factor into two independent pure phase vectors. The maximum conditional two-copy antisymmetric probability was .016815 at M=30, L=43 with opposite momenta. This is a path-amplitude test requiring coherent access to the kinetic channels, not a claim about two isolated internal density matrices. A perfectly distinguishing record of all six sectors reduces joint return to 1/6 per release and erases the distinction. In a post-score Gaussian support-marker check, resolving only support recoil left a .01077 gap in the S-earlier example because opposite momenta never kick the support. A full path record eliminated the gap. Classical correlated noise and mixed preparations have not been excluded as descriptions of limited port statistics.

## An alternative gravity and pressure check

On different trials the same release flag enables a quasistatic source preparation. This separate scaling benchmark uses G=c=1, not the mass of a microscopic excitation. A shell at areal radius R=40 or 100 has proper mass μ=4 or 6, flat interior, Schwarzschild exterior, signature (−+++), and time normalized at infinity. Static junction conditions require

    f = 1−μ/R ,     M_ADM = μ−μ²/(2R) ,
    surface pressure = (1−f)²/(16π R f) .

An interior light pulse received at infinity has frequency ratio f. At radius 2R a static material probe requires outward proper acceleration M_ADM/(4R²√(1−M_ADM/R)). At R=40 the successful transfer of 2 local units changes the exterior mass by 1.75, binding by .25, frequency ratio by −.05, pressure by +7.6392 × 10⁻⁶ and required acceleration by +.00031030. The naive mass increment 2 overpredicts by 14.29%. At R=100 the exterior gain is 1.90.

The ideal distant bank loses the ADM increment. Local deposition and binding are distinct parts of the same ledger. The source pressure is imposed at both endpoints. No stability, transient deposition, shell assembly, radiation history or gravitational field of the junction itself is modeled. Independent inversion of the shell matching equation and static observer calculation gave a maximum conditional difference below 6 × 10⁻¹⁴. With time-run release weights, the maximum scaled transfer error in the 30 rows was .000530. The unconditional changes factor into release probability times the selected endpoint change. They therefore contain only one new scalar from the detector. Replacing the stochastic source by its mean proper energy would overestimate mean ADM mass by 4P(1−P)/(2R). This is a nonlinear consistency check, not gravitational evidence for the event law.

## Cross-sector ledger

| Area | Current evidence and assumptions | Next falsifier |
|---|---|---|
| Mechanics, material waves | Joint flux, signed recoil, finite common support, assigned pitch | Moving guide and finite support with independent momentum meter |
| Special relativity | On-shell kinematics and action derivatives supplied in the transducer | Boost the complete apparatus and test joint records |
| Quantum information | Coherent branch phases, marker control, Born rule assumed | Accessible two-copy measurement versus classical correlated mixture |
| Atomic and molecular | Assumed doublet and anharmonic triplet | Measured lines with a common phase calibration |
| Optics and electromagnetism | Seven-mode shaper and relative link signs supplied | Dynamical Maxwell source and calorimetry of the phase element |
| Condensed matter | Dispersive hopping and order-dependent scattering | Real material band, defect geometry and contact width |
| Thermodynamics and statistics | Categorical entropy, Markov removal, energy modules and shell binding | Detector heat, reset work, inaccessible histories and detailed balance |
| Fluids and plasmas | Static surface stress only, no flowing medium or plasma response | Finite shell equation of state, collective modes and stability |
| Particle, strong, weak and nuclear | No scattering amplitudes or decays from these forces | Independently measured nuclear spectra and weak branching ratios |
| Geometry and ranging | Distance supplied independently of phases | Blind survey with moving endpoints |
| Gravitation | Two static GR endpoints, signed light and material probes | Include a conserved dynamical source and both reservoirs |
| Astrophysics and cosmology | No astronomical calibration or expansion prediction | Separate dispersive and common shifts in independent spectral channels |

The replay's categorical record entropy was 1.17643 nats. Categories are two release histories, storage, bypass, unresolved and rejected. The entropy calculation alone normalizes rounding and integration drift. Ideal asymptotic erasure of a degenerate classical tape without side information would cost this many kBT per launch. The environment of the Markov absorber is absent, so no total heat or resource efficiency follows.

## Reproduction and scope

Extract the compact ZIP, enter LAW-0095 and run **bash verify.sh** with the [recorded versions](environment.txt). The ZIP regenerates the three raw spectral arrays whose hashes were frozen before timed scoring. They are also provided directly in the study directory. The default five workers may be lowered with WORKERS. Byte equality is specific to the numerical builds. Widths, rotations, orientations and launch metadata are in [design.py](design.py). No random draws. Independent algorithms, one author, no laboratory data or external review.

* [Stationary protocol](protocol.md) · [combiner](combine.py) · [320](grid320_68_12.npz), [640](grid640_68_12.npz), [larger detector](grid640_80_16.npz) · [summary](grid640_68_12.log). NPZ spec axes are energy bin, case, detector (x−,x+,y−,y+), five channels and 00,01,10,11. The idx array selects cases. Entries include bin width. [Figure](figure.py) divides out the bin width for the density plot. JSON files hold admitted weights and flux summed before rounding.
* [Time records](propagation.json) include admission, flux at 560, remaining channels and flux at 280. Keys end in inverse step. [Score](score.py) uses step 1/8 where available. [Outputs](scores.log) begin with release, contrast, two impulses and two order records, followed by side weights, stored and empty. Error columns are late and earlier six-output errors, residual, closure, step change, energy-grid change, detector change, all-output error and entropy. Unvaried changes are printed as zero.
* [Coupled registration](coupled.md) · [predictor](coupled.py) · [predicted rows](ports.json) · [independent integration](check_ports.py) · [matter data](matter.json) · [scores](matter.log) · [post-score audit](audit.log). Keys are case, M, L and extra energy coefficient. Outputs are first, second and joint return, support kinetic energy, signed impulse and a port-weighted path witness. The conditional kernel's fifth value is mean momentum magnitude before orientation. Gravity outputs are frequency ratio change, acceleration, ADM gain, pressure and binding change.
* [Lean](Junction.lean) checks 15 restricted statements including induction for empty rows, basis changes, scaled minimax and mass arithmetic, additive-phase obstruction and the mixed derivative sign given coefficient signs. [Z3](junction.smt2) returns [nine exclusions and two witnesses](solver.log). The minus-link and full-turn witnesses are exercised in the numerical work. The operator, Fourier, relativistic and junction derivations remain analytical. No formal proof of continuum dynamics or universal necessity is claimed.

Background on [energy-resolved flux](https://sites.unimi.it/cdtg/download/notes/Wavepacket-analysis.pdf), [two-particle scattering](https://arxiv.org/abs/1412.8374) and [static thin-shell stresses, equations 3.11–3.12](https://arxiv.org/abs/2604.05980). These sources do not supply the model scores. [Next test](next.md). No T/G allocation. Manuscript on hold.

# LAW-0116 • What do clocks and radiation leave out?

Two simulated devices can agree on both clock totals and total radiated power while sending momentum in opposite directions. One observer at the hub can tell the motions apart by keeping **the order of two echoes**. A second ambiguity survives even perfect knowledge of the radiation from prescribed motion. A hidden mechanical resonance changes what happens when the drive is released.

[Stress and reaction](theory.md) · [Quantum test](quantum.md) · [Proofs, data and replay](replay.md) · [Next comparison](next.md)

![The right and left echo delays trace the same leading ellipse in opposite directions for the two motions.](echo-loop.png)

## Which record distinguishes the motions?

Two masses on opposite sides of a movable hub oscillate in two modes. E stretches the arms. H moves the tips together while the hub moves the other way. Keep E fixed and put H a quarter cycle ahead or behind. Each tip traces a sinusoid with the same speed distribution in both runs. Both model clocks on the positive tip integrate the same kinematic proper time in the two runs. Their gaps differ, so the two clocks do not have the same phase as each other.

| Reading for one cycle or its mean flux | H phasor +iA | H phasor −iA |
|---|---:|---:|
| Clock A phase relative to rest, rad | −2.41505 × 10⁻⁶ | −2.41505 × 10⁻⁶ |
| Clock B phase relative to rest, rad | −6.58506 × 10⁻⁶ | −6.58506 × 10⁻⁶ |
| Radiated power | 4.75518 × 10⁻¹⁸ | 4.75518 × 10⁻¹⁸ |
| Outward x momentum per unit time | +3.96391 × 10⁻¹⁹ | −3.96391 × 10⁻¹⁹ |
| Oriented echo area divided by A² | −51.06130 | +51.06130 |

[Flux and clocks](directions.csv) use angular frequency .6, load contrast .2 and A=.001. [Echoes](echoes.csv) use the same world lines. Set c=G=1 and one equilibrium arm length to one. Angular phase uses exp(−iωt). In the **linearized stress calculation**, reversing the quadrature changes the sign of the part of the angular intensity odd in viewing direction. Integration over the sky removes it from the power and preserves it in the momentum. The recoil on the device has the opposite sign. Accumulated recoil is outside the prescribed trajectory calculation.

### A new test using the two arms

After inspecting the flux and clock outputs, we [specified this test](echo-plan.md) before computing the new delays. Pair a right and left echo at each hub reception. For each echo subtract the hub clock reading at its emission from the reading at reception. Call these round-trip durations R and L. Keep the ordered pairs for one cycle. A polygon joining adjacent pairs gives the signed area, an estimate of $\oint R\,dL$. No remote clock synchronization or uniform sampling is required. The hub clock, the distinct echo labels and the cycle boundary are supplied.

At first order, dropping a common rotation of the phase origin, the cosine and sine coefficients of R and L divided by 2A are $(1-\epsilon,k)$ and $(1+\epsilon,-k)$, where $k=s(1+1.25\cos\omega)$ and $s=\pm1$. Each amplitude is unchanged by flipping s. The determinant is $-2k$, so the area divided by A² is $-8\pi k$. Monotone reparametrization leaves the oriented curve unchanged. Reversing the sequence reverses its area.

The [independent flight solver](echoes.py) intersects the actual moving world lines with both null legs, then integrates the hub proper time. It retains finite-amplitude effects within the prescribed flat geometry. The largest relative deviation from the leading area was 2.46 parts per million or less. Halving A reduced it by a factor of about four. Varying the reception schedule and refining the polygon shifted the extrapolated values by less than 4.4 × 10⁻¹² relative. Pure stretching produced less than 4.1 × 10⁻¹⁴ normalized area. The two finite-amplitude magnitudes need not coincide exactly.

**What this says about time.** Clock totals alone discard the orientation of this motion. The echo record recovers it. The calculation still uses a common evolution parameter, a clock law and a light cone. It does not derive duration from order. Both clocks share a prescribed world line and proper-time law, and the arm lengths are supplied independently of the ranging calculation.

## How much of the force can waves predict?

![Separated response, hidden resonances, hub separation after release and two-control entanglement.](summary.png)

The [candidate action](principle.md) couples a conserved stress perturbation to a weak linear field. For spatially disjoint compact devices, the difference between in-phase and opposite-phase powers gives a signed interference spectrum. In the single-pole model, with no extra nonlocal interaction, its broadband integral determines the force between the devices. The largest discrepancy against direct delayed propagation was 4.17 × 10⁻¹¹ or less in response units divided by Gm². At frequency .6 the complex response changes from .356138 + .106726i at separation 4 to .104867 + .082519i at 5. Isolated powers lose the relative sign. Parallel stresses alone also leave the proposed scalar share unconstrained.

At the emitting device, two local coefficients enter as stiffness and mass. Even after calibrating these, two hidden oscillators can match an extra .01 at frequency .4 and leave **every gravitational power for prescribed motion** unchanged. The second frequency and release distinguish them.

| Additional resonance | Added response at .6 | Driven hub amplitude at .6 | Hub phase, rad |
|---|---:|---:|---:|
| 1.2 | .0600000 | 2.78237 × 10⁻⁵ | −.0191254 |
| 3 | .0517969 | 2.83411 × 10⁻⁵ | −.0194810 |

The [steady drive](driven.csv) acts on H with force amplitude 10⁻¹⁵. Reading a finite pressure reference as static overstates the force by 9.89% at .6. A fixed velocity port calibrated at .4 underestimates damping by a factor of 5.0625 at .6. Positive mixtures with poles above or at 1.2 give an added response greater than .050625 and at most .06. Removing the gap admits .30375. [Derivation and kinetic budget](theory.md).

In the separate [release](release.csv), initial strain energy is 3.561 × 10⁻¹² in both models. The peak difference in hub position is 9.54 × 10⁻¹⁰ arm lengths. Resolution changes that difference by .305% or less. The maximum relative energy residual is below 7.6 × 10⁻¹⁵, including mixed kinetic energy. The oscillator bath retains energy. Its content at finite time cannot all be counted as escaped radiation.

## Does the delayed force entangle two controls?

For two synchronized, sign-controlled pulses of duration 16, the [quantum model](quantum.md) gives the following smallest eigenvalue of the partially transposed two-control state. Negative values certify entanglement within the model.

| Separation | Field only, vacuum | Also tracing three local oscillators per device |
|---|---:|---:|
| 4 | −.087735 | −.064659 |
| 5 | −.015813 | +.001726 |

Increasing the separation makes the same residual record sufficient to remove entanglement in this example. At separation 4 the pulse of duration 1 ends before the earliest possible response at 1.28. Its calculated pair angle is zero to numerical accuracy. An instantaneous static force would give .00538 rad. At duration 16 the delayed result is .101977 rad using ℏ=10⁻¹⁵. With the clock calculation's ℏ=.0001 that angle is only 1.02 × 10⁻¹² rad. These are deliberately different sensitivity regimes.

Local correlated phase noise alone fails to reproduce a negative eigenvalue. A programmed direct pair interaction plus that noise reproduces the entire final state. The result cannot identify a quantum gravitational mediator. The work estimate assumes reversible control, with no autonomous preparation or reset.

## Correction to LAW-0115

The earlier stress-to-strain conversion missed a factor of two. Use [these corrected amplitudes for all 270 rows](optics115-corrected.csv). The [independent integration](correction.py) projects the transverse metric and checks the signs of both arms. The plus, cross, common and arm amplitudes double. The power, inferred scalar fraction and angular cancellations are unchanged. The original data remain available. [Normalization argument](theory.md#instrument-transfer-and-correction).

## Scope and next tests

| Area | Supplied or tested here | What could overturn the transfer |
|---|---|---|
| Mechanics, waves, condensed matter | Springs, hub, constrained stress, positive oscillators | Resolve link propagation and test the extra poles independently |
| Relativity, gravitation, astrophysics | Minkowski background, retarded linear pole, supplied G and c | Find another pole or an unexplained force between disjoint sources |
| Optics, electromagnetism | Ideal reflections, weak strain, light transit | Include finite photons, recoil and propagation through the perturbed geometry |
| Atomic and molecular clocks | Two supplied energy gaps on one tip | Compare different materials on independent trajectories with the same action scale |
| Quantum information, statistical mechanics | Gaussian field and thermal local records | Replace the prescribed unitary by local interactions and retain the battery outputs |
| Thermodynamics | Reversible peak work bound | Measure full preparation and erasure costs |
| Fluids and plasmas | No equations added | Replace rigid links with compressible or magnetic stress and measure the phase |
| Particles, nuclear, strong and weak interactions | Universal coupling assumed, no microscopic derivation | Exchange equal total energy between different binding mechanisms |
| Cosmology | No expansion dynamics | Retest the spectral relation over independently calibrated, expanding paths |

[LAW-0117](next.md) asks whether a finite, locally triggered apparatus can infer the momentum sign from its own echoes once light and the actuator carry momentum too. No new T/G allocation. The manuscript remains on hold.

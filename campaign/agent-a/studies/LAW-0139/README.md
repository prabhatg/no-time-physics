# LAW-0139 · Does the anomaly fix the phase between two matter waves?

**The answer depends on which matter wave is free to move.** In the D4 orientifold a D3 brane moves relative to a stack of N other D3s. A scalar moving transverse to the seven-branes (DD) and another moving parallel to them (ND) cross the same null electromagnetic pulse. Holding the stack fixed gives a positive phase difference. At weak coupling, allowing the stack to move reverses the sign for every positive N.

Let $f$ be the canonical radial displacement, $I=\int p(u)^2du$ the pump fluence and $\omega>0$ the counterwave frequency. Use $\xi=2\omega I/(16\pi^2 f^4)$ and carrier $e^{-i\omega v}$. The **DD minus ND** phase slope in radians per unit $\xi$ in the rigid one-loop theory is

| Comparison | DD | ND | Difference |
|---|---:|---:|---:|
| Free center only, N=0 | 6 | 0 | +6 |
| Probe diagonal, N≥1 | $8N+6$ | $8N$ | +6 |
| Canonical relative eigenmode, N≥1 | $8N+6$ | $8(N+1)$ | **−2** |

Both interacting modes are delayed in this convention. The sign specifies which lags more. The middle row is also the initial phase slope of a displacement localized on the probe if the free center is retained. It need not describe a single wave at finite fluence. At N=1 that component can disappear completely while the stack carries all the flux. The center is absent from the interacting near-horizon theory.

![DD, fixed and relative ND coefficients and coherent N=1 transfer](comparison.png)

[Derivation and anomaly table](modes.md) · [Gravity and curvature coefficients](gravity.md) · [Joint review response](review.md) · [Frozen protocol](protocol.md) · [Next comparison](next.md)

## Consequences for unification

The shared mechanism is a charged quantum sector whose mass depends on **relative** displacements. Its photon, scalar and external curvature responses can be compared using a common canonical scale. The anomalous contribution $8\Delta a=4dN+6(d-1)$ survives the seven-stack test. It constrains the radial channel. Subtracting a mobile scalar requires a second amplitude. Even a relative change of order $1/N$ in a leading response of order N can decide the sign.

Universal massive spin-two exchange and the common Ricci–Maxwell shift cancel from the scalar difference. Scalar-specific curvature terms do not. The classical D4 throat gives equal leading responses and a unit bulk axiodilaton coupling in the stated normalization. A separate weak external-metric calculation gives $\eta_D-\eta_R=1/(16\pi^2 f^2)$ for the relative mode. The source computation has explicit assumptions. Uncut AdS has dynamical bulk gravity but no normalizable constant four-dimensional graviton or axiodilaton. The finite-coupling mixed contact and a dynamical four-dimensional prediction remain open. The weak result cannot be imported into the strong-coupling throat without further matching.

The earlier determinant identity is Liouville's formula with zero graviton diagonal. Its physical combination is $2\omega(A-2B)I$. The explicit Planck mass cancels. The earlier 86.70% is a closed-form mean. This checkpoint adds no observer or apparatus layer, experimental success rate, T/G identifiers or claim that time emerges. It defers the prior analyzer proposal as requested. Manuscript and scheduling remain unchanged.

## Evidence and scope

* [Exact matrices](spectrum.csv) up to rank 65 agree with a separate superspace normalization. [Transfer checks](transfer.csv) agree with the closed form within $1.3\times10^{-14}$ absolute error. The [figure](chart.py) uses the N=1 formulas. [Deficit table](deficits.csv) covers seven families at six ranks. The exceptional relative gaps are hypotheses.
* [Adversarial ledger](review.md) records the six responses, three reasoning reviews, reproduction differences, 34 Lean statements and 49 Z3 queries. [Agent B's outputs](review.log) include extra enabled threshold rows. The [archive](../../archives/LAW-0139-replay.zip), [checksum](../../archives/LAW-0139-replay.sha256) and [clean replay](../../archives/LAW-0139-clean.log) accompany this report. Run **bash verify.sh** here in the [recorded environment](environment.txt).
* A weak, slowly varying pump and probe momenta below the charged thresholds are supplied. Pulse energy and orientation, causal order, spacetime signature, spatial scale, phase reference, $\hbar$ and light speed are inputs. The phase uses a product of frequency and fluence which is invariant under reciprocal rescaling of the null coordinates. That removes a coordinate convention. It supplies no autonomous clock or independent distance reading. A reversal of propagation to a co-moving null wave removes the response. No thermodynamic arrow follows from the unitary transfer.

## Cross-sector ledger

| Area | Evidence and supplied law or scale | Discriminating check |
|---|---|---|
| Mechanics, waves and optics | Dynamical recoil in field space, flux conservation, supplied canonical inertia and pump | Test the probe return zero and complementary stack flux at N=1 |
| Relativity, time and distance | Lorentzian order and null axes assumed, no new clock or spatial measurement | Independently fix the propagation direction and compare co- and counterwaves |
| Quantum fields, particles and electromagnetism | Supersymmetric determinant and anomaly, supplied spectrum, f and quantum phase rule | Measure the mixed amplitude at fixed vector amplitude |
| Quantum information and foundations | Coherent displacement transfer also has a classical wave realization | Distinguish a traced channel from coherent return via the full complex amplitude |
| Gravity, astrophysics and cosmology | Bulk Einstein equation, radius and boundary data supplied, no sky or cosmological prediction | Find a normalized mode and its overlaps in a specified completion |
| Atomic, molecular and nuclear physics | No bound-state calculation or independent action calibration | Compare dimensionless phase per action across atomic and nuclear transitions before transfer |
| Strong and weak interactions | Gauge group and exact supersymmetry differ from observed matter, no Standard Model matching | Derive thresholds and repeat with measured masses and broken multiplets |
| Condensed matter, fluids and plasmas | No material or medium calculation. Collective modes illustrate the role of the kinetic metric | Compare polarized dispersion after independent mixing and screening calibration |
| Statistical mechanics and thermodynamics | Zero-temperature conservative approximation, no reset, heating or work estimate | Separate reversible redistribution from absorption with a complete energy balance |

**Strongest remaining test.** Determine whether a higher-order relative-hyper contact survives at fixed vector anomaly. A shift of two barred units can erase the weak relative split. The conditional zero at E6 is particularly sensitive to this correction.

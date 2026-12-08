# G98 · Local magnetic propagation and an electric constraint that cannot repair itself

One update after the first electric response to a unit magnetic preparation, the neighboring plaquette carried **+0.25** units of flux. The source plaquette subsequently reached **−0.75**. A separately written Fourier solution predicted all three field components at six stations over 25 fronts in four preparations to **5.0×10⁻¹⁶** in normalized field units. Keeping the initial magnetic pattern fixed missed a signed reading by 1.75. [Local observations](observations.csv) · [Frozen predictions](forecast.csv) · [Field profiles and dispersion](figure.svg)

| Positive-orientation flux fixture | Magnetic flux at n−1/2 | Flux at n+1/2 | Bottom + right − top − left electric field at n |
|---|---:|---:|---:|
| Neighbor, positive preparation | +0.25 | +0.25 | 0 |
| Neighbor, reversed preparation | −0.25 | −0.25 | 0 |
| Source, positive preparation, later | −0.75 | −0.50 | −0.50 |
| Source, reversed preparation, later | +0.75 | +0.50 | +0.50 |
| Beyond the dependency front | 0 | 0 | 0 |

The pickup's zero and gain were fitted on three independently specified constant-flux specimens; the raw transfer was 0.125 + 1.25Φ. The fixture includes both raw and decoded readings, the four directed electric-edge values and the next magnetic reading. With h=1 and Δt=0.5, the loop voltage predicts each flux increment by Faraday's law. The sign is for the positive counterclockwise boundary. The registered zero at the outside cell follows from the finite support of the local stencil. [Flux/edge fixture](field_samples.csv) · [Pickup bench](calibration.csv)

## Independent prediction and constraint control

The local executor advances B by the oriented circulation of E around a face. It advances the edge E variables by differences of the adjacent new B values. In normalized units these operations are discrete Faraday and vacuum Ampère updates on a periodic square lattice. The forecaster evolves the exact standing-wave coefficients of the same staggered lattice law, including its dispersion, and inverse-transforms them. It does not advance the nearest-neighbor stencil. Both calculations are finite-dimensional simulations of the supplied field dynamics.

The divergence of the curl cancels at every vertex. The clean positive and negative preparations held div E at zero at the precision of the saved run. A deliberately invalid initial longitudinal gradient gave a peak of **0.5** in the same units. This entire defect map persisted, and B evolved identically to the clean run. This control distinguishes conservation of Gauss’s constraint from enforcement of valid initial conditions. Lean checked local integer-ledger cancellation and Z3 found no counterexample to the real local curl identity. These algebraic checks do not formalize the simulation or its energy and dispersion results. [Diagnostics](diagnostics.csv) · [Lean theorem](formal/Gauss.lean) · [Real-arithmetic query](formal/gauss.smt2)

The periodic staggered energy is Hₙ=h² Σ(|Eⁿ|²+Bⁿ⁻¹ᐟ² Bⁿ⁺¹ᐟ²)/2. Periodic summation by parts pairs the new B difference with the electric curl, so the magnetic cross-term cancels the change of the electric square. On the clean positive run Hₙ started at 0.5 and drifted by at most 5.56×10⁻¹⁷. Pairing raw B² at its half-time with E² at its integer time instead gave values from 0.5 to 1.0. Those values illustrate the importance of stating the energy measurement's timing. The injected defect adds static longitudinal energy to the supplied initial preparation.

## Speed and physical scope

For a fixed oblique mode in a square of side 32, its measured phase-speed ratios to the supplied c were **0.950036**, **0.988169** and **0.997083** on 16, 32 and 64 cells per side. The spatial and temporal mesh spacings were halved together. The errors in phase speed relative to c shrank by factors of 4.22 and 4.06. The square metric, periodic identification, staggered preferred fronts, unit constitutive coefficients and c=1/√(με) are inputs. The model has no charged matter, backreaction, source satisfying a dynamical continuity equation, quantum measurement or Planck-scale derivation. The phase convention for a charged interferometer must be supplied separately. [Measured dispersion](dispersion.csv) · [39 frozen checks](checks.csv)

A secondary units table illustrates an external calibration choice. Identify one G98 cell with a G92 standard tile and one unit of G98 time with the zero-source one-way traversal of that tile. The actual G92 round-trip stamps then correspond to nine baseline A ticks or six baseline B ticks for six full G98 updates. This conversion introduces the identification explicitly; no G92 clock participated in the electromagnetic calculation. [Original G92 standards](G92_standards.csv) · [Axis conversion](axis_units.csv)

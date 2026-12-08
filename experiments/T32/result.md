# T32 · A local Ramsey spin follows a finite energy transfer before capture

Two model energy units started at site 3. On the normal preparation the stationary capture records ultimately held **1.30 units at site 3, 0.40 at site 6, and 0.30 at site 9** per launch. The spin at site 9 gave a weak residence reading of **0.150000 ℏ/J**. Reversing the launch gave **0.650000** on the same detector at the same mean waiting time of 1. Cutting the hopping and launching at site 3 gave zero phase despite the finite waiting time. [Measured energy for downstream field calculations](source_ledger.csv) · [Ramsey results](measurements.csv)

| Preparation | First-click rate κ | Destination residence forecast (ℏ/J) | Measured weak spin reading |
|---|---:|---:|---:|
| Normal, start at 3 | 1 | 0.150000 | 0.150000 |
| Slower capture | 0.5 | 0.564706 | 0.564706 |
| Faster capture | 2 | 0.018750 | 0.018750 |
| Reverse, start at 9 | 1 | 0.650000 | 0.650000 |
| Cut, start at 3 | 1 | 0 | 0 |

The unmonitored three-site chain has neighboring hopping g/√2. Relative to the common bare energy phase, the end-launch amplitudes at time t are (1+cos gt)/2, −i sin(gt)/√2, and (cos gt−1)/2. Uniform shelving multiplies survival by exp(−κt). Hence the destination's capture probability divided by κ equals its pre-click integrated occupation. The conditional spin adds opposite local energies ±χ/2 and leaves its orientation in the stationary record. Its outgoing X and Y populations are summed across all destinations. The derivative Y/χ at zero coupling independently reads the occupation of site 9. The isolated calibration used a known unit-rate click distribution. All final spin responses were measured with a separately assembled six-dimensional generator; the largest weak-limit error was 5.99×10⁻¹⁰ ℏ/J. [All finite-strength analyzer outputs](ramsey_counts.csv) · [Checks](checks.csv)

The exchange Hamiltonian is static, and the carrier has only three active sites and three possible permanent record sites. The supplies are the initial bare excitation, its support and coupling network, the initial polarized spin, and an ideal memoryless monitor. Each shelving event moves one fixed bare gap into an equal record gap. The ledger distinguishes active bare energy, both hopping contributions, tag-contact energy and stationary records. Their ensemble totals equal two at every checked snapshot. A sharp conserved value of every interaction energy on an individual quantum jump has not been established. Microscopics of the monitoring bath, analyzer and memory reset are outside this experiment. The lag in site-9 response derives from its physical occupancy in ordinary continuous quantum evolution; it is not an independent emergent-time derivation. [Resolved energy ledger](energy_budget.csv)

![Local energy changes and Ramsey spin responses](figure.svg)

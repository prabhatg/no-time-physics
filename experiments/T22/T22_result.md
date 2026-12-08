# T22 · Isolated complex scattering calibrations predict two probe phases around a loop

On a two-arm scattering graph with upper word AB and lower word .BA, **66.8311%** of incident flux reached the right lead at k=π/3. The transmitted signed readings were **Q_A=+0.430198** and **Q_B=+0.505231**. A prediction composed from isolated material contacts, blank sites and junctions reproduced all three numbers. Summing only the two direct forward paths gave 37.3415% transmission and Q_B=+0.780919.

Four chains and three loops were held out at each of two independently calibrated energies. Across those 14 cases the maximum absolute errors were 3.25×10⁻¹⁵ for either phase and 5.89×10⁻¹⁵ for transmission. The smallest transmitted fraction was 0.547867. The strongest forward-only phase error was 0.503283 for Q_A on B.A / AAB. at k=atan2(4,3). The largest transmission error was 0.492391 on .AB / BA at that same energy. All 288 frozen numerical and instrument checks passed. [Predictions](predictions.csv) · [Held-out scores](scored.csv) · [Checks](checks.csv)

| Graph and incident mode | Transmitted fraction | Signed A phase | Signed B phase |
|---|---:|---:|---:|
| Chain AB, k=π/3 | 0.693353 | +0.687726 | +0.687726 |
| Chain BA, k=π/3 | 0.682024 | +0.466100 | +0.854517 |
| Loop AB / .BA, k=π/3 | 0.668311 | +0.430198 | +0.505231 |
| Same loop, both forward paths only | 0.373415 | +0.565493 | +0.780919 |
| Loop AB / .BA, k=atan2(4,3) | 0.765578 | +0.361842 | +0.509316 |
| Same loop and energy, both forward paths only | 0.359848 | +0.581889 | +0.793600 |

## What transfers between specimens

Use three degenerate material channels (S,A,B). Each material site couples its own excitation to S with a real exchange potential. Inject one coherent basis state at a time into each possible port of an isolated A site, B site, blank site and blank three-port junction. At a fixed energy each lead supports one incoming and one outgoing wave per material. Two complex wave samples on each leg identify both amplitudes relative to the vertex. Calibration therefore supplies reflection, transmission and phase in both directions. At k=π/3 the isolated A control reflected 0.129032 of source flux and produced Q_A=+0.670471 in transmission. [Two-site samples](calibration_samples.csv) · [Calibrated matrices](calibration.csv) · [Calibration errors](calibration_checks.csv)

Let z=exp(ik), E=−2cos k, and V be the onsite internal potential. With the common phase plane at the vertex, the lead samples on an outward coordinate n are a z⁻ⁿ+b zⁿ. The central equation and continuity give an independent derivation of the ideal d-port block:

    M = (z − z⁻¹) [(E + d z) I − V]⁻¹
    S(outgoing leg e, incoming leg f) = M − δ(e,f) I.

For a two-port contact this gives transmission M and reflection M−I. The reverse incidence is calibrated on the same static contact. A reflected carrier reaching that site again interacts with the medium once more. For neighboring reference planes every directed bond contributes z for that passage. If S collects the observed local matrices, P propagates internal outgoing amplitudes to incoming planes, and a_ext represents external injection, the returning waves satisfy b=S(a_ext+P b). Solving this system includes backtracking and repeated circulation. The model can lose predictive accuracy if port phase references, contact matrices or link phases change. The simple-path rival uses all the same calibrated coefficients but retains just one forward passage along each arm.

## Independent scattering and exact feedback checks

The direct reference builds the full position/material Hamiltonian from the primitive hoppings and local exchange sites. It adds the retarded lead self-energy −z at each external port and solves for all six incident basis states. This calculation takes no isolated matrices as inputs. Across all cases and four controls, the largest difference in any full complex scattering entry was 6.70×10⁻¹⁵. Each incident state's reflected and transmitted flux fractions summed to one within the specified tolerance. The maximum feedback-solve condition number was below 79 and the maximum Hamiltonian-system condition number below 95. The blank-chain control transmitted all flux with zero probe readings. [Independent reference](reference.py) · [Full scattering matrices](reference_scattering.csv) · [Flux partitions](flux.csv) · [Raw density matrices](raw_density.csv)

For the first listed loop at z=(3+4i)/5 an additional rational calculation evaluates the full returned and direct-only results exactly. Both a backward B-to-A revisit and a complete circuit have strictly nonzero outgoing amplitude. These individual amplitudes interfere with other walks, so their squared magnitudes are not additive probabilities. The rational loop gives Q_B=+0.509315775 compared with +0.793600368 from the direct-only paths. It verifies exactly that the transmitted and reflected fluxes sum to one for the source launch. [Exact fractions](exact_loop.csv) · [Individual walk amplitudes](walk_examples.csv) · [Exact calculation](exact_loop.py)

The right-lead detector here measures monochromatic transmitted flux. T21 used a permanent first-click detector after evolving a local launch. The channel probabilities and quadratures are meaningful for their respective preparations. T22 requires a known incident k and dispersion relation, spatial adjacency and link phases, common material reference phases, exchange energies and coherent interference. Its result shows which measured local quantities suffice on these stationary networks. It does not derive elapsed time or a universal clock interval, and it introduces no observed departure from conventional quantum scattering.

![Transmission and the two material quadratures with and without internal returns](T22.svg)

# T155 · A coherent clock reunion powered by a finite bank

The high-flux calibrated law predicted every registered reading in its own fixture. Labelling the two mechanisms as material clocks does not force their port-selected readouts into a single classical mixture. For the locked case, 15 of 16 port/fixture/plate combinations passed the registered necessary common-phase tests. The exception was the home output of the biased double in the smooth fixture, with |C−A|=0.020396 and disk excess −0.02665. Its exact simulator discrepancy exceeds the registered allowance by only 0.000396. The short calibration uncertainty and finite experimental clock tomography would matter for a laboratory inference this close to the boundary. The susceptible case excluded a locked mixture in all 16, reaching |C−A|=0.55202.

On the biased smooth trident, the ordinary pair gave home yield 0.12512, doublet −0.65037 + 0.63693i and dimer 0.01726 − 0.68209i. Increasing susceptibility at the first arm changed the home yield to 0.11892 and the dimer to 0.22298 − 0.34153i. Changing a clock’s material response also changes which coherent launch histories reach reunion.

## Two signed phase measurements across five instruments

The inherited junction fit gave θ=1.381875 ± 0.002888 rad. The original low sine marked 216,316 plus, 83,063 minus and 300,621 other launches. The additional low cosine gave 426,811, 23,141 and 450,048. On the prepared |E|=2 loop, counts in the same outcome order were 202,515 / 247,387 / 450,098 for cosine and 448,611 / 1,125 / 450,264 for sine. The sign of the measured high cosine selects the side of the turning point which its sine alone cannot resolve. The fitted local phase parameters are **κ=0.460547 ± 0.001493 rad and χ=0.519335 ± 0.004013 rad**, with covariance −5.5712×10⁻⁶ rad². Uncertainties are first-order standard errors from the simulated finite populations. The principal ranges and external phase references are inputs.

All five instruments reuse these counts. Forecast commit `b280c63` includes both serial networks, the unused downstream π/3 plate, and the smooth and cyclic-transition alternatives. Cyclic charge reversals between −2 and +2 occur in the held flux packets. Neither selected short interferometer visits that specific transition. The aggregated unselected count also remains invariant.

| Held fixture | Frozen model | Within 0.01 | Maximum error |
|---|---|---:|---:|
| smooth | low_only | 18/88 | 0.098012 |
| smooth | smooth | 88/88 | 0.004729 |
| smooth | wrap | 19/88 | 0.177206 |
| smooth | sine_alias | 14/88 | 0.352064 |
| wrap | low_only | 24/88 | 0.229902 |
| wrap | smooth | 18/88 | 0.167874 |
| wrap | wrap | 88/88 | 0.005250 |
| wrap | sine_alias | 18/88 | 0.270751 |

The largest remaining worst-world bound is **0.086114** for `home_B` on the plain double network under locked. Half the separation bounds the absolute error any single forecast using all short records must incur in at least one fixture. The largest one-sigma reading sensitivity in the preregistered reference configuration was 0.006825. This measures the propagated short-count uncertainty under each specified law; ambiguity between laws is a separate contribution.

## Independent evidence

Full-Hamiltonian stage propagation and local-work path enumeration differed by at most 4.58e-16 across 16 configurations at the generating parameters. The two implementations share local instrument operators. All raw terminal masses include capture, bank refusal and any flavour loss, verifying original-launch probability closure to 3×10⁻¹². The fixed graph, synchronized stages, local control phases and microscopic interactions are assumed. Sending one accepted charge around a three-link circuit establishes a contact count within that setup. It supplies neither an absolute length calibration nor a measured elapsed time.

[Raw short loop](quadratures.csv) · [Every score](scores.csv) · [Terminal ledger](fine.csv.gz) · [Calibration covariance](fit.csv) · [Propagated sensitivities](sensitivity.csv) · [Protocol and assumed laws](protocol.md) · [Figure](figure.svg)

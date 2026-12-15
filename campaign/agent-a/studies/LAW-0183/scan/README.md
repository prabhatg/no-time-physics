# Can one renormalization factor predict both force and curvature?

**It fails across masses.** At .0668, Agent B's proposed fit to 137.036, the short-distance inverse coupling comes within 1.1 nominal errors. The twist stays higher. Their common interpretation as the physical fine structure constant remains unsupported. Near .215 a constant force correction fails by roughly a factor of two, although the predicted location is close to the pure small-box crossover. The square mass is still an independent fit.

## Same configurations

Use LAW-0182's periodic 4⁴ sampler with one antiperiodic-in-time Wilson determinant, m=.1. A positive mass puts the Wilson spectrum in the open right half-plane and γ₅ hermiticity pairs complex eigenvalues. Keep the whole determinant. For every plaquette use S=log[2(b−cos φ)], b=cosh[8 asinh(x/2)], x the square mass. After 4,800 pure steps, each proposal composes six draws from a reversible mixture of forward/reverse link sweeps, holonomy shifts and quantized flux shifts. Accept with the determinant ratio computed by a checkerboard Schur complement and LU. Cross-check an initial dense determinant. Discard 256 and keep 512 proposals including repeats per start. The .10652 and .20 streams reuse the parent seeds. Their agreement is replication of the evaluator.

For C(r) the real Polyakov pair use ΔV=log[C(1)/C(r)]/4 and inverse strength 4πΔG/ΔV with the periodic inverse Laplacian. At r=2, ΔG=.0296875. The other two columns in [the output](scan.log) use (1,1,0) and (1,1,1). The twist inserted in the face action gives h=⟨Σ S″−(Σ S′)²⟩/256 averaged over six orientations at zero mean current by charge conjugation. Multiply by 4π. The reference Q=4π[1/(b−1)+.04229090343] includes the earlier weak-field Wilson Hessian. Define Z by Q divided by the relevant inverse strength. A Wilson-action critical coupling is not an identity for this logarithmic action.

| x | Q/2.559 | Force | 4πh | Z force | ⟨D⟩ | Z curvature |
|---|---:|---:|---:|---:|---:|---:|
|.0668|137.00|143.03 ± 5.58|145.83 ± .80|2.45|168.591|1.337|
|.08|95.36|105.13 ± 4.07|101.09 ± .32|2.32|117.827|1.337|
|.10652|53.55|53.55 ± 2.13|54.93 ± .28|2.56|66.611|1.342|
|.14|30.77|30.00 ± 1.17|29.71 ± .19|2.62|38.684|1.351|
|.17|20.70|18.65 ± .80|18.63 ± .13|2.84|26.340|1.361|
|.20|14.81|11.01 ± .46|11.06 ± .11|3.44|18.895|1.388|
|.215|12.75|6.13 ± .36|6.55 ± .30|5.32|15.852|1.442|
|.23|see log|unresolved|.12 ± .12|unstable|12.436|1.618|

Use the larger delete-block error at lengths 32 and 64. These omit systematic errors. At .0668 the two force estimates are 148.90 and 137.59. Log determinant lag-one correlation exceeds .90. At .23 some start-level ratios change sign, making the logarithm undefined. Formal ratios there cannot be used as calibrations. A negative or unresolved twist is not evidence of a negative coupling.

Under x² → x²+ηR the response per face and per η is D=2r(r²−2)/(b−cos φ), r=x²+2. Z curvature is D(0)/⟨D⟩. This local insertion differs from the flux fluctuation and the pair force. In the convention −M²R/2, six orientations give δM²=−12η⟨D⟩. At .0668 this is −2023.09η. Choosing η or adding a pure R counterterm leaves flat records fixed. Thus **no determination of G**, even with α fitted. See the [vacuum bounds and lapse response](../gravity/README.md). The column after Z curvature is the derivative of minus log Z for changing squared mass on half the box, followed by mean face action and defect fraction. The mean action is not the free energy.

## Winding challenge

In the independent pure-face test, compare ten unswapped masses with a 63-replica ladder from .0668 to .23. Fixed-step local proposals and a signed unit flux shift every eighth sweep preserve each density. Exchange neighbors in alternating parities with probability min(1, product of old face denominators divided by exchanged ones). There are 2,400 warmup and 4,800 scored sweeps, recording every sixth. [Swap diagnostics](temper.log) include warmup. Neighbor acceptance exceeds .37. Low-to-high passages number 3 and 8 with **0 and 2** returns. Trips of a replica label need not transport net flux.

Per orientation sum principal curls in units of 2π over each parallel plane, check integer quantization, then take the mean of those 16 integers. A coherent record requires nonzero squared mean summed over orientations and zero spread in all six. Neither run sees a coherent record at either calibration mass. One nonuniform event reaches .10652. In the determinant runs neither mass has an accepted global shift after warmup.

| x | h cold/hot unswapped | h cold/hot tempered |
|---|---|---|
|.0668|11.707 / 11.592|11.581 / 11.602|
|.10652|4.388 / 4.344|4.369 / 4.343|
|.20|.860 / .849|.859 / .855|
|.215|.117 / .030|.212 / .218|
|.22|.004 / −.011|.028 / .002|

At .215 the change is larger than the nominal errors in some comparisons. Mixing remains open. Neither equilibrium across topological sectors nor a thermodynamic phase transition has been established. The replica ladder does not contain the Wilson sea.

Records e{start}{mass} include step, acceptance, accepted global moves, log determinant, mean cosine, defects, h, squared flux, nine field entries, four Polyakov pairs, 27 harmonic entries and the last three insertions defined in exact.py. The t{swap}{start} files give step, mass, label, cumulative shifts, h, squared flux and summed spread. Run bash replay.sh to regenerate both scans.

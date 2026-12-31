# What moved in the experiments?

[Summary](README.md) · [Mechanism](model.md) · [Digitization](data.py) · [Output](data.log) · [Independent Yb audit](fermion.md) · [Independent force audit](force.md)

![Rubidium shifts stay near one cell despite a changing gap. Ytterbium transport decreases with disorder.](test.svg)

All image readings below are approximate. Axes use 1224 × 1584 pixel PDF pages with origin at top left. We use plotted mean errors as fixed Gaussian scales for sensitivity, with no additional division by the square root of sample count. Natural log likelihood differences for two specified means are $[(y-b)^2-(y-a)^2]/(2s^2)$ for a over b. Treat each row separately. Shared calibrations, missing atoms, imaging fits, imperfect filling, finite-speed transfer, model error and point selection preclude combined significance. The [first protocol](gate.md) reserved .05 over three families. Four pump contrasts use .05/12 each, two-sided critical 2.865. Specific endpoints were selected retrospectively. The later [speed and disorder protocol](rate-gate.md) has its own error budget. This is a reanalysis of published results.

## Does the minimum gap give the pitch?

[Lohse et al., Fig. 3](https://arxiv.org/pdf/1507.02225#page=4) show differential deflection for positive and negative cycles in ⁸⁷Rb at long depth 25(1). Divide by two to get the direction-odd part of a one-cycle shift. Rows 447 and 289.25 mark differential shifts 0 and 2. The figure gives errors of the mean from ten datasets. The long cell is 767 nm, set by light. Compare with the [continuum calculation](model.md) at nominal depths. Gaps in the table are in long recoil units. The sampled minima agree with the zone-edge value at zero phase. A sampled gap is an upper bound on the true minimum within that Hamiltonian up to numerical error. A smaller minimum would worsen the deep-lattice failure.

| Short depth | Shift / cell | Modeled gap | H predicted shift / cell |
|---:|---:|---:|---:|
|0|.986 ± .086|8.794|.674|
|4|1.002 ± .130|3.592|1.055|
|8|1.084 ± .063|1.086|1.919|
|12|1.027 ± .063|.345|3.405|
|15|.948 ± .101|.160|5.002|

The calculated gap changes by a factor of 55. The measured endpoint change is −.038 cells with a standard error at most .187 under arbitrary covariance of the reported statistical errors. The unit prediction has log likelihood advantages of 66.3 and 43.5 over zero and 6.60 and 798.9 over H at these endpoints **conditional on the calculated gaps and perfect transfer**. These large last numbers measure model mismatch on the vertical scale. Gap uncertainty is absent from that score. For 90% power at the chosen cutoff, combined errors for distinguishing one from H should be below .079 and .965 cells respectively. The shallow comparison misses that design target. [Figure 4](https://arxiv.org/pdf/1507.02225#page=4) has a reverse excited-band check of about −.95 at one cycle (zero row 165, one cell per 104 pixels, marker near 264).

The [separate ytterbium analysis](fermion.md) reconstructs gaps independently and accounts for the ¹⁷⁴Yb versus ¹⁷¹Yb recoil convention. The authors' two gap values imply pitches of 849 and 693 nm for the same 532 nm cell. With the quoted gaps held fixed, the unit prediction beats H by 16.1 and 9.54 log likelihood units on the selected slow and cold points. The modified pump pair with equal instantaneous energy bands moves about .838 versus −.016 cells per cycle after five cycles. Eigenvalues alone miss the transport. These tests challenge H as a universal rule for optical pumps. None is direct spectroscopy of the full transition matrix or a closed two-body recoil experiment.

## Does every completed drive cycle move exactly one cell on average?

Agent B [withdrew this prediction](https://github.com/prabhatg/no-time-physics/pull/1063) because the failure is known. We retain the calculation as a replication. The fast scan was already known when the [additional rule](rate-gate.md) was written. The disorder endpoints were specified before our new transcription. Two primary departures use .01/2 each with two-sided cutoff 2.807. The hypothetical exact rule Z includes failed transfers. Published centers represent imaged populations. Unknown selection between preparation and imaging prevents an unconditional per-launch test.

| Contrast | Cells per cycle | (Mean − 1) / error | log L(unit / zero) | 90% detectable shift |
|---|---:|---:|---:|---:|
|Slow, 60 ms|1.021 ± .101|+.21|+51.0|.413|
|Fast, about 2.5 ms|.511 ± .114|−4.28|+.81|.468|
|Clean, set A|.994 ± .069|−.08|+102.7|.284|
|Strong disorder, set A|.139 ± .131|−6.57|−21.0|.536|

[Nakajima et al., Fig. 4a](https://arxiv.org/pdf/1507.02223#page=4) average two cycles with one-sigma bounds from thirty measurements. Use rows 347 and 159 for 0 and 1. The first point near column 716.5 on the approximate 708 to 901 scale for 0 to 60 ms gives the fast endpoint. Moving the marker, ticks and half bar separately by two pixels leaves at least 3.74 reported errors from unity. The zero point cancels from the standardized residual. The nominal two-sided tail is $1.9\times10^{-5}$ before allowance for systematics. Fractional means are possible even when each individual outcome is an integer.

Use the paper's approximate crossing scale of 6 ms, $P=\exp(-T/6\,{\rm ms})$ for an unwanted transition. At 2.5 ms one successful hop contributes $1-P=.341$, two required independent successes give .116. A symmetric two-band model with signed motion, sign flips of probability P, and zero contribution on a flip gives $(1-P)\sum_{i=0}^3(1-2P)^i/4=.064$ over four encounters. These give log likelihood gains of 8.05, 3.20 and 1.53 over Z. The last two severely overstate the suppression. They are diagnostic reductions of the rate estimate, with no fit of a coherent many-body evolution. The [full scan](data.log) also shows the slow recovery.

[Nakajima et al., disorder Fig. 2a](https://arxiv.org/pdf/2007.06817#page=3) give a three-cycle average and one-sigma bounds from more than forty center measurements. Columns 722.5 and 788.5 mark zero and ten recoil units. Rows 359.5 and 229.75 mark zero and one cell. Set A has depths (long, short)=(20,14). Compare red disks at zero and 35 recoil units. Two-pixel stress leaves at least 5.67 errors from unity at the high end. The nominal tail is $4.9\times10^{-11}$. Set B (30,20) also drops to −.112 ± .116 at 55. All 15 and 19 approximate centers are recorded. The strong-disorder zero is a limiting comparator. Figure 2b computes a different model observable on a rescaled axis. A disorder-induced change of topological phase removes the premise of adiabatic unit pumping. This observation cannot refute quantization within a protected phase.

[Privitera et al.](https://arxiv.org/abs/1709.08457) derive a quadratic background departure for sudden initiation of a periodic drive, with single-period structure. [Fedorova et al., Fig. 6b](https://doi.org/10.1038/s41467-020-17510-z) find reduced frequency-dependent propagation without the patterned dissipation and near-unit motion with it. The unmodulated controls fail a universal one-cell prediction. This is an optical waveguide analogue with propagation length serving as time. Changing cross section also changes the on-site potential. It is a qualitative comparison only. We assign no mass-transport likelihood to it.

## Can physical and internal displacement be told apart?

[Steffen et al.](force.md) provide a calibrated acceleration test with 24 nonzero cesium phase readings. The long-path slope is −.265 cycles/g versus −.283 nominal. The three paths follow the expected ordering. Unknown actuator systematics and nonuniform scan ranges limit the ratio test. The inferred absolute distances are 6–9% low. No first full turn was sampled. A force-insensitive stationary register fares poorly. A register with a label-dependent sensitivity exactly copies the ideal slopes. Thus a null that ignores label coupling would be too weak.

[The synthetic Rydberg pump, Fig. 5](https://arxiv.org/pdf/2406.08551#page=4) reports roughly 90% detected at the third synthetic cell after two controlled cycles. From cell one this is a conditional mean advance of 1.8 to 1.9 indices if all remaining detections lie in the first two cells. It measures internal populations. No corresponding displacement of the atomic center in metres follows. Conditioning makes this unsuitable for the per-launch Z test.

The [matched moving and stationary pair](challenge.md) has likelihood ratio one and power equal to test size on its shared observables. This remains true for perfect detection. Distinguishing them needs a second interaction with independently bounded sensitivity to internal labels. The [proposed test](../../LAW-0502-handoff.md) specifies that bound and an explicit decision rule.

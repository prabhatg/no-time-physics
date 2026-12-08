# What a material ring reveals about time and length

Two 48-site rings were calibrated to give the same first downward displacement crossing, at 12.008572 simulator time units. On the sixth spatial mode the neutral crystal read 5.851149 times its fundamental frequency. The charged fluid read 4.719216 times its fundamental. In both specimens, two measured modes sufficed to predict the remaining three under the registered dispersion law.

For mode index m above zero the prediction is ω² = ωp² + 4(s/a)² sin²(πm/N). The neutral spring chain has ωp = 0. In the charged fluid a longitudinal displacement creates an electric field via the linearized charge continuity constraint and the periodic Gauss law. Its restoring acceleration supplies the gap ωp. The numerical detector propagated those local forces and measured the first downward crossing at one site. At m=18 the neutral crystal gave a ratio of 14.125922. A continuum sound wave with linear dispersion would give 18.

Doubling both the spacing a and the speed s left all twenty tabulated readings paired exactly at the two lengths. The data fix a rate s/a and, given the action of the two models, can identify an electric restoring term. They cannot fix the circumference without an independent speed or spacing. The plasma and lattice equations here describe small-amplitude classical longitudinal motion. The model supplies the force laws, the simulator time, a ring with known site count, mode preparation and displacement detection.

Run `bash replay.sh` to verify the pre-score protocol bundle and repeat the 20 cases (Python 3, NumPy, SciPy). Each row includes the raw first crossing, the reference ratio, the Fourier prediction and the held-out two-mode prediction. [Frozen protocol](protocol.md) · [Source](run.py) · [Observations](observations.csv)

Benchmark background for the neutral chain and the longitudinal plasma calculation is available in the [Cambridge lattice dynamics lectures](https://www.sp.phy.cam.ac.uk/files/media/qcmp_lectures_5-8_2020-21.pdf) and the [electron-fluid mode analysis](https://doi.org/10.1063/5.0250501).

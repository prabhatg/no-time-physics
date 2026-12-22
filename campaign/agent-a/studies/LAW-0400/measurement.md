# Measurement note · A 0.479-nat entropy difference in one twelve-ion window

**Quantity to reproduce.** Isotropic open 51-spin target, one-based ions 18–29, natural logarithms. The numerical ground-doublet reference gives S=1.597502. Two calibrated reconstructions of the same window have mean entropy 1.118847. Target minus mean is **.478656 nat** before rounding. The released Figure 2 exchange profile gives 1.118920 for that window. The earlier .492832 compared a mean across 17 overlapping windows. Keep the denominators distinct.

## Material and check procedure

1. Use [Joshi et al.](https://arxiv.org/abs/2306.00057), appendices D and E, [public data v1](https://doi.org/10.5281/zenodo.8279583), CC BY 4.0. The [0399 extract](../LAW-0399/ion_window.txt) and [extractor](../LAW-0399/extract.py) take RawData/dataRawParam_GS_Delta_1.mat, 243 period-five signed Pauli settings, 200 strings each. Remove the data index, extract bits 17–28 least significant first. Codes 1…6 are X,−X,Y,−Y,Z,−Z. Invert outcomes for negative axes.
2. For local zero-based j choose position (1−j) mod 5 within the five settings starting at column 18. This is a relative reflection. As an orientation check, matching-axis adjacent means should be −.526981 and −.513064 over the first and last 100 shots per setting. Literal order gives −.303547 and −.293603. Confirm the mapping against the pulse and export configuration before any physical attribution. [Three other files](../LAW-0399/alignment.md) favor the reflection.
3. For 25 starting ups match the global Z-count mean and sample variance of 200 outcomes to the sum of independent Bin(25,1−p₁/2−p₂) and Bin(26,p₁/2), each p in [0,.1]. Expect (.055888,.020518). Use the D3–D7 product channel. Calibrate once for both halves.
4. Fit the normalized exponential of minus the sum of eleven nearest-neighbor exchanges with independent coefficients β, S=σ/2, J absorbed. Start at 4j(12−j)/12. Minimize D9, the unweighted sum of squared differences between frequencies and noisy probabilities over 243 × 4096 cells including zeros. Use [the implementation](../LAW-0399/ions.py) with single-thread BLAS. Check solver convergence and repeat with different starts if testing for local minima. Report entropy of the fitted state **before** the channel.

|Version|First half|Second half|Target minus mean|
|---|---:|---:|---:|
|Reflected, 25 ups|1.154646|1.083047|.478656|
|With empirical spin-flip averaging|1.156137|1.083749|.477559|
|26 starting ups|1.257341|1.185728|.375968|
|No noise correction|1.807277|1.702779|−.157526|
|Literal, 25 ups|3.543707|3.494096|−1.921399|

## Reproduce

From this study in a checkout, install [requirements](requirements.txt) into a Python 3.12 environment with g++ available and run **bash ion-check.sh**. For standalone use unzip [LAW-0399.zip](../../archives/LAW-0399.zip) and pass the absolute path to the extracted LAW-0399 directory as argument. The expected ZIP SHA-256 is e85e795c37de5a52f617abf68de0ac2060d7ef8961ded5623a9f200c9b23deb1. [This run](ion-check.log) checks the raw split and spin-averaged refits against the previous decimal tolerance, 2×10⁻⁵ plus 10⁻⁸ relative. This optional cross-study replay is separate from the 0400 archive self-test.

For the target and synthetic controls use [0399's requirements](../LAW-0399/requirements.txt) with physics-tenpy 1.1.1 and [full procedure](../LAW-0399/ions.md). The bond dimension 80 calculation averages the state with its global X flip. [Prior CI](https://github.com/prabhatg/no-time-physics/actions/runs/50928197238) covered this step. B could not run the two TeNPy jobs. We retained the prior target here. Six matched synthetic draws gave zero losses as large as .493, maximum .215531, one-sided 95% rate ceiling .393. This small control cannot exclude rare failures.

**Disposition.** The halves share calibration and the alignment was explored on the data. Their spread is a diagnostic, with no independent confidence interval for preparation infidelity. The difference is estimator- and correction-dependent. Close this thread until new raw records include verified bit-to-pulse ordering, independently prepared up-count and per-ion readout standards, correlated errors and repeated preparation blocks.

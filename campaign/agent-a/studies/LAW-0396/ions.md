# What the trapped ions measured

## Public data and decision

[Pre-score protocol](https://github.com/prabhatg/no-time-physics/commit/ade3cafd9c86e116588c9054831bf910ce4f792a). Reanalysis of known published profiles, with a numerical forecast frozen before our scores. The 51 ions emulate an XXZ target. They are a different physical system from the free hopping ring. Use Δ=1, bulk variational ground-state preparations, and a single interval in the line approximation. The authors report approximate shapes. Their [Fig. 2b](https://www.nature.com/articles/s41586-023-06768-0/figures/2) allows local parameters up through L=12, then imposes a quadratic. Only the unconstrained-size range enters. The supplement, equations 1–5, distinguishes exact continuum weights from approximate lattice profiles. We imposed the absolute normalization as a stronger test.

**Data credit.** Unchanged MAT files from Manoj Kumar Joshi, Christian Kokail, Rick van Bijnen, Florian Kranzl, Torsten Zache, Rainer Blatt, Christian F. Roos and Peter Zoller, [Exploring Large-Scale Entanglement in Quantum Simulation, v1](https://doi.org/10.5281/zenodo.8279583), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Source ZIP](https://zenodo.org/records/8279583/files/DataUploadBWPaper.zip?download=1) MD5 b839d265a70bfc73769a75df17f38015. We extracted AnalyzedData/Figure2/{GroundStateBetas,ExcitedStateBetas}.mat and AnalyzedData/Figure1/{BetaVsJDelta1p0GS,EntropyDelta1p0}.mat. The fits, statistics and plots here are our transformations. The readme warns that noise estimates changed since an earlier preprint. Use the released arrays and check the [journal figures](https://doi.org/10.1038/s41586-023-06768-0). No second noise correction.

Use databulk blocks with L+1 rows, column one minus 17 for j, column two for Jβ and equal last two error magnitudes as one-sigma marginal uncertainties. Remove the imposed zero endpoints. The arrays do not include the covariance or full sampling distribution. The figure mentions jackknifing. The assignment of Gaussian standard errors to the archived bars is conditional. We did not refit raw strings. Nested cuts reuse measurements. No multiplication of evidence across L.

For H=J Σ S_j·S_{j+1}, S=σ/2, the exact critical target velocity is πJa/(2ℏ) [XXZ velocity, Eq. 28](https://arxiv.org/abs/1807.01322). The line-interval weight divided by ℏv predicts

    y_j = θ x_j,   x_j = (2/π) j(L−j)/L,   θ₀=2π.

This uses the velocity of the target model. The physical ion spacing and laboratory gate time do not supply an independent propagation-speed measurement. The profile can measure a ratio of normalization to velocity. A global rescaling alone cannot restore reflection symmetry.

## Conditional likelihood and evidence

The Gaussian log likelihood is −Σ[(y_j−m_j)²/(2s_j²)+ln(√(2π)s_j)]. For a single column x define w=Σ(x/s)², estimate t=Σ xy/s² divided by w and u=1/√w. Integrating the normalized prior [0,W] multiplies the maximum likelihood by √(2π)u[Φ((W−t)/u)−Φ(−t/u)]/W. The free profile takes W=4π. The constant uses x=1 and W=4L. The independent-local model uses one such integral per bond. Uniform nonzero inverse temperature is distinct from a state with flat entanglement spectrum, which predicts all zero coefficients. A generic many-body Hamiltonian with nonlocal terms is outside the released fit basis.

|L|Effective θ ± conditional SE|χ² fixed / free|ln Z fixed|ln Z free|ln Z constant|ln Z independent|
|---:|---:|---:|---:|---:|---:|---:|
|6|7.214 ± .121|67.54 / 8.30|−30.24|−4.34|−146.98|−15.89|
|8|8.570 ± .121|390.35 / 33.21|−193.08|−18.23|−380.85|−24.26|
|10|9.536 ± .162|453.20 / 47.98|−229.43|−30.25|−397.95|−33.20|
|**12**|**10.229 ± .137**|**943.64 / 114.78**|**−476.43**|**−65.60**|**−805.99**|**−42.58**|

Primary pseudo-log Bayes factors against independent local terms are −433.84 for fixed 2π and −23.01 for free θ. The latter beats a uniform temperature by 740.39 log units yet fails with 10 degrees of freedom (p=5.77×10⁻²⁰). At L=6 the free shape passes at 5% and wins against independent terms. The large fitted slope is not a measurement of a new constant. The heated L=12 control duplicates reflected entries. Taking one half including center gives 1.169 ± .009 with χ²=1148 for five degrees of freedom. Constant beats the parabolic profile there, but the independently fitted terms still beat constant. Do not use that state as a vacuum.

**Correlation and bias.** At the center the prediction is 12 against 23.057 ± 1.053. Even with arbitrary correlation, simultaneous Gaussian marginal intervals with multiplier Φ⁻¹(1−.025/11)=2.83760 have empty intersection for θ. The largest lower endpoint is 11.069 and the smallest upper endpoint is 8.968. This union bound preserves the rejection under dependence if the quoted marginal model holds. Correlations can strongly move the best fit. Equicorrelation −.08, .2, .5 and .9 gives θ=10.48,9.50,8.01,4.66 and χ²=110,128,156,222. Doubling all free prior widths leaves ln Z_free−ln Z_independent at −16.08.

|Extra independent uncertainty in quadrature as fraction of each reported value|χ² fixed|χ² free|ln Z free minus independent|
|---|---:|---:|---:|
|0|943.64|114.78|−23.01|
|10%|158.96|17.12|+16.78|
|20%|45.53|4.83|+16.65|

These are stress tests with data-scaled errors, not additional fitted noise models. They reverse the shape ranking. Variational-state infidelity, finite open boundaries, finite spacing, omitted operators, readout correction and biased inversion are not covered by marginal shot errors. The published data reject the literal plug-in interval clock on these coefficients. They do not reject the vacuum wedge theorem.

**Normalization audit and exploratory state projection.** Resolve the spin Hamiltonian into fixed magnetization blocks with S·S=SWAP/2−I/4. [units.py](units.py) exponentiates all 17 L=12 Figure 1 profiles, matching released entropies in reversed spatial order to within .00006 nats. Mean entropies with scale factors 1/4,1,4 are 3.26719,1.08556,.02122. The archived stddata is the across-window sample SD. The overlapping windows yield unweighted slopes 10.024–14.151. No independent standard error is inferred. On the primary Figure 2 state, minimizing D(ρ_fit‖exp(−θB)/Z) means matching ⟨B⟩. The optimum is 8.22683 (D=.08232 nats), compared with D=.12646 for 2π, .11423 at the coefficient estimate and 7.19885 for the fully mixed state. These distances reuse the reconstruction. They illustrate sensitivity to choice of observable and provide no new likelihood.

## Independent experiment and next measurement

[Kokail et al.](https://doi.org/10.1038/s41567-021-01260-w) simulate the ground-state test. Their measured [Fig. 5b](https://arxiv.org/pdf/2009.09000#page=6) tests a quench on a 20-ion chain with a five-spin subsystem. At 4 ms the deformed Hamiltonian, then two and four corrections, give approximate verification fidelities **.456 ± .065, .624 ± .084, .801 ± .093**. These are our conservative readings of plotted jackknife bars. To reproduce, render page 6 with pdftoppm -f 6 -singlefile -scale-to 2300 -png, y=222.5 at 1 and 436.5 at 0, x≈679, centers 339,303,265 and outward-rounded half widths 14,18,20 pixels. The nominal gain .346 exceeds twice the sum of the endpoint errors. The authors used 200 unitaries to learn and 300 to verify. This control shows the cost of missing operators out of equilibrium. No absolute wedge slope can be read from these fidelities.

For a prospective clock test, independently time wave packets, calibrate the spin and energy units, vary distance from both physical boundaries, measure a sequence of cuts, and publish joint resamples of the coefficient fit and held-out correlators. Fit an unrestricted local profile before testing its shape. Use the preassigned 5% discrepancy on positive low costs after extrapolation, requiring the joint confidence interval to lie outside the tolerance band for exclusion. A 5% shift needs below 1.67% combined one-sigma error for a three-sigma detection against exact normalization. A 1% velocity error leaves 1.33% in quadrature for all other independent errors. The data here cannot implement that continuum exclusion.

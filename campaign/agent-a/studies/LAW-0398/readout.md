# Ion audit · Detection fails a direct, clock-independent test

**Verdict.** The fluorescence errors calibrated by Joshi et al. cannot reconcile the ideal state with the raw global measurements. Even allowing their spatially homogeneous decoherence model leaves a shape discrepancy. The 600 strings cannot identify how much of the released entropy difference is due to imperfect preparation versus biased inversion. A conclusion of preparation alone would require additional measurements or a stronger assumption about the channel.

## Inputs and calibration

[Joshi et al., Appendices C–E](https://arxiv.org/pdf/2306.00057#page=8) distinguish three quantities. Direct fluorescence detection error was independently estimated below 0.001 per ion. Global-basis single-qubit fidelity on the Néel input was .994(3), including state preparation. Two-qubit tomography with local rotations gave .980(5), also including preparation. The last two are not detector flip probabilities. Appendix D uses a different model for state preparation and measurement, including depolarization and spontaneous decay. The paper removes modeled noise from the reported Gibbs reconstruction. Its entropy is not the Shannon entropy of noisy detector strings.

We reuse [LAW-0397](../LAW-0397/ions.md)'s extraction of 200 shots in each of the three global −X, Y, Z settings and its [51-site DMRG target](../LAW-0397/target.md). Files [global.txt](global.txt) and [target.json](target.json) are unchanged. Measurement credit to M. K. Joshi, C. Kokail, R. van Bijnen, F. Kranzl, T. Zache, R. Blatt, C. F. Roos and P. Zoller, [Zenodo v1](https://doi.org/10.5281/zenodo.8279583), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The extracted integers come from rows 0, 121, 242 of combdatasorted in RawData/dataRawParam_GS_Delta_1.mat. Bit 0 is ion 1. The sign of the global X axis cancels from products. A positive Z spin is bit value zero. Each axis contributes alternating zero-based even-index shots for training and odd-index shots for testing. All 600 previously informed LAW-0397, so this is a split-sample reanalysis of known outcomes.

For bond i and each axis form X_i = s_i s_{i+1}/4 with each s=±1. Sum the three axis means for a scalar bond estimate. Use b_i for the target scalar bonds and w_i=b_i−(Σ b²)/(Σ b), so Σ w_i b_i=0. This shape statistic cancels a multiplicative gain. Reflection symmetrize b, a change below 10⁻⁷. Compute variances of the weighted totals over **whole strings** per axis to retain inter-bond covariance. Combine independent axis means in quadrature. Confidence intervals below use a Gaussian approximation and a Bonferroni multiplier 2.2414 for two primary contrasts. Drift or shot dependence can invalidate them.

|Contrast|Target|Training|Held out ± SE|Simultaneous 95% interval|
|---|---:|---:|---:|---:|
|Exchange sum|−22.39766|−20.520|−20.725 ± .2902|[−21.3754,−20.0746]|
|Shape|0|−.10002|−.11596 ± .02195|[−.16516,−.06677]|

## Arbitrary correlations and fitted alternatives

If each fluorescence bit error probability is ≤ε, the event that an adjacent product changes has probability ≤2ε and changes X_i by at most 1/2. Thus a linear contrast with weights u shifts by at most 3ε Σ|u_i|. For ε=.001 this gives **.075 and .003959**. This bound allows outcome-dependent mistakes, arbitrary neighboring crosstalk and errors shared across the chain. Transfer of the quoted per-particle calibration to each ion and basis is an assumption. Even an average .001 bound across sites suffices to bound the total shift by .0765 by counting two incident edges per site. The interval misses are much larger.

[readout.py](readout.py) also integrates two explicit, outcome-independent XOR error models. The first flips separate sites with unknown rates p_i independently uniform on [0,B]. The second independently flips sites with p_i and adjacent pairs together with rates c_i. All primitive rates in the latter are uniform on [0,B/3], so the three possible events touching an interior site respect the cap. A burst common to both ends of a bond cancels in its product. Its gain is

    g_i=(1−2p_i)(1−2p_{i+1})(1−2c_{i−1})(1−2c_{i+1})

with nonexistent bursts set to zero. Conditioning on ideal target b, use a diagonal Gaussian working likelihood for the 50 per-split bond estimates with means b_i g_i and fixed marginal variance ceiling 3/(16·100). The composite scores below ignore inter-bond covariance. They are diagnostics, not calibrated shot-level odds. The training log score integrates the normalized priors. Prediction integrates the second half conditional on the first, ln Z(both)−ln Z(train). Both columns subtract the zero-flip model. Chain contraction retains p_i,c_{i−1},c_i. Orders 12 and 16 of Gauss–Legendre quadrature agree within 10⁻⁶. A backward pass gives each site and burst posterior mean. Only posterior summaries are reported because these ground-state measurements cannot calibrate a 51-site confusion matrix independently of b.

|Cap B|Model|Δln Z training|Δln prediction|Mean site / burst rate|Predicted total|Predicted shape|
|---:|---|---:|---:|---:|---:|---:|
|.001|Independent|1.02|.94|.000503 / 0|−22.353|−.000001|
|.001|Bursts|.66|.60|.000167 / .000167|−22.368|.000081|
|.10|Independent|6.94|13.40|.03512 / 0|−19.366|−.00132|
|.10|Bursts|21.36|19.60|.01572 / .01569|−19.730|−.00225|

The broad diagnostic improves the relative score but fails the held-out contrasts at its posterior mean. This comparison changes prior volumes as well as the correlation structure. No prior-uniform exclusion of all broad channels follows. With independent rates, multiaffinity puts the minimum shape at a box corner. A two-state recursion gives −.000914 at cap .001 and −.08175 at cap .10. An exploratory one-sided check selects positive weights max(0,b−training mean) after reflection averaging. An attenuation can only raise this weighted sum of negative bonds. The held-out difference −.01187 ± .00489 is in the opposite direction. This last choice is exploratory.

## The authors' magnetization model

With p₁,p₂ denoting Appendix D3–D7 rates and n initially up spins, observed up count is the sum of independent Bin(n,1−p₁/2−p₂) and Bin(51−n,p₁/2) variables. The fixed input excitation count and a homogeneous tensor-product channel make this convolution valid even for a coherent superposition of bit strings in that sector. Appendix C's alternating pattern has n=25. Include n=26 as a convention control. Uniform independent [0,.10] priors, an ordered count likelihood over the 100 training Z shots and numerical integration at orders 84 and 112 give

|n|p₁ ± posterior SD|p₂ ± posterior SD|ln Z training|ln prediction, held Z|
|---:|---:|---:|---:|---:|
|25|.03307 ± .00948|.02464 ± .00469|−168.28|−165.63|
|26|.01769 ± .00834|.06115 ± .00534|−171.31|−167.29|

These conditional rates absorb departures from ideal fixed-sector preparation and other noise. They are not new fluorescence calibrations. The Z-count likelihood and bond summaries share shots. Their scores must not be multiplied.

The adjoint channel scales X and Y by r=√[(1−3p₁/4)(1−3p₁/4−p₂)]−p₁/4 and sends Z to zZ−p₂I with z=1−p₁−p₂. In a spin-½ ground doublet each diagonal two-spin correlation is b_i/3 because its traceless rank-two part has zero matrix elements within total spin ½. Writing m_i=⟨Z_i⟩, the scalar prediction is

    b′_i=(2r²+z²)b_i/3 − p₂ z (m_i+m_{i+1})/4 + p₂²/4.

The homogeneous gain cancels in w. Since |m_i|≤1 and Σw>0, shape is at least −.10 Σ|w_{i−1}+w_i|/4 with missing edges zero. Even adding the fluorescence allowance gives **−.05345**, outside the simultaneous interval. Using X and Y alone removes the additive terms entirely. Their held-out shape is −.07088 ± .01800 versus zero before fluorescence. This check does not require selecting a member of the doublet.

## Which entropy can noise lower?

For a spin-scalar moment on each bond, any list of attenuations 0≤g_i≤1 can be realized by a mixture of unitaries. For each cut i independently, with probability 1−g_i twirl the suffix by one shared uniformly sampled Pauli. Each internal dot product is invariant and a crossing bond averages to zero. Composing the maps realizes the desired moments. On any interval the induced map is still a mixture of product unitaries. By concavity this witness state has entropy at least the original. The maximum-entropy fit to these attenuated moments has entropy at least as large as the witness. This rules out a downward shift of .493 nat in the **noiseless population moment projection** by independent or correlated XOR attenuation.

The same projection argument covers the above homogeneous D3–D7 range even though decay itself is nonunital. For these target bonds −.651<b_i<−.297. A two-spin pair has triplet probability 3/4+b_i, hence |m_i+m_{i+1}|≤2(3/4+b_i). Also .64≤(2r²+z²)/3≤1−1.3p₂ by r²≤1−p₂ and z²≤(1−p₂)². Substitution gives b_i≤b′_i<0 on the stated parameter rectangle. Therefore the required witness exists for those scalar moments as well.

**Limit of attribution.** Appendix D9 actually fits 243 bases by a least-squares frequency loss with an explicit noise channel and reports a noise-mitigated Gibbs entropy. Three global settings cannot repeat that estimator. Finite fitting bias, ion-dependent rotations, leakage or a misspecified mitigation channel can lower its estimated entropy. The independent raw shape check still rules out the ideal target with the calibrated detection-only and tested homogeneous channels. A decisive attribution requires a held-out end-to-end D9 reconstruction on an ideal synthetic target, per-site and neighboring calibration preparations in all relevant bases, and a swap of hardware labels.

Run python readout.py with the two local inputs to regenerate [readout.log](readout.log). No random sampling is involved.

## Additional bounded-outcome sensitivity

For each of the 200 held-out X and Y strings take s=−w·X using the signed bond products divided by four. Put A=Σ|w|/4 and u=.001Σ|w|. The homogeneous channel gives zero shape on each axis. Even outcome-dependent fluorescence errors at the per-shot conditional cap give E[s | past]≤u. Therefore the product of 1+λ(s−u)/(A+u) over shots is nonnegative with expectation at most one for any fixed 0≤λ≤1. Averaging these products for λ=0,.01,…,.99 gives ln E=4.72930, reciprocal .00883. This exploratory score checks robustness to abandoning the Gaussian approximation. It requires the conditional-mean null, and it was designed after seeing prior summaries. It does not retroactively provide a blind p-value or exclude detector drift.

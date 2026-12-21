# Twelve-ion tomography · blinded calibration and a public-data cross-check

**Test.** Can fitting a noisy ideal Heisenberg window with the full measurement loss of [Joshi et al., Appendix D](https://arxiv.org/abs/2306.00057) generate a .493-nat entropy deficit? We use all 243 bases, 4096 strings per basis including unobserved outcomes, all eleven independent exchange coefficients and all five single-ion Kraus operators. The [forecast](ion_forecast.md) concerns a known synthetic target. The subsequent public-data split and basis-order checks are exploratory.

## Data, operator and observer

* Target the open isotropic 51-site ground doublet, on sites 18–29 in one-based labels. Use the equal mixture with its global X flip as in Appendix E and [Supplement II](https://www.nature.com/articles/s41586-023-06768-0). [LAW-0397](../LAW-0397/target.md) tested the convergence of this DMRG reference. The same finite TeNPy setup with bond dimension 80 gives S=1.597502 nats. This is a numerical proxy for a known Hamiltonian. The .492832-nat reference is a mean across 17 overlapping windows. The released Figure 2 model for this one interval gives S=1.118920, a target minus reconstruction of .478582.
* The model is the normalized exponential of minus Σ βⱼ Sⱼ·Sⱼ₊₁ with S=σ/2. We absorb J into β. Return the natural-log entropy **before** the noise channel. Fits start from βⱼ=4j(12−j)/12 for j=1,…,11. The solver sees only the measurements, calibration counts and fixed settings. The state and calibration labels are not fit inputs.
* Generate three ideal and three noisy trials at (p₁,p₂)=(.033,.025) near [0398](../LAW-0398/readout.md)'s Z-count center. Apply the full D3–D7 product channel to the spin-averaged target. For each basis take 100 fresh strings. Take another 200 independent calibration counts on a fixed-number, 25-up reference. The observed number of ups is the sum of independent binomials Bin(25,1−p₁/2−p₂) and Bin(26,p₁/2). Fit p₁,p₂ on [0,.1]² to the sample mean and unbiased variance. The simulated reference is separate from the spin-averaged state. Use NumPy generator seed 399 and shuffle the trial labels before estimation. This is algorithmic blinding. An exactly noiseless calibration sample itself reveals that condition.
* The period-five measurement scheme assigns each five-letter word from X,Y,Z to the twelve sites by repetition. The channel sends X,Y to rX,rY where r=√[(1−3p₁/4)(1−3p₁/4−p₂)]−p₁/4 and Z to (1−p₁−p₂)Z−p₂I in the adjoint picture. For a given setting we compute all product moments with the Walsh transform. For a string of Pauli operators with X/Y support f, Y/Z support z and an even count of Y, its expectation equals (−1)^(#Y/2) times Σᵢ(−1)^(i·z) ρᵢ,ᵢ₊𝒇 with binary XOR indices. Odd-count axes vanish by global spin flips and reality before the noise map.
* Parseval's identity gives D9 exactly as 1/4096 times the sum over every setting and every subset of the squared difference of predicted noisy and empirical product moments. This identity permits an efficient implementation of all 995,328 probability residuals. It does not discard rare strings or substitute a bond-only fit. We diagonalize magnetization blocks with spin-flip partners. For Gibbs matrix elements we omit eigenstate weights below 10⁻¹⁵, totaling less than 4.1×10⁻¹² in mass, and keep the full spectrum for entropy. Derivatives use the adjoint transforms and divided differences of the normalized exponential. BFGS uses a preconditioner from the initial probability Jacobian. The gradient check requires a maximum transformed component below 2×10⁻⁶. A stationary solution may be local. No global-minimum certificate is assumed.
* Checks include a population Gibbs target with βⱼ perturbed by 5% times a cosine, an independent full Kraus contraction for four strings, and a directional finite difference. The initial attempt to exploit identical X,Y,Z correlations on the finite DMRG state missed one probability by 2.57×10⁻⁸. The final calculation permutes axes only on the exactly SU(2)-invariant Gibbs family and uses direct axes on the DMRG state. Synthetic sampling uses inverse CDFs to avoid floating-point changes in random-number consumption under sequential binomial sampling. Two development versions with multinomial sampling also gave no deficits at .493. Their repetitions are excluded from the final count.

## Synthetic result

[All scores](ions.log) include objective values and nuisance estimates. **The injected state does not reproduce the observed deficit.** Gibbs population closure is 1.565935 versus 1.565936 nats, with maximum fitted β error about 10⁻⁶. The full DMRG population fit, an exploratory test for misspecifying the Gibbs family, gives 1.621522 without noise and 1.621757 under the specified noisy map. This bias is upward by about .024 nat.

|Generator|Recovered entropies from unlabeled calibration|Median S_true−S_fit|Count losing ≥.493|
|---|---|---:|---:|
|Ideal|1.662215, 1.530563, 1.705411|−.064713|0/3|
|D3–D7|1.603557, 1.559288, 1.549906|.038215|0/3|
|Noisy, with generating calibration revealed after fitting|1.665476, 1.574262, 1.556571|.023240|0/3|

The largest blinded downward shift was .066940. Both median gates passed. The oracle repeats the same three noisy cases. With only three independent draws per channel, the exact one-sided 95% upper limit on the chance of losing .493 nat from zero such occurrences is 1−.05^(1/3)=.632. Detecting at least one such failure with 90% probability if its frequency were 5% would require 45 independent trials **per** channel. No high-confidence rejection of bias in other states or noise models follows.

## Public data · exploratory order and noise sensitivity

**The deficit survives the matched synthetic inversion check and the calibrated refit of this window.** The signal depends strongly on how detector and preparation noise are removed. The archived Figure 2 estimate and our split refit agree closely under one plausible convention. We do not infer that state preparation is the sole cause.

Credit for the measurements to M. K. Joshi, C. Kokail, R. van Bijnen, F. Kranzl, T. Zache, R. Blatt, C. F. Roos and P. Zoller, [Zenodo v1](https://doi.org/10.5281/zenodo.8279583), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [extractor](extract.py) checks and transforms RawData/dataRawParam_GS_Delta_1.mat into [ion_window.txt](ion_window.txt). The header holds 200 global Z up-counts from the last row. Each of 243 rows gives the five periodic setting codes starting at column 18 of combtomohistory, followed by the 200 outcomes of bits 17–28 of combdatasorted, least significant first after dropping its index column. Codes 1 through 6 denote X, −X, Y, −Y, Z, −Z. Flip the measured bit on negative axes. No filtering by outcome.

**Order check.** The release Readme identifies ion 1 with the least significant bit and the first basis-history column. Taking these together literally gives the wrong correlation pattern. Test all ten cyclic and reflected assignments of the period-five settings. With local site j=0,…,11 and zero-based positions in the extracted word, the literal code is j mod 5. The reflected code is (1−j) mod 5 because the original 51-site axis index becomes 50−(17+j). This is a *relative* reversal. Data alone cannot tell which array or physical label should change. The first 100 shots give mean same-axis neighboring products −.30355 literal versus −.52698 reflected. The remaining 100 give −.29360 versus −.51306. The other eight assignments lie between −.278 and −.206 across halves. Uniform settings used in 0398 remain unchanged. The orientation check was motivated by the measured correlations and cannot serve as a new blind test.

**Calibration.** Use the 200 measured Z counts and 25 initial ups from the alternating pattern. Moment matching gives (.055888,.020518), different from the predictive calibration in the synthetic test. The reverse sector choice gives (.019669,.056737). The same Z settings contribute to tomography and calibration, so the two validation halves share nuisance information. Fit direct frequencies to D9. Additionally average them with their global spin flip by reversing Y and Z outcomes as in the Appendix E symmetry prescription, retaining the D9 model. This tests a postprocessing convention. Nonunital decay and symmetrization can fail to commute.

|Model|First 100 S|Last 100 S|Mean of fits|Target−mean|
|---|---:|---:|---:|---:|
|Reflected, 25-up calibration|1.154646|1.083047|1.118847|.478656|
|Reflected, 25-up, empirical spin-flip averaging|1.156137|1.083749|1.119943|.477559|
|Reflected, 26-up calibration|1.257341|1.185728|1.221535|.375968|
|Reflected, ignoring noise|1.807277|1.702779|1.755028|−.157526|
|Literal alignment, 25-up calibration|3.543707|3.494096|3.518902|−1.921399|

[Raw split scores](real.log) · [Spin-flip check](sym.log). The reflected 25-up model has lower opposite-half D9 than literal assignment in both directions (2.59968 vs 2.74737, 2.57672 vs 2.72260). Ignoring noise changes these scores only to 2.60260 and 2.57736 despite the large entropy shift. These are summed quadratic losses across settings. They do not define odds. Swapping halves is a sensitivity test, and the half difference is not an independent calibration uncertainty. A more informative measurement would include separate calibration states in each basis, with crossed hardware labels and a tested noise map. No reproduction of the authors' exact optimizer, systematic uncertainties or all 17 windows is claimed.

## Replay

With pinned requirements, single-threaded BLAS and a C++17 compiler, run these commands in a scratch copy.

~~~bash
g++ -O3 -shared -fPIC -std=c++17 ionwalsh.cpp -o ionwalsh.so
python ions.py
python real.py
python sym.py
~~~

The three reports need no network access. Optionally regenerate the compact extract via python extract.py followed by the original MAT path as an argument. [ions.py](ions.py) adapts the 0397 target calculation and adds the full measurement optimizer. [ionwalsh.cpp](ionwalsh.cpp) implements the Pauli transform, local noise and their adjoints. [real.py](real.py) and [sym.py](sym.py) handle the split refits.

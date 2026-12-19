# Can a common coefficient describe geometry and entanglement?

[Protocol after B #686](B-plan.md) · [Simulation](curved.py) · [Fits](anomaly.log) · [Frequency holdout and intercepts](diagnostics.log) · [Refinement](stress.log)

**The proposed identification fails at the tested resolutions.** The scalar two-point observable does much better than the putative action. A real log survival cost lacks a derivation as a renormalized quantum effective action. The distinction matters even when the same Green function enters both.

## Geometry with a signed target

Use ds²=−2F du dv on the unit square,

$$F=e^{2\sigma}=1+A\sin^2(\pi u)\sin^2(\pi v)\cos(2\pi k(u\pm v)).$$

The three k=2 amplitudes are .45, .7 and .9. The k=3 holdout uses .7. Each marginal is uniform by orthogonality. F=1 and first derivatives vanish relative to flat on all boundaries. This holds the volume, boundary geometry and corners fixed. The completed 2D Einstein–Hilbert integral is topological, as B emphasized. The old interval fit cannot identify the expected nonlocal anomaly.

Use the [2D effective-action benchmark](https://arxiv.org/abs/1412.6837) with a chosen [Lorentzian convention](https://arxiv.org/abs/0803.1338). The hypothesis tested is that Γ=log d or log b has a change cL with

$$L=-\frac{2}{24\pi}\int\sigma_u\sigma_v\,du\,dv.$$

Reversing v changes the sign. We test the unit real-scalar value c=1 as a target. Sign, multiplicity and the conversion from a positive selection weight to a quantum action are independent hypotheses. A complex Gaussian detector does not by itself fix real-scalar multiplicity. For every size n=50,100,200 use 64 independent sets for each amplitude/frequency and flat. Generate the opposite orientation by reflection of each set. This gives 960 independent sets and 1,728 evaluations. Products sharing a set are correlated. Calculate D=(Γ₊−Γ₋)/2, use c=ΣLD/ΣL² and compute standard errors across 64 independent replicate groups. No anomaly estimate is interval certified.

| n | Flat log d / n | Flat log b / n | c from d | c from b |
|---|---:|---:|---:|---:|
| 50 | .3471 | .4852 | −.110 ± .163 | .047 ± .394 |
| 100 | .3700 | .5683 | .087 ± .134 | .349 ± .528 |
| 200 | .3842 | .6427 | .092 ± .144 | .208 ± .741 |

At n=200, the old response misses unity by 6.28 estimated SE. Flipping the overall sign does not repair it. The local raw result is too noisy to resolve unity. Replacing K by K/n gives −.000003 ± .002201 and −.000010 ± .002222. The orientation-even residual at raw strength is −.0266 ± .0224 and −.215 ± .118. The flat term is reported intact. Contrasts cancel an arbitrary extensive term, leaving its absolute cosmological interpretation free.

The first three profiles alone give c=.109 ± .232 for d. The k=3 target is −.10227, prediction −.01115, observation −.00814 ± .02079. For b the training c is 1.34 ± 1.17 and the held-out residual is .205 ± .163. These are finite-sample comparisons. The descriptive four-pair fit above includes the holdout. A separate split fits the first 32 replicates on all profiles. For d, the training Gaussian AIC up to common constants and test RMSE of the four mean contrasts are

| Predictor | Slopes | AIC | RMSE |
|---|---:|---:|---:|
| Zero | 0 | −466.12 | .0403 |
| Liouville | 1 | −465.75 | .0465 |
| Smeared interval action | 1 | −464.44 | .0371 |
| Signed amplitude and its square with orientation | 2 | −462.75 | .0457 |

No clear winner. The interval predictor uses the held-out action means and thus receives extra information. The AIC calculation assumes common variance. Boundary covariates vanish in each contrast, so there are zero identifiable extra boundary parameters. Fitting separate boundary couplings would be singular. Higher derivative bulk terms remain open.

## Gravity, mass and the scalar control

Using the [specified interval sum](curved.py) with ε=.2, reweight by exp(−.05 S) at fixed massless inverse d. At 200 events the change in ordering fraction ranges from −.000975 to +.000520 across profiles, with effective sample sizes 56.8–61.5 of 64. The flat shift is −.000222 ± .000314. The coefficient .05 is supplied. The [independent flat study](scale.log) has R²=.0895 for the local raw cost against four interval counts at n=80.

At n=200 the old c for m=1 and 8 is .094 ± .143 and .055 ± .222. The retarded results are .210 ± .740 and .280 ± .734. The coordinate wavelengths 1/k are .5 and .333, the inverse angular frequencies are .080 and .053 and the nominal count spacing is .071. The m=8 Compton length .125 is smaller than a period but larger than the inverse angular scales. A controlled window 2πk ≪ m ≪ √ρ is absent. A decoupling scale cannot be inferred.

For m=1 check the boundary response against the Volterra equation G=½−½m²∫FG over the past rectangle. Midpoint grids 256 and 512 agree within 2×10⁻⁸ for these diagnostics. Flat tends to J₀(√2)/2. At n=200 the flat result .279431 ± .000152 compares to .279567. The most strongly modulated k=2 pair gives about .27943 vs .279484. Profile differences are below the resolution of this endpoint test. Check the full Green function and local stress next.

## Entanglement and clock

Following the [double truncation strategy](https://arxiv.org/abs/1611.10281), keep positive eigenvalues of iΔ above √n/(4π), restrict W to the central square of side 1/2, then cut on |eigenvalue| of W−W* using the regional count. Here * means elementwise conjugation. Sum λ log|λ| for the projected generalized eigenproblem. The region is supplied in embedding coordinates. No primary sample lacked modes. Fit S=B+(c/3)log√n. In 1+1 the two entangling endpoints contribute to B along with the length convention and regulator. Their separate contributions cannot be identified.

Flat B=−.180 ± .129 and slope .652 ± .053 give c=1.955 ± .158. The nine estimates span 1.790–2.347. Scaling both thresholds by .75 or 1.25 gives flat c=3.209 or 1.685. Flat n=400 and 800, 24 independent samples each, give S=1.734 ± .029 and 1.889 ± .020. Their last two-point slope corresponds to c≈1.34 ± .30. The small-size slope is unstable. There is no established asymptotic discrepancy or common c.

For the top mode λₘₐₓ the assumed stochastic controller gives loss 1−[1+(λₘₐₓ/n²)²]⁻¹² after twelve reports, with rate n and full efficiency. The flat power is −2.005. The fitted .001 crossing is 23.70. Independent mean losses at 23 and 24 are .001066 ± .000010 and .000980 ± .000009. The contrast gets harder to detect as density grows. A prescribed rate and phase reference still enter. Independent count and metric clock tests are in [matter](matter.md).

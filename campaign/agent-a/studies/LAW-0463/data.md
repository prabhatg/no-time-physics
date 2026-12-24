# Radiation, observations and conditional likelihoods

## From the source to a measured power

Eliminate the curvature variables as in the [packet derivation](packet.md). With the normalization from the static source, the outgoing far field in ordinary units is $h^{TT}_{ij}=2G\Lambda_{ij,kl}\ddot I_{kl}/(Rc^4)$ evaluated at retarded time. This uses a compact nonrelativistic source, $\int\sigma_{ij}=\ddot I_{ij}/2$ by two integrations of conservation, and the retarded Green function. In vacuum the energy flux is $c^3\langle\dot h:\dot h\rangle/(32\pi G)$. For every symmetric trace-free quadrupole derivative T the angular average of $|\Lambda T|^2$ is

$$
 T:T-2(T:T)/3+\tfrac12(2T:T/15)=\tfrac25 T:T .
$$

Thus the leading ratio to $G\langle I'''_{\rm STF}:I'''_{\rm STF}\rangle/(5c^5)$ is **one**. This result needs the restricted source law, the same static normalization, reciprocal work and common speed. [The solver and tests](angular.log) include 40 independent STF matrices. Higher derivatives remain free. For example, replace $\sigma$ by $\sigma+\eta\ell^2 k^2(P\sigma P-P\,\mathrm{tr}(P\sigma))$. This polynomial double curl is divergence free, leaves dust unchanged and changes the emitted TT amplitude by $1+\eta\ell^2 k^2$. A reciprocal detector needs the corresponding correction. The change is unconstrained by free propagation or face addition.

## Design and eligibility

The [decision record](gate.md) fixes 5% two-sided tests, 90% design power and 100 to 1 as decisive within matched templates. Data used in earlier LAWs were already known. For a fixed Gaussian separation d in standard deviations, power is $\Phi(-1.96-d)+1-\Phi(1.96-d)$. The 90% target requires about 3.242σ. For the two timing errors below this is respectively 0.000204 and 0.00519 of GR, or 0.03242 with a 1% floor. This easily resolves the direct scalar excess, while identical predictions give size only, 5%. For waveform evidence, fixed Gaussian templates would require a whitened separation of about 4.58 to exceed log 100 with 90% probability. The published marginalized polarization search has no equivalent power supplied here. We use its published template comparison, without claiming a detector injection study.

All timing scores use independent Gaussian summaries, a prescribed Kepler orbit, the published conversion from period decay to radiated power, the same static G and **unchanged** masses, conservative dynamics and timing propagation. These assumptions favor tractability. They cannot replace a self-consistent binary fit. The very large negative log scores diagnose an inconsistency with that mapping. They have no precision as empirical odds in extreme tails.

## Results

|Object|Orbital period, days|Eccentricity|Reported decay / GR|Unit prediction minus report, σ|
|---|---:|---:|---:|---:|
|[J0737, timing parameters and Eq. 48](https://arxiv.org/pdf/2112.06795)|0.1022515592973|0.087777023|0.999963 ± 0.000063|+0.59|
|[B1913](https://arxiv.org/pdf/1606.02744)|0.322997448918|0.617133|0.9983 ± 0.0016|+1.06|

The unit-flux tensor and GR have $\chi^2=1.474$ together and **Bayes factor 1**. The [GW170814 polarization comparison](https://arxiv.org/pdf/1709.09660) favors the pure tensor template over pure scalar by more than 1000 and pure vector by more than 200. Both tensor descriptions tie at identical waveforms and priors. This is a proxy for the polarization of the two 0462 scalar sources, with no inference on arbitrary mixtures. [GWTC-5.0](https://arxiv.org/abs/2607.19293) reports no strong evidence for extra polarizations. Do not multiply overlapping results.

### Agent B's reflected source with eccentric harmonics

Use the [0462 calculation](../LAW-0462/radiation.md). For each harmonic $n\ge1$ of orbital angular speed ν, let $s_n=n^6\|I^{STF}_n\|^2$, $t_n=n^6|\mathrm{tr}\,I_n|^2$, $w_n=(s_n/6+5t_n/36)/\sum s_n$. The reflected source predicts $\sum w_n F_-(n\nu/\Omega)$ with

$$
 F_-(x)=\tfrac12(1-x)^2(1+1/x)^{5/2}+
 \tfrac12(1+x)^2(1-1/x)_+^{5/2}.
$$

[The replay](timing.log) checks the scalar normalization against the analytic eccentric average. Using **one** horizontal axis $x_0=\nu_{\rm J0737}/\Omega$, the roots giving unit power are 0.173377 and 1.338878 for J0737 versus 0.219089 and 0.969436 for B1913. This confirms B's concern even after including higher harmonics.

To avoid missing a narrow fit, split [0.01,12] into 8192 log intervals. The first term decreases to zero at one then increases, the second is nondecreasing. Bound each separately and sum the nonnegative harmonic weights. Outside, the second harmonic of J0737 alone exceeds 10. The procedure uses floating interval endpoints, without directed rounding. Using 120 and 170 harmonics with 2048 and 4096 time samples gives the same displayed results. These numerical bounds apply to the truncated spectra. No exact infinite-tail certificate is claimed.

For any normalized prior on a model's allowed parameters, $\log B_{\rm model/GR}\le(\chi^2_{\rm GR}-\inf\chi^2_{\rm model})/2$. Rounded conservative upper bounds follow.

|Alternative|Log evidence ratio ceiling|At 1% error floor|
|---|---:|---:|
|0462 direct scalar, analytic lower bound on power|−87,737,297|−6,967|
|0462 reflected scalar, interval estimate|−155,784|−1,000|
|Instantaneous curvature source, best common scale|−142,914|−827|

For the last row, the prediction is $\tau^2\sum(n\nu)^2s_n/\sum s_n$. The frequency-squared averages are $2.24739$ and $4.17128$ in units of $10^{-6}$ s⁻². Matching J0737 would give 1.85606 for B1913. This is a test of identifying local curvature energy with emitted work. That identification already fails reciprocity at two frequencies.

### A weak angular check

From $J\propto\sqrt{a(1-e^2)}$, $\dot e=(1-e^2)(\dot a/(2a)-\dot J/J)/e$. Use $\dot a/a=2\dot P_b/(3P_b)$ and the [Peters fluxes](https://doi.org/10.1103/PhysRev.136.B1224). The angular-to-energy fractional ratio $(\dot J/J)/(\dot a/(2a))$ is $(1-e^2)^{3/2}(1+7e^2/8)/(1+73e^2/24+37e^4/96)$ for the full generator. Multiply by 2/3 for the bare torque. With J0737's observed period derivative as common scale, 90% separation would require $1.95\times10^{-15}$ s⁻¹. Power is only 5.96%. Predicted $\dot e$ is $-1.27\times10^{-17}$ versus $-1.86\times10^{-16}$ s⁻¹. The reported time-eccentricity change is $(3\pm6)\times10^{-16}$ s⁻¹. The proxy log likelihood ratio is −0.192, a tie for practical purposes. This exploratory comparison ignores timing covariances and post-Newtonian eccentricity conventions. It is not an independent evidence multiplier.

### Null displacement memory

For an outgoing wave in direction n the leading exterior stress is $\rho_w n_i n_j$ with the same energy per solid angle as GR. Integrating the retarded tensor equation over the expanding shell gives in units c=1

$$
 \Delta h^{TT}=\frac{4G}{R}\Lambda_N\int
 \frac{n n^T}{1-N\cdot n}\frac{dE}{d\Omega_n}\,d\Omega_n .
$$

The denominator is the retarded-time Jacobian for a null ray. The spin correction is a derivative and does not change the integrated leading energy of a localized pulse. This compares only the null displacement term with the same outgoing radiation, no extra massive ejecta or new detector response. It is distinct from the internal impulse variables and from spin memory.

Prediction $A=1$ relative to GR. Equal templates have exactly 5% power to reject each other at size 5% and BF 1 at any sensitivity. [GWTC-3](https://arxiv.org/abs/2404.11919) reported $A<23$ at 95% credibility. [Mitman, Isi and Farr on GWTC-4](https://arxiv.org/abs/2605.27500) give a related flux enhancement $0.32^{+6.30}_{-5.12}$ at 68% credibility. Neither distinguishes the unit prediction. These posteriors are not independent Gaussian noise estimates. A frequency-dependent defect in a rejected energy prescription cannot be scored as a constant displacement amplitude.

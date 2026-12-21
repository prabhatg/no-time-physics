# One source amplitude per column, one response per row

[Independent power analysis](power.md) · [Benchmark matrix](matrix.log) · [Calculation](matrix.py) · [Joint constraints](gates.py) · [Decisions](gates.log)

## Which quantities can actually share a matrix?

Start with [0164's two-source relation](../LAW-0164/joint.md). In the weak, unscreened limit, write $\sigma=d\phi/M$ and $q_i=\partial_\sigma\log m_i$. Each static source supplies $\sigma_s=2d^2q_s U_s$ for negative Newton potential $U_s=\Phi_s/c^2$. For finite range use the Yukawa-weighted potential of the actual source and integrate the detector response. Upon dividing **each nonzero known transfer** out of the measured signal, a single linear mode predicts

$$
 M_{is}=k_i b_s,\qquad M_{is}M_{jt}-M_{it}M_{js}=0 .
$$

The k are dimensionless material derivatives. The b are source amplitudes in a stated normalization. A clock measures the potential transfer, an accelerometer measures its gradient, and a recoil experiment measures a ratio. A static uniform field gives no acceleration. A zero transfer cannot be divided out to create a measurement. A stored count volume reacts quadratically to null stress in 0374, not linearly to σ. Its leading derivative about zero vanishes. For a preloaded background it requires an explicit stress and Jacobi response and independent duration normalization. A counted geometric ruler has zero direct material susceptibility for fixed h and fixed sampling. Its propagation can still change. Such rows are controls or missing, not additional nonzero constraints.

|Probe|Row coefficient after calibration|Failure mode|
|---|---|---|
|Composition pairs|$q_i-q_j$ for the acceleration difference divided by the known signed source gradient|Eötvös normalization contains a small pair-dependent denominator. Retain it in precision fits.|
|Sr/Cs, Yb⁺ E3/E2, Yb⁺ E3/Cs|At low fixed α take −66899/90000 for Sr/Cs and E3/Cs as in [0374](../LAW-0374/drift.md). The E3/E2 leading EM term is zero. Use +.003099 as an illustrative nuclear contribution.|A free Cs magnetic response changes these slopes. For an EM derivative add −2.77, −6.95 and −8.78 times the EM slope respectively.|
|EM, electron, nuclei|EM derivative fixed to zero by matching. Electron set to one. Composite $q=L+(1-L)Q_{\rm mass}$ at leading order.|Running, form factors and binding are supplied, with no predicted gauge hierarchy.|
|Recoil and clocks|Sr recoil slope .71205483 for [the specified ratio](../LAW-0374/clocks.md). [Excitation transfer](state.md) tests a different mass defect.|Independent optical gain and state-dependent support. ℏ and the dispersion relation are inputs.|
|Counted rods and duration|No direct scalar derivative on a fixed unmarked geometry. [Period and separation estimator](order.md) calibrate propagation independently.|Sampling drift can mimic both.|
|Thermal probes|Material temperature derivative times common heating profile can itself give rank one.|Vary heat load independently of source charge, instrument the bath and reverse source composition.|

* **Earth, Sun and laboratory** have $b_s=2d^2 q_s$ with geometry divided out. In the matrix example use Earth .28533517 and Sun .28 with a .26–.30 sensitivity test. [Bench](bench.md) retains finite-size effects. At the earlier nominal ceiling the fractional denominator correction to Eötvös normalization is of order $10^{-12}$ for baseline matter. For precision use $\eta_s^{ij}=2d^2q_s(q_i-q_j)/[1+d^2q_s(q_i+q_j)]$ for the long-range model.
* **Galaxy** requires a halo profile, orientation, species and charge. Dark matter need not be the ordinary source. **Cosmological drift** gives $b_s=\dot\sigma$ per time unit. The homogeneous limit gives clocks but no free-fall row. **Coherent dark matter** gives a complex mode amplitude per frequency with gradients depending on its wave vector and the state of the field. Treat unknown or superposed spatial modes with [the flux test](bath.md). These are not three additional full data columns.
* Assuming sharp heavy quark thresholds, $L=2/9$ or $35.1288$ for the two prescribed high-scale slopes. The [matrix benchmark](matrix.py) uses the same leading factor $1-H$ for the relative sensitivities upon changing the strong slope by $H=44.879895$. A common dilation is invisible. The two-loop shifts and unknown magnetic and nuclear response in 0374 preclude treating this illustrative transfer as exact for atoms.

## Data and decision

For the baseline at $d=10^{-6}$ the Earth and solar Be–Ti entries are −3.189 and −3.129, with Be–Al Earth −2.326, all in $10^{-15}$. The withheld Be–Al Sun prediction is −2.283. For the amplified example at $10^{-8}$ the corresponding prediction is +1.166. Both calculated transfers pass, and reversing only the last sign fails. This is a noiseless closure check with a common assigned law, not independent experimental validation.

An exploratory use of [Wagner et al., Table 3](https://arxiv.org/pdf/1207.2442) gives the following actual measurements in $10^{-13}$. The published table was known before calculating.

|Difference|Earth|Sun|
|---|---:|---:|
|Be−Ti|0.3 ± 1.8|−3.1 ± 4.7|
|Be−Al|−0.7 ± 1.3|−5.2 ± 4.0|

The naive prediction from the three central values is +7.23, opposite to the observed −5.2. Its pivot is consistent with zero. Using the [profile method](power.md), distance to the rank-at-most-one set is only **0.3534** under independent Gaussian errors. Varying common within-row correlation from −.5 to +.5 gives .315 and .407 at the endpoints. Distance to the zero matrix is 1.563 under independence. These are lengths in whitened measurement space, not significances calibrated for a composite null. The pointwise two-error boxes admit zero, rank one and rank two.

The independent [power test](power.md) first specified a sign flip in the solar Be–Al channel. At the earlier ceiling $|d|=2.436\times10^{-6}$ the mean separation is .05134 in noise units, far below five. Even a perfect division of three noiseless calibration entries cannot cure the real noise. There is no strictly positive universal sensitivity threshold for arbitrary rank-two alternatives. With independent Gaussian errors, the specified template needs $d=2.404\times10^{-5}$ to reach distance five and $3.149\times10^{-5}$ is sufficient for 95% power with a one-sided five-sigma false-alarm bound. Both exceed the long-range ceiling.

**Proposed experiment.** Use two co-located composition pairs and extract both solar and Earth components from the same rotation campaign. Fit the full covariance of both directions and both dipoles, retaining environmental and calibration channels. Alternate composition assignment and use same-material nulls. A future Ti–Pt and Be–Ti campaign at respective standard errors $10^{-17}$ and $2.4\times10^{-16}$ on **each** direction would reach the specified alternative at $d=10^{-6}$ under the modeled Gaussian conditions. Those projected sensitivities are assumptions for both directions. Simultaneous solar performance is undemonstrated. No detection follows if the actual scalar is absent or smaller.

Z3 uses exact reals with rounded coefficients. It enforces the four force boxes above, the signed MICROSCOPE screen, the clock drift boxes on the baseline and stationarity on the amplified alternative, a leading recoil relation, a matched EM null and zero optional halo and dark amplitudes. The solar annual entry is a response coefficient and not an independent annual measurement. The free instrument, screening, unresolvable pivot and signed-residue examples show how to evade inference. A common thermal drift passes a rank-one test. A pair of mediator columns gives a minor equal to the product of the two charge wedges, which vanishes if either direction is aligned. Even one field with [two-particle exchange](cut.md) can fail the test. Lean proves the factor and gain algebra. Identifying the relevant response channels is a physical premise.

## Later solar measurement, exploratory update

A final pre-release search found [Ross et al. (2026), Eqs. 2–3](https://arxiv.org/pdf/2602.02815). The reserved Be–Al solar cell now has a published differential acceleration of $0.66\pm0.61$ fm/s² at one standard uncertainty. The paper quotes a 95% sensitivity of $2.1\times10^{-13}$ in η. Use its acceleration value and standard uncertainty directly for this check. Dividing by the quoted approximate solar acceleration .0059 m/s² gives $1.119\pm1.034$ in units of $10^{-13}$. The quoted sensitivity is not treated as the upper endpoint of a Gaussian interval around the measured central value.

Substitute this new solar cell only, leaving the three older comparison entries unchanged. This is a **cross-campaign sensitivity calculation**. It assumes stable material response and no experiment-dependent offsets, and uses diagonal Gaussian noise because the full covariance is unavailable. The complete earlier Wagner table remains the primary same-report comparison. Do not combine the two solar records as independent replications. The Z3 consistency boxes retain the original table. The [additional Arb calculation](matrix.log) tests both orientations of the reported signal to avoid relying on the direction convention for the replacement.

* With the positive orientation the observed distance to the rank-one set is .386. With reversed orientation it is .555. Distance to zero is 1.387 for either convention. These distances alone give no detection.
* At the nominal 0374 ceiling the predicted signed Be-minus-Al acceleration toward the Sun is −.07992 fm/s² in the model convention. Its sign-flipped rival differs by .160 fm/s², or .262 of the new solar uncertainty if everything else were known exactly.
* After allowing all rank-one nuisance amplitudes to move, the mean separation of the sign-flip alternative from that set rises from .05134 to **.07059** noise units. At a Gaussian five-sigma false-alarm threshold, even the simple closest-null comparison limits power to $4.13\times10^{-7}$ or less. The common-amplitude distance-five threshold falls to $1.2924\times10^{-12}$. The 0374-shaped sign flip requires $d=2.0501\times10^{-5}$ for distance five and $2.6854\times10^{-5}$ suffices for at least 95% power under the assumptions in [power.md](power.md). Neither is within the nominal fixed-slope long-range ceiling.

The new data improve the proposed fourth measurement. The other three still matter because the hypothesis is a factorization with unknown coefficients. A matched multi-direction campaign remains the practical priority. These are conditional design calculations, with no new gravity limit or significance assigned to the combined experiments.

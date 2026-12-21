# Can two materials separate the clock, the ruler and the conformal scale?

[Plan and extension](marksplan.md) · [Generator and decoder](marks.py) · [Scores](marks.log) · [Earlier order test](../LAW-0373/geometry.md)

The 0373 order reviewer received the two mass responses, fixed low-energy fine structure constant, and the request for an overlapping temporal and spatial test. The primary action couples matter to h. In that theory the separate factor relating g to h is invisible. A rival coupling matter to g produces a different answer on resolved profiles. There are also **exactly indistinguishable integrated records** giving different g durations and lengths, including cases imitating the primary h action.

## Two response laws

Work in 3+1 with flat $h=\rho^{1/2}g$ in fixed reference units. Put $g=e^{2\omega}h$. Changes of ω leave all causal comparisons and the Poisson measure invariant because the proper intensity carries a compensating $e^{-4\omega}$. An overall unknown intensity normalization sets the count budget. The primary h matter model has mark rates per h interval
$$ A=e^\sigma,\qquad B=e^{2\sigma/9}. $$
The nontracking comparison uses the same mass laws per g interval, hence
$$ A=e^{\omega+\sigma},\qquad B=e^{\omega+2\sigma/9}. $$
A represents an ideal electronic transition or inverse Bohr length at fixed coupling. B is a pure confinement-scale frequency or inverse ruler spacing. The B law omits quark-mass, nuclear-binding and electromagnetic fractions. Real materials require a sensitivity calculation such as [Damour and Donoghue](https://arxiv.org/abs/1007.2792). No claim is made that a real nuclear clock follows this exponent exactly. σ is the dimensionless field displacement times coupling in the proposed action. No evolution equation for either profile is solved here.

Relative to a homogeneous reference with σ and ω zero, resolve both mark rates locally. Then $(9/7)\log(A/B)=\sigma$ and
$$H(A,B)=B^{9/7} A^{-2/7}.$$
This is identically one for h matter and $e^\omega$ for g matter. With h matter all changes to ω at fixed h are still invisible, even with arbitrarily fine marks. The second model needs both rates and their independently supplied logarithmic sensitivities. If both exponents were one, the apparatus could read only $\omega+\sigma$.

## What is actually measured

Use a supported straight path of unknown h length L, nine equally spaced stations and a simultaneous central slice. At each station take clock marks integrated separately over two halves of a centered h time window of total span T. Read the open interval count of that whole window at station zero. The same station takes a second count between the launch and return of an ideal light echo to the last station reflected at the central slice. With instantaneous reflection this second window has span 2L and contains the first. Its outer shell adds an independent Poisson count. Each count has mean n times the fourth power of the h span. This construction uses **overlapping diamonds**, with the time and length marks crossing at every station. Equal halves, the rest frame, straight guide, station spacing fractions, common slice and photon law are provided by the apparatus. A hierarchy of null paths could define fractions in flat h, but no autonomous construction or free synchronization is assumed.

Take a reference and a trial, with independent T,L. The reader receives counts and rounded half-clock marks. The two integrated rod records on the central slice remain hidden until after the prediction. Fixed calibration gains cancel separately for each clock and each rod across the two blocks. The decoder has no field, duration, length, rate, intensity or class label. These are reconstructed observables of completed records. They do not forecast an arbitrary future change.

For each material divide both half marks by its homogeneous reference half mark. With $u=2t/T$ and a log-affine rate $e^{a+bu}$, the two results satisfy
$$ z_\pm=(T/T_0)e^a F(\pm b),\quad F(x)=(e^x-1)/x,\quad F(0)=1 .$$
Thus $b=\log(z_+/z_-)$ and $a'=\log(z_+/F(b))=a+\log(T/T_0)$. Use the linear combination $(9B-2A)/7$ **on logarithms** for both intercepts and slopes. Call the resulting quantities $a_H',b_H$. The estimate of the elapsed-time ratio at station zero is $e^{a_H'} e^{-b_H}F(2b_H)$. This duration reading needs no echo or meter.

For the spatial transfer, take fourth roots of trial/reference count ratios in the clock and echo diamonds. These estimate the h ratios $r_T=T/T_0$ and $r_L=L/L_0$. For each of the three sets of log intercepts $a_i'$ form
$$
 \frac{r_L}{r_T}\,\frac18\sum_{i=0}^7 e^{a_i'} F(a_{i+1}'-a_i').
$$
Use the H intercepts to estimate the simultaneous proper length ratio. Use A and B separately to predict the two **independent rod populations** divided by their respective reference counts. The integral is exact for piecewise affine spatial log rates. This second reading uses order volumes, the optical path and temporal marks. Validation uses spacelike marks. Neither SI units nor a law for making rulers is inferred. The detector reports integrated phase with cycle counts, not a phase modulo one turn. Supports must control motion and strain under changing masses. Their stress, energy supply, loading and signal capture are additional requirements. Large gradients are synthetic stress tests in an assumed local, adiabatic limit.

## A profile invisible even to the rods

In general an integrated pair of rates satisfies
$$ H\left(\int A,\int B\right)\le\int H(A,B) .$$
Indeed $B=A^{2/9}H^{7/9}$ and Hölder gives the inequality, with equality for a constant A/H ratio. The integrals run over the same h measure. Thus a two-material cell can supply a lower bound in the assumed coupling frame even without a profile model. The full deconvolution above adds a spatial and temporal interpolation assumption.

On each half-clock segment or spatial cell let z run from zero to one and set
$$ f(z)=[5\cos(2\pi z)-8\cos(4\pi z)+3\cos(6\pi z)]/7.$$
It has zero mean and unit mean square. Its first two derivatives and its value vanish at both ends. Tile the temporal bump across both halves, zero outside, and tile the spatial bump across the eight cells. Extend across the other coordinates. Use either perturbation or their sum, called P. Replace A by $A+.12P$ and B by $B-.12P$. Both stay positive under the frozen ranges. On every tagged clock the spatial perturbation vanishes. At the rod slice the temporal perturbation vanishes. Every segment integral and every sampled vertex rate stays identical. Since h is fixed, identical order samples can be used point for point. These are equalities before quantization.

Define new g-model fields by the two local logarithmic inverses above. They generally change the elapsed duration and spatial length independently. Around constant unit rates the fractional increase of integrated H for amplitude ε is $(36/49)\epsilon^2+O(\epsilon^3)$. Thus the roughly one percent effects below are finite-amplitude tests. A new sample reading a **half** of one segment still integrates the bump to zero. A first-quarter reading breaks this specific ambiguity, with at least 3.33% departure for A. Replacing f(z) with f(4z) defeats the quarter readings as well. The counterexample assumes free profiles. A scalar equation, bandwidth limit, independent energy-density reading or extra local comparisons could disallow them.

## Scores

Each history uses 2048 synthetic draws. Success means relative error at most .001. The source generates latent profiles and integrates them with Gaussian quadrature. The reader uses analytic logarithmic means. The two extra profiles and their sum were checked with 40 and 72 nodes, absolute changes below 10⁻¹⁰ in the logged comparison. The [plan](marksplan.md) specifies support ranges, seed, and blinded inputs. Gains multiply integrated marks, which are rounded at step 2⁻²⁴ in unsigned 32-bit storage. The high budget is 10⁸ expected events per unit h span to the fourth, with typical echo counts much larger. Only compressed sufficient statistics were simulated.

|History|Time|Length|Rod A|Rod B|Both rods and both metric readings|
|---|---:|---:|---:|---:|---:|
|h, n=100|2048|45|45|45|45|
|g, n=100|2048|41|41|41|41|
|h, high|2048|2048|2048|2048|2048|
|g, high|2048|2048|2048|2048|2048|
|g with hidden time variation|0|2048|2048|2048|0|
|g with hidden spatial variation|2048|0|2048|2048|0|
|g with both|0|0|2048|2048|0|
|g with extra return delay .02L|2048|0|0|0|0|

The [log](marks.log) reports simultaneous 95% exact binomial intervals for joint successes with a conservative Bonferroni allocation over 64 primary scores. All-pass lower endpoint .99618, zero-pass upper .00382. Trials share draws across rivals. No independence across histories is needed. At high budget counts alone recover every h ratio and miss every g target in the selected smooth distribution. A 2% clock-to-count excess separates the two smooth data classes here because the g trial's ω intercept was chosen above .04. A null ω would restore the tie. Median errors for hidden time and hidden space are about −.985% and −.981%. The unmodeled delay defeats both rod forecasts, unlike the interior-profile rival.

An exploratory follow-up applied both disturbances directly to the **h-generated data** and inverted them into a g model, without changing any observed records. The same reader missed both new g targets on all 2048 draws. This is a rival with two adjustable fields and a different coupling, not an ambiguity in h once minimal h coupling is imposed. In the extension the initial quarter-integral assertion referenced an unqualified pi. Replacing it with the NumPy constant completed the test, leaving the original scores unchanged. All these records remain compatible with fundamental metric evolution.

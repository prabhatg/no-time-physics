# From one conversion to two

[Public design](protocol.md) · [Finite evolution](pump.py) · [Output](pump.log) · [Joint probabilities](joint.dat) · [Independent interval calculation](confirm.md) · [Competing apparatus](attack.md)

## One generating function, several observations

Replace the scalar pair of the earlier return study with distinguishable positive and negative **fermion** species. Keep four resolved recoil paths, masses and the earlier leading soft law. This is a new hypothesis. Take a resonant neutral pump with initial occupation n and interaction $g(t)(cJ^\dagger+c^\dagger J)$, with $J^\dagger=\sum A_{ij}a_i^\dagger b_j^\dagger$. Supply pulse area, masses and calibrated A with unit squared norm. Total momentum, charge and bare energy are conserved on the matched paths. Switching and supports remain external. Take an initially empty daughter sector with no intervening records. Neither the initial Fock state nor the spin selection follows from the order.

For squared Schmidt coefficients w, the pair creators in the diagonal basis commute at distinct sites and square to zero locally. A subset of n occupied modes is reached in n! equal-amplitude orderings. Consequently
$$
 \|(J^\dagger)^n|0\rangle\|^2=(n!)^2[z^n]\det(I+z A A^\dagger).
$$
This is familiar constituent blocking, see [Tichy, Bouvrie and Mølmer](https://doi.org/10.1103/PhysRevA.86.042317). For mode-diagonal additive marks $O_j$ replace $w_j$ by $w_j e^{t O_j}$. At fixed n the first derivative of the log coefficient gives the conditional total mark in the weak limit. The second gives its variance. This has the form of a canonical ensemble with dimensionless level costs $-\log w_j$. No bath temperature or thermodynamic arrow follows.

Use matched modes on each path i, with d equal internal weights $w_{ir}=p_i/d$. This alignment is essential. A general one-body observable needs the Schmidt vectors too. Relative to the square of the single conversion probability the weak double probability is $D=1-\sum p_i^2/d$. Divide the weighted subset mark by two to obtain the reading per pair,
$$
 O_{(2)}={d\langle O\rangle_p-\sum p_i^2 O_i\over d-\sum p_i^2},
 \qquad O_{(2)}-\langle O\rangle_p
 =-{\operatorname{Cov}_p(p_i,O_i)\over d-\sum p_i^2}.
$$
The denominator must be positive. A large positive mark on a frequent path can turn negative in the average once double occupancy is forbidden. An ideal linear pump into elementary bosonic pair modes has D=1 and independent path draws. It keeps the original mean.

## What changes sign?

Use energy 2 and the positive L going along x or y. Let E and $2-E$ be the energies and k the magnitude of each momentum. With fixed observer along z the two reduced impulses are $j=k(1/E+1/(2-E))$ along the selected axis and $H=\pm k j$ for x and y respectively. Thus the signed stress per pair is $R\Delta h_+/(2G)$ in the [previous convention](../LAW-0359/soft.md). A neutral source at rest adds no transverse term. Stable, measured directions, leading soft order and negligible transverse support stress are essential. Reversing the plus convention changes both signs together. It leaves the reversal invariant.

|Path|Supplied p|H|Double share, one label|Double share, three labels|
|---|---:|---:|---:|---:|
|LL x|.50|1.991382|.396975|.475341|
|LL y|.25|−1.991382|.297706|.261418|
|LH x|.01|.866989|.015714|.011368|
|LH y|.24|−.866989|.289605|.251873|

The design deliberately puts weight on LL x and LH y. In the weak one-label numerator the LL coefficient falls from .25 to .0625 while the LH coefficient goes from −.23 to −.1725. This explains the reversal without fitting a sign. For three equal labels the LL contribution survives. A prescribed internal singlet $\sum_r |r\bar r\rangle/\sqrt3$ has this Schmidt spectrum. Three atomic labels do too. A final color singlet with real confinement, radiation and hadronization has no established mapping to this detector.

**Finite area .08.** Exponentiate the resonant Hamiltonian on all allowed subsets with the pump matrix element $\sqrt{n-|S|}$ and project once at the end. The [independent evaluator](confirm.md) uses an even-power recurrence and a rigorous tail bound. The reduced impulse, energy and signed mark are means per converted pair conditioned on full conversion. The final column is the fraction of mixed masses.

|Input and selected output|Probability per attempt|D at finite area|Repeat fraction|Electric x, y|H|Positive energy|Mixed|
|---|---:|---:|---:|---|---:|---:|---:|
|One to one|.00638636|—|—|1.01215, .84217|+.298438|.90243|.25000|
|Two to two, d=1|.000025706|.630261|0|.81471, 1.00833|−.039778|.88085|.30532|
|Two to two, d=3|.000035762|.876827|.281553|.96489, .88194|+.217488|.89727|.26324|
|Two to two, ideal independent|.000040786|1|.370200|1.01215, .84217|+.298438|.90243|.25000|

The one-label mean pump energy loss per preparation is .0255253 including partial conversions. Its conditional unordered double-record entropy is 1.19157 nats versus 1.69184 for three labels. No discarded record is counted as a successful preparation. The energy check is on bare resonant states, without recoil losses through weak radiation.

**Passes and failures.** At .04 and .08 the .005 tolerances hold for the ratios and all shares. At .4 the one-label ratio .641521 misses .6298 and three labels miss too. At 1.2 even the shares miss. Rephasing the fixed matched modes leaves probabilities unchanged. One available mode gives no double conversions and equal modes keep uniform shares. With the frozen ±.002 path errors and ±.01 extra stress error the [certified enclosures](confirm.md) are [.27700,.31988], [−.05962,−.02017] and [.19038,.24474] in the first three cases. They exclude zero under their different assumptions.

## Failure modes and the measurement to make first

* Classify same-path repeats, retaining path identity. Under independent identical ideal draws the repeat probability is .3702. With independent misclassification up to .02, zero repeats in ten doubles has worst-case size .01104 and power at least .81707 for one label. This assumes the nominal p. Even with ±.002 calibration the minimum repeat probability exceeds .368, retaining size below .012. One hundred accepted doubles cost about 3.89 million ideal attempts or 6.08 million at .8 efficiency per pair. Under the specified sign error budget, a one-sided bounded-mean test at the nominal value suffices with 26,796 independent accepted doubles, about 1.04 billion attempts. This assumes access to the bounded hard-track statistic. It supplies no strain detector sensitivity.
* At weak drive about 11.78% independently timed contamination among double records erases the one-label sign. A 20% preferential weighting by sign also reverses it at .08. Unknown splitting among labels defeats even the combined total suppression and total repeat test. The [matched rivals](confirm.md) give +.03775 and −.11423. A certified true repeat ceiling below .00997 suffices for a negative mean with the specified errors. Simply dropping repeats can erase the very distinction being tested.
* [Missing stress](stress.md) occupies a sharp disk in the two gravitational polarizations at fixed unmeasured four-momentum Q. For $W=Q^0-Q_z>0$ the center is $(Q_x+iQ_y)^2/W$ and radius $(Q^2-(\sum m)^2)/W$ for the stated multi-particle class. Even .2 extra rest energy would overwhelm the nominal margin. A second line of sight distinguishes the earlier charged secondary but neutral radiation remains a rival.
* [64 settings](attack.md) give a stronger class test. The mean computational coincidence M and shared-factor controls R,C satisfy $M\le1.5(R+C)$ for positive mixtures of bilinear amplitudes of rank at most two. The two-by-two pair source gives $(.25,0,0)$ at unit scale. This requires a **different coherent preparation** from the four-path run. At scale .04 and .00025 offset budget a 10,000-start exploratory test has size ≤.04233 and power ≥.83059. A coherent rank-four analyzer or a nonlinear register can reproduce the response. Quantum mechanics already contains the fermionic mechanism.

## What remains of the previous return experiment?

The numbers above do not alter the [0359 return data](../LAW-0359/README.md). A symmetric nonnegative flux matrix already gives the three-deficit identity. The [block test](block.md) replaces each deficit by its mode rank times its uniformly averaged deficit. If X is partly hidden, subtract the measured trace from each incident block to X before taking the triangle ratio. If only intervals are known, positivity couples those intervals.

[Exact rational bisection](leakage.py) uses ranks (2,3,4,1) and symmetric edges PL, PM, PX, LM, LX, MX of .44,.36,.20,.25,.10,.15. Maximize and minimize the visible fraction PM/(PL+PM) over nonnegative edges with trace deficits bounded by rank. This is sharp for reciprocal flux, an outer bound for a fixed coherent unitary. The visible denominator is positive since even the three-trace triangle bounds PX by .985. The [log](leakage.log) rounds endpoints after 30 bisections.

|Access|Visible fraction|
|---|---:|
|Only P,L,M exact totals|0–.980646|
|Also the X total|.26–.71|
|Half of each X edge observed exactly with known efficiency|.45|
|Efficiency .48–.52 per edge, absolute trace readout errors .002, normalized total deficit errors .004|.42025–.47900|

The last case allows, for example, .002 trace-distance error of each uniform preparation plus .002 probability of thermal contamination on the deficit trials. The hidden readings require their own .002 trace-unit budget after rank weighting. An unrestricted bath or partial preparation has no such bound. In a different experiment, the delayed, randomized and bias-reversed echo with probability $e_A=x_A^2/m_A$ gives the original input conversion $x_A$ at known output rank $m_A$ even with other losses. It costs coherent access, independent analyzer preparation and two routed settings for a ratio. At large rank or unknown mode loss the inversion can be uninformative. A [finite matched drive](load.md) and [phase and ruler calibration](aperture.md) test separate operational requirements. No end-to-end device satisfying all of them has been exhibited.

### One extra setting if X can be driven

The [follow-up on #760](https://github.com/prabhatg/no-time-physics/pull/760#issuecomment-7892690128) proposes a better measurement when possible. Illuminate X uniformly, measure its three resolved outputs at the matched spectrum with reversed bias, and multiply by the rank of X. Transposition gives all three hidden traces at once. Subtract them from the incident trace deficits and invert the triangle under reciprocal **visible** transfer. With nonreciprocal visible transfer, the reverse experiment still measures hidden traces but the triangle formula needs symmetrization or another directional measurement. In [128 fresh trials](reverse.log) the reverse hidden traces agree for general unitaries and the reciprocal visible inversion agrees within 1e−12. Replacing uniform X by its first column alone gives median maximum hidden trace error .225. In the exact [five-mode counterexample](reverse.py), the accessible X mode always reflects. The unseen mode swaps with M or L. Identical elastic traces and identical partial reverse measurements allow branches zero and one.

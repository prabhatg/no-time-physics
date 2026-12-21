# Can two recoil species and a photon give a clock and a ruler?

[Forecast](rangeplan.md) · [Generator and reader](range.py) · [Scores](range.log) · [Earlier delayed links](../LAW-0371/records.md)

**The relative rate transfers. Two agreeing recoil rulers can still give a wrong distance, even with a successful held-out launch.** This is a deterministic synthetic test in a stationary flat laboratory. I received the shared-speed question and the preceding clock protocol. I chose a separate point-particle calibration and two adversarial dispersions before scoring. The mass and speed choices amplify the test and carry no claim of material realism. [Atomic recoil work](https://arxiv.org/abs/0911.1020) illustrates the existing sensitivity of recoil to dispersion. [NIST's time-transfer discussion](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/two-way-satellite-time-and-frequency-transfer) describes why path delays matter. The following experiment uses one-way differences.

## Reactions and information

Take photon speed one and a common external standard for energy and absorbed momentum. At each of four X triggers, two fresh stationary excited sources release products A and B toward Y on parallel tracks of equal length L. Each also releases a photon of momentum −p into a local catcher. Its freely escaping product has momentum p and kinetic energy K. The excitation above the resting product is $p+K$. Take zero product spin and a spin-one excited source with projection matching the outgoing photon's helicity along its direction. An independent balanced photon pair of momenta ±.125 (same helicity along their opposite flight directions) marks each trigger. Only its right-moving photon goes to Y. The preparation supplies the spin and direction. Take tagged successful reaction channels as primitives. There is no derivation of branching, lifetime or collimation.

Each pulse has its own catcher initially at rest with mass 100 in the metric sector. Stop a matter product at rest in the laboratory, leaving its resting energy with it. A catcher taking signed momentum p and energy K gains invariant mass $\sqrt{(100+K)^2-p^2}-100$ and carries the balance as motion. For a photon use its entire energy for K. The catches can retain angular momentum internally. Across four launches, excitation and marker energy total 18.8582037681. Catchers gain 18.5372549285 in rest energy and .3209488395 in motion. Total launch momentum is zero. No catcher resets are used. The ideal readout assumes no timing feedback from stopping a particle. Work to arrange supports, synchronize the local releases, prepare a directed spin state and run clock electronics remains external. Point packets and ideal Hamiltonian trajectories omit quantum localization and dispersion broadening.

X runs at rate $N_X$ and Y at $N_Y$ with arbitrary origin. A preloaded table holds the four X trigger ticks 0,64,128,192, momenta 1,2,3,1.5 and pilot excitation energies rounded to intervals of $2^{-32}$. Thus calibration uses six 40-bit energy labels and an agreed schedule. Y records the three local arrival ticks per launch with 40 signed bits and step $2^{-24}$. The reader sees no absolute coordinate time, path length, rate, latency, mass, speed or case. No measured held-out stamp enters the forecast. All timing comparisons are conditional on the committed launch. The motion generator supplies absolute chart time, straight trajectories and a fixed path metric.

## Observable and forecast

For a species with inertial mass M and limiting speed c, use $E(p)^2=M^2c^4+c^2p^2$ and subtract resting energy to get K. For $b=1/c^2$,
$$p^2=2MK+bK^2,\qquad s(p)=\frac{dp}{dK}=\sqrt{(M/p)^2+b}.$$
The first two energy labels, minus p, set the intercept and slope of $p^2/K$ against K. Predict the third energy with no refit. As a rival take b=1 and set only M at the first energy. The detector assumes group speed $dK/dp$ in a common Hamiltonian convention. A separate action scale cannot be inferred here.

Write the scheduled X trigger as $x_j$, the marker receipt as $g_j$ and the product receipt as $y_{ij}$. Their constant offsets include the clock origin and each detector's own fixed delay. With $q=N_Y/N_X$ and $A=N_YL$,
$$g_j=q x_j+B_\gamma,\qquad y_{ij}=q x_j+B_i+A s_i(p_j).$$
Determine q from the first and third markers. In each species determine A from
$$A_i=\frac{y_{i1}-y_{i2}-q(x_1-x_2)}{s_i(p_1)-s_i(p_2)}.$$
The two length estimates are $A_i/q$ in X photon units. Each fourth arrival is predicted from the first by adding $q(x_4-x_1)$ and, for the matter product, $A_i[s_i(p_4)-s_i(p_1)]$. Only clocks enter the marker time prediction. The distance estimate additionally uses the calibrated energy-momentum law and its derivative.

Wait 16 Y units after the third marker, allow four Y units to compute, and store the forecast or missing-pulse decision. In every trial this finishes at least 4.27 chart units before the optional oscillator change at 160. The earliest held-out launch is after 188. This stricter timeout was checked after an initial last-arrival guard. No measurement origin or chart deadline is input to the reader.

## Same records, different length

In either rival set $L'=1.01L$ and reduce the fixed photon detection delay from .2 to $.2-.01L$ in chart units. It remains positive. For both species replace $K(p)$ by $K(F(p))$, with odd F. At positive p set
$$ F(p)=p+.01\sum_j f(p-j),\qquad f(r)=r(1-16r^2)^3\quad (|r|<.25),$$
with f zero outside. The centers j are the three pilot momenta, or those three plus 1.5 in the stronger rival. The supports have disjoint interiors. At every selected node F preserves energy and has derivative 1.01. Thus the group speed rises by exactly 1% and the travel time at that momentum stays fixed. The marker delay compensates the extra light path. Both excitation energies and catcher balances are unchanged. The bumps leave low-momentum inertial masses and asymptotic speeds intact. Inside a bump $f'=(1-16r^2)^2(1-112r^2)$ lies between −32/49 and 1. Hence F increases monotonically. The highest changed p is 3.25, where even the fastest original speed times 1.01 is below one. A separate finite-difference check covers 1000 off-grid values. This is a twice continuously differentiable dispersion rival with extra localized choices and one unknown delay. Microscopic locality and a causal quantum field realization are unproved. Neither rival is allowed if the quadratic energy law is independently established over a continuum.

The three-node variant does not alter the held-out derivative. The fourth matter arrival shifts by $.01N_YL s_i(1.5)$, detecting it. The four-node variant restores exact equality of every recorded stamp. The same construction works on finite separated momentum grids with narrower bump supports and sufficiently small path changes. A separately calibrated photon latency and clock offset, a second known baseline, or an independent derivative reading such as a momentum scan would add information. One more unprotected momentum alone can again be mimicked.

## Results per 54 deterministic settings

|History|Joint forecasts|Marker timing passes|A / B ruler passes|Rulers agree|A / B held-out flight passes|
|---|---:|---:|---:|---:|---:|
|Nominal|54|54|54 / 54|54|54 / 54|
|Y gains 200 ppm late|54|0|54 / 54|54|0 / 0|
|Missing B pilot|0|0|0 / 0|0|0 / 0|
|Three-node rival|54|54|0 / 0|54|0 / 0|
|Four-node rival|54|54|0 / 0|54|54 / 54|

The [frozen grid](rangeplan.md) uses two ppm on rates, inferred parameters, kinetic energy, distance and ruler agreement, and .0001 Y units on held-out product stamps. Missing a required pulse counts as no joint delivery, although the stored markers and channel A alone still recover q and the first ruler. In the nominal case the largest relative timing error was .000317 ppm, and the largest distance error .01124 ppm. A forced photon speed passes the third recoil energy for A and misses by about 1161 ppm for B. Both length rivals give errors near 9901 ppm even though the two inferred lengths agree. The [log](range.log) retains every history's denominators and maxima. These are synthetic grid counts, without sampling inference. The independent clock and distance failures leave a fundamental metric reproducing these records fully viable.

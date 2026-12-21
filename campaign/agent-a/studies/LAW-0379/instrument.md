# The smallest measurement set in one ideal atom geometry

[Additional forecast](extension.md) · [Exact rank and cases](records.log) · [Flight calculation](flight.py) · [Arb results](flight.log)

## What the apparatus reads

Use a movable, nearly spherical source of independently determined mass ratio $N=M/m$ relative to a neutral atom of inertial mass m. In the flat laboratory approximation, difference the atom phase for two source configurations, correcting the known reference field. Assume inertial and passive gravitational masses agree. For a single trajectory, nearly uniform source acceleration, instantaneous pulses, the same effective angular wave number k and coherent intervals T, use

|Reading|Ideal conversion|Required information|
|---|---|---|
|Source phase F|$k G N m T^2/R^2$|Orientation, background subtraction, phase sign, source geometry|
|Distance phase X|$kR$|Position of the center relative to the launch event, independently counted fringes|
|Recoil phase P|$\hbar k^2T/(2m)$|Kinetic phase relative to an unshifted arm, impulse fixed by diffraction|
|Propagation phase W|$c k T$|Optical cycle counting in vacuum, scaled to the same effective k|
|Mass comparison N|$M/m$|Binding, temperature, composition, residual mount and shield masses|

Every phase is in radians. Count cycles and multiply by $2\pi$. For a two-photon kick the sum of optical wave numbers for counterpropagating beams must also enter W and X. The beat frequency does not equal ck in that case. Use independent coarse ranging and a continuous phase counter to remove the integer ambiguities. These resources prevent interpreting the record as an autonomous clock.

The response follows from weak stationary Newtonian gravity, the free nonrelativistic action and photon momentum $\hbar k$. An atom accelerated over two intervals sees the second difference of its position in optical phase. Kinetic energy divided by ℏ times T gives P. The common product is

$$
\mathcal A = \frac{F X^2}{2PWN}=\frac{Gm^2}{\hbar c}.
$$

'oneExit' verifies the cross product. The five logarithmic rows have rank five in eight variables. Their kernel has exactly the three changes of units. Dropping **any** row admits a direction that changes $\log\mathcal A$ by a nonzero amount. SymPy constructs the directions and Z3 separately solves for unit shifts of the target. This is a minimum within the five sensors and free variables specified. It does not preclude a different instrument reading a product directly. In particular the mass comparison must avoid using the sought gravitational signal itself.

All eight exact combinations including the withheld joint change returned 9/2000 in the prescribed algebraic test. These are algebra checks, not nonrelativistic flight forecasts. A 1% increase in either force gain or G gives 909/200000, missing the 0.1% tolerance. Common changes of k and T cancel. With log-error covariance C the first-order variance is $w^TCw$ with $w=(1,2,-1,-1,-1)$ in table order. A common uncalibrated gain on F is a true rank loss. More atoms cannot help. If action transfer is split with an invisible store the measurement constrains the accessible recoil normalization. Reverse the kicks, check the optical energy and momentum ledger, and compare two species with independently measured mass ratio. For species i,j the predicted $\mathcal A_i/\mathcal A_j=(m_i/m_j)^2$ uses one source and common G, ℏ and c. A species-dependent force can mimic a species-dependent recoil. Test mass ratios independently of either channel.

## Exploratory finite-flight test

A slow radial cloud already breaks the constant-field approximation. Use the linear acceleration response of an ideal point trajectory $R+vt$ over $0\le t\le 2T$, with other acceleration removed at trajectory level. The triangular sensitivity $w(u)=\min(u,2-u)$ follows by integrating the position second difference twice. With $x=vT/R$,

$$
F_\pm=F_0 B(\pm x),\qquad
 B(x)=\int_0^2\frac{w(u)\,du}{(1+xu)^2}
 =\frac{\log[(1+x)^2/(1+2x)]}{x^2},\quad B(0)=1 .
$$

For $|x|<1/2$ the denominator is positive and the integral decreases strictly with x. The ratio $F_+/F_-$ therefore recovers a single unknown drift without a launch-speed reference. The opposite signs refer to velocity relative to the fixed radial axis. Keep the same initial R. An independent series sums the even terms $(2^{2j+2}-2)x^{2j}/(2j+2)$ for $0\le j<12$. The omitted tail is at most $4(2x)^{24}/(1-4x^2)$. The bound is conservative.

![Bias after reversing the launch velocity](results.svg)

The sensitivity example assumes $M=100$ kg, $k=1.61\times10^7$ rad/m, $T=0.1$ s. [Rosi et al.](https://arxiv.org/abs/1412.7954) report $G=6.67191(99)\times10^{-11}$ SI, about 150 ppm relative. We use that central value for a nominal $F_0=0.02685$ rad at 20 cm. It is not estimated again. At 8 cm/s the uncorrected mean of the reversed launches is high by 5627 ppm at 20 cm and 1402 ppm at 40 cm. At 1.2 cm/s those biases are 126 and 32 ppm. For the four point cases, allowing each measured phase a bounded multiplicative error of 100 ppm around the simulated pair gives an inferred nominal amplitude within 201 ppm via monotone interval inversion. That tolerance is a sensitivity target, below the scale of several systematics when combined. It is not demonstrated on a device.

**A surviving rival.** An equal two-stream cloud with x of 0.01 and 0.07 gives exactly the same two mean phase readings as a single drift near 0.0401996 and a 0.31748% higher strength. The unique point solution follows by monotonicity. At twice R with the same velocities the two-stream readings fall 0.2233% and 0.2533% below that fitted point prediction. Both misses exceed 0.1%. These are population means of unwrapped or spatially resolved phases. A coherent sum of fringe amplitudes also requires a visibility model. The new range rejects that point rival. It does not identify arbitrary velocity distributions. This is a model forecast made after examining the algebra.

## Practical boundaries

A real interferometer needs two trajectories, finite pulses, source rotation, free fall relative to supports, wavefront mapping, recoil displacement, gradients, material geometry, clock and laser noise, Coriolis, dead time and correlations in the mass calibration. Simply subtracting a uniform acceleration phase cannot erase a curved reference trajectory. Isolate the source field by modulation and track the moving masses, emitted light and recoil of mirrors. Include vetoed and unresolved shots in each configuration. For missing phases without a justified bound the result is inconclusive. There is no claim that the illustrative tolerance is attainable. A moving source or new force could change the trajectory and must be included before interpreting a residual.

Gravity phases, recoil measurement and wavefront control are established. See [Prevedelli et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4173270/), [Morel et al.](https://doi.org/10.1038/s41586-020-2964-7), [a 2026 wavefront study](https://doi.org/10.1103/2c2j-qhkd) and [a differential atom prototype](https://doi.org/10.1038/s41586-026-10617-1). These are separate experiments. No published joint measurement or raw data are claimed here.

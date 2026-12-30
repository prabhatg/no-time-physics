# How much history can hide behind the same inertia?

Exploratory work after the [decision record](gate.md). The main energy failure is unchanged. Here the challenge is to preserve ordinary inertial mass and the low-frequency loss while changing a measurable clock or distance.

## 1. What can be inferred without assuming an exponential?

Use a causal average $Y=wU+\int_0^\infty k(a)U(s-a)\,da$ with $w+\int k=1$. The [independent derivation](math-audit.md) gives the precise hypotheses. In the parallel emission model, requiring nonnegative emitted power on every smooth history forces the lag density to be nonincreasing. A box of width L is the uniform distribution of lag from zero through L. Any such density is a positive mixture of boxes, with weights $\nu(dL)=-L\,dk(L)$ and w at L=0.

Write $\bar a=\int a k(a)da$, $\operatorname{sinc}x=\sin(x)/x$. On circular motion the equivalent loss time is

$$
D(b)=\frac{P_{\rm out}}{mc^2p^2 b^2}=\frac{S(b)}{b}
=\int \frac{L}{2}\operatorname{sinc}^2(bL/2)\,\nu(dL).
$$

At zero frequency $D(0)=\bar a$. For a monochromatic test with $bL\le1$ the suppression is at most $1-\operatorname{sinc}^2(1/2)$. Thus a **microscopic distribution** of such box widths cannot hide a mean of $T_C$ in the tested bands. Taking the Project 8 inferred loss plus three quoted errors and the vacuum mapping, at most .5262% of that proposed mean can come from widths below 6.04 ps. Using the conditional tune tolerance and uniform LEP bending gives .5295% below 56.7 ps. These are fractions of the **first moment**, not fractions of mass or of events. They are conditional sensitivity calculations. The LEP figure uses a single ideal drive frequency. The exact nonuniform ring bound in the [ring audit](ring-audit.md) applies to the frozen exponential.

If all dissipation is ordinary electromagnetism, the long-wavelength Larmor law itself fixes the weak-drive mean to $2\alpha T_C/3$. Hiding a larger mean would require another low-frequency outlet, modified radiation physics or failure of the assumed response. The [kernel calculations](kernels.log) do not grant a new fit to the photon spectrum.

**A frequency integral.** Each nonzero box integrates to $\pi/2$ in D over positive b. By positivity one can integrate the mixture in either order, hence

$$
\frac{2}{\pi}\int_0^\infty D(b)\,db=1-w .
$$

This is a sum rule for the inertial fraction with genuinely delayed response under the model. It is the sine-transform integral in this normalization. A finite band gives only a lower bound. The rule needs absolutely calibrated loss, actual acceleration, the same passive kernel for all drives and no hidden direction dependence. It is not legitimate to integrate a classical formula through the quantum regime as if it were data. [Numerical integral](kernels.py) tests three examples after mapping the half-line to a finite angle.

## 2. Equal calibration, different clocks

Set $q=2\alpha/3$.

| Construction | Leading electromagnetic loss for charge e | Clock excess at small $bT_C$ divided by $p^2(bT_C)^2$ |
|---|---|---:|
| All momentum stored with short exponential $qT_C$ | Same | $q^2$ |
| Fraction q stored with $T_C$, remainder instantaneous | Same | q |
| Ordinary radiation plus an ideal metric clock | Same | 0 |

The first two clock effects differ by a factor of about 205.55 despite the same coasting mass and leading loss. The absolute effects are tiny. At the electron track's frequency both are well beyond a direct clock test here. The hypotheses use additional readout and emission assumptions. A finite accelerated device of conventional construction can also have structure-dependent delays.

**A counterexample to inferring the mean from two powers.** Mix a short exponential of time $qT_C$ and a long exponential of time $T_\ell=1$ μs. Give the latter weight

$$
\epsilon=\frac{(1-q)T_C}{T_\ell-qT_C}=1.28182224\times10^{-15}
$$

for the electron. The mean is exactly $T_C$. In the two ideal circular comparisons, the power relative to ordinary radiation is 1.000000007 and 1.000000657. At $b=10^5$ rad/s it is about 203.53. This is a deliberately engineered counterexample with a new scale. The example matches high-frequency **reference** power to high precision. It does not reproduce waveguide details, explain the charge coefficient, pass a low-frequency radiation test or solve angular-momentum balance. It illustrates why two bands cannot determine the whole record. A box tuned to one exact revolution has zero steady loss but also zero radial inertia if it carries all the weight.

## 3. An experiment using the same turns and the same endpoints

A sharp excursion from $U_0$ to $U_1$ for duration L and back provides a first discriminator. With $A=U_0\cdot U_1-1$ and complete recovery, the [pulse proof](math-audit.md) gives

$$
\frac{d}{dL}(\Delta\sigma-\Delta s)+H=2A(1-w).
$$

This does not require a kernel fit. Here H sums emitted energy in instantaneous rest frames. Real switches take time. Measuring only lab heat when speeds vary would use the wrong weight.

**A finite experiment in the model.** Compare two material histories initially and finally at rest with the same four directed rapidity dwells $(+.1,-.1,+.1,-.1)$ and the same five linear rapidity ramps. Let L be the dwell scale.

| History | Dwell lengths in units of L | Each ramp |
|---|---|---|
| A | 1, 1, 1, 1 | .05 L |
| B | .5, 1, 1.5, 1 | .05 L |

Both histories have identical integrated lab time, endpoint, geometric proper time, velocity histogram and acceleration profiles up to translations of the ramps. Every local additive function of instantaneous rapidity and acceleration integrates equally. Translations of a pulse can still change phases from external fields, supports, rare emissions and detector timing. The measured difference must retain these controls.

For the long component use the dimensionless scale $k=L/T_\ell$. Complete recovery at rest is included. If electron phase obeys $d\phi=d\sigma/T_C$ in our positive convention, the extra A minus B phase is $\epsilon T_\ell(H_A-H_B)/T_C$. Residual cross terms from the fast exponential are suppressed by the shortest dwell divided by its time in the exponential, negligible here. Free initial and final rest portions can be made common.

| k | Predicted phase difference in mrad |
|---:|---:|
| .5 | −.13283 |
| 1 | −.00252 |
| 2 | +1.14117 |
| 5 | +.97974 |

A crossing occurs near **1.00308**. Changing the ramp changes the answer, including the sign at k=1 for abrupt pulses. [Echo calculation](echo.py) integrates both null components exactly for each ramp with a separate midpoint refinement up to 800 substeps. [Results](echo.log) verify the sign and numerical convergence. This is a signed **relative phase**, without any claim that a lab can directly count an electron's rest oscillations.

**Laboratory obstacles and controls.** For a microsecond tail and k=1, redistributing half a dwell displaces the electron by roughly 15 m relative to the start of a leg. A coherent experiment at this scale would be difficult. A preliminary test could scan the dissipative response of individual confined charges across a controlled frequency band with calibrated cavity impedance. A scaled programmable analogue could test the reconstruction algorithm but could not establish new physics.

For a coherent implementation reverse both rapidities, swap physical paths, exchange schedules, change k, monitor support recoil, and retain every launch. With an ideal balanced final analyzer and controllable bias ψ the conditional probability of the plus port among registered particles is $[1+V\cos(\psi+\delta\phi)]/2$. At quadrature an ideal known reference and unit visibility need roughly $25/(.001141)^2$ or 19.2 million independent detected trials for five nominal shot-noise errors at k=2. Comparing two equally noisy independent port estimates increases the total requirement by a factor of four. This estimate omits drift, search and efficiency penalties. For preparation count n and path-independent efficiency η the expected counts are $n\eta P_+$, $n\eta(1-P_+)$ and $n(1-\eta)$ missing. Flag retries and ambiguous events separately. Path-dependent loss invalidates the simple conditioning.

A closed path must also erase any remaining distinguishability of the internal and radiated records. A deterministic phase prediction alone does not establish visibility. A timed dispersive medium carrying the same record, ordinary electromagnetic retarded fields and model-dependent acceleration phases are rivals. The direct test compares signed clock phase, energy and independent distance or force, all on the same drive. No existing observation of the crossing was identified.

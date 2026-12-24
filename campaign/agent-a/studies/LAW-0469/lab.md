# A laboratory test with a fixed deadline

**Target.** Look for a minimum in the activation exponent at an intermediate noise level and an independent frequency signature. A rapidly equilibrating single well, a constant barrier with increasing noise and generic bistability are the controls. There is no claim that a circuit or gas is dark matter.

## Build and calibrate

Use a programmable noisy nonlinear resonator or a feedback-controlled electronic integrator. Start with a single overdamped coordinate a in $V=\lambda a^2/2-ba^4$ and stop at the first exit. A stable outer potential may take over beyond the stop. Calibrate the small-amplitude restoring force, mobility, noise spectrum and cubic force on separate trials. Make $\lambda=\lambda_0(1+x^2/3)$ and noise variance per unit time proportional to x using independent calibrated channels. The reservoir setting x is the ratio $T/T_*$. The first stage deliberately realizes the mathematical model. It tests finite-time predictions and electronics, not the origin of the thermal shift.

For a stronger second stage, use coupled charged and neutral oscillator arrays with the cold interactions from LAW-0467. Let the bath couple to both. Do **not** program the hot stiffness or the activation curve in this stage. Measure the response curvature in weak independent ringdown or swept-susceptibility runs, correcting for damping and inertia. Independently measure the noise temperature from fluctuations, the barrier by constrained quasistatic work and b by nonlinear response. Set $T_*$ from the small-temperature curvature slope before collecting first-passage data. A shifted optimum with a nonquadratic variance challenges the bath assumption. A rate discrepancy with the predicted barrier challenges the dynamics. The coupled array may need a new calibration of its radial modes and is not assumed to reproduce a three-dimensional quantum field.

## Quantitative first-stage design

Choose a laboratory action-to-noise scale such that $X_*=5$, so switching is observable. The cosmological model used about 40. Define $y=a/\sqrt{\lambda/(4b)}$, measure time in local overdamped relaxation units, and start at zero. The dimensionless process has drift $-y+y^3$ and diffusion $1/(4X)$, with $X=5(3+x^2)^2/(16x)$. Stop at $|y|=\sqrt2$ after crossing the saddle at unity. The equivalent half-domain reflects at zero. If electronics saturate before the stop, record failure. The finite stopping boundary avoids any indefinite evolution on the unbounded quartic.

With $V_X(y)=X(2y^2-y^4)$ the mean exit time from zero is

$$
\tau=4X\int_0^{\sqrt2} e^{V_X(y)}dy\int_0^y e^{-V_X(z)}dz .
$$

Use the predicted central mean **362.34 local relaxation times** as the common normalized deadline. A relaxation time of 1 ms at the middle setting gives 0.362 s there. Rescale each deadline using its measured relaxation time. Do not estimate it from the test outcomes. [instrument.py](instrument.py) computes the deadline probabilities by exponentiating a reversible tridiagonal generator with an absorbing endpoint. Between 250 and 1,000 intervals the probabilities change by less than 0.00006. The calculation makes no exponential waiting-time approximation here.

|Noise setting x|Mean exit time|Chance of first exit before deadline|
|---:|---:|---:|
|0.55|1,176|26.4%|
|1.00|362|63.2%|
|1.80|2,050|16.1%|

Randomize **320 independent resets per setting**. Record the first arrival with a latched comparator, the sign, any later return and a timeout for every no-exit case. Repeat signs, reverse the sweep order, use dummy drive loads and verify noise bandwidth and the absence of residual seed correlations. Report lost records separately. Missing or clipped trials invalidate the fixed design unless conservative worst-case counting and the same calibration limits still pass.

Require the center fraction to exceed **both** outer fractions by more than 0.20. With systematic error at most 0.03 per contrast, every monotone null has at least one contrast at most 0.03. For n independent trials per group, Hoeffding bounds the chance of clearing it by $\exp[-n(0.20-0.03)^2]$. Under the model the smaller ideal gap is 0.36801. The chance of missing either comparison is bounded by $2\exp[-n(0.36801-0.03-0.20)^2]$. [Results](instrument.log) give size below 0.00010 and power above 99.54% conditional on the stated errors. This sample size uses the computed effect size and has not been tested on data.

For the frequency check, test the **curvature frequency** at the minimum of measured barrier over temperature. Target $2/\sqrt3$ times the cold value in the soft limit. Require combined absolute ratio error below 0.01 to distinguish the 1.156 and 1.120 reference predictions. A generic system with the same stiffness law also passes. The most discriminating observation would reproduce the stiffness and switching predictions in the second stage with no programmed temperature correction. Neither stage establishes a cosmological charge spectrum.

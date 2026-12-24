# Write, isolate, read

## A physical distinction between two preparation histories

Let $U$ denote the complex charged amplitude times radius. Evolve its two components and $z=rs$ under the action in [escape.md](escape.md). Add accelerations $-\gamma(\dot U-i\omega U)$ and $-\gamma\dot z$ with $\omega=\mathrm{Im}(U^\dagger\dot U)/(U^\dagger U)$ for the positive rotation convention. This projects out global rotation. Charge loss is exactly zero analytically. Heat is the time integral of $\gamma$ times the summed squared projected velocities including $4\pi h$. The projection uses a global controller, an added laboratory resource. It is not a proposed microscopic causal bath.

Start in A. Deposit the same work W as a velocity impulse in the first or sixth radial neutral eigenfunction. No neutral displacement is imposed. Use $\gamma=0.11$ for 400 dimensionless time units. Disconnect completely and sample 41 times over 120 more units. Read $O=\int s^2 d^3x/2$, the quantity conjugate to a neutral mass-squared perturbation. A uniform shift $\alpha$ changes the static mass by $\alpha O$ to first order. The sign of s is invisible to this probe.

|q|W|Heat, first vs sixth|Isolated O, first vs sixth|Mean rotation, first vs sixth|
|---:|---:|---:|---:|---:|
|3,000|30|58.505 vs 30.000|972–977 vs below 1|1.00178 vs 1.04186|
|10,000|1.2|463.65 vs 1.20|5,430–5,438 vs below 1|0.95309 vs 1.02750|

[write.py](write.py) and [write.log](write.log) use a 28-unit box and spacings 0.14 above and 0.20 for replication. All eight main deterministic runs passed the read cut of 500 with no missing runs. These correlated calculations are not independent trials of a probability. Absolute drift in q and in energy plus heat stayed below 0.003 at all reads. A reversed first pulse selected the opposite sign. Half the barrier at 3,000 failed to write. At 10,000 even four times the barrier failed with this drag. With zero damping at 3,000, no energy went missing. Pulse amplitudes were explored before selection. These are conditional demonstrations of writing after formation. Actual growth histories have yet to be generated.

## Which clock and ruler?

In natural units mass is $M=(v^2/\mu)E_q$. Transfer of one quantum costs $\mu\,dE/dq$ up to finite-charge corrections. At equal mass a weak charge-conserving link to a common reference allows comparison of two transfer frequencies. In a coherent semiclassical realization the relative angular speed is $\mu|\omega_A-\omega_B|/\hbar$. It takes $2\pi$ radians for a full cycle.

|q|A and B rotation frequencies|Beat period in $\hbar/\mu$|A and B half-density radii in $\hbar c/\mu$|
|---:|---:|---:|---:|
|2,153.8051|1.047075 and 1.021528|245.95|7.484 and 5.871|
|3,000|1.041872 and 1.001808|156.83|8.438 and 6.610|
|10,000|1.027505 and 0.953113|84.46|12.907 and 10.310|

The profiles give radii where $f^2$ falls to half its central value. The measurement requires a calibrated field probe or a scattering form factor. Changing gradient stiffness invalidates the conversion from frequency to radius. Neither radius follows from clock cycles alone.

An isolated charge eigenstate has no readable absolute phase. A phase reference introduces number uncertainty. For exact charge use addition or removal spectra instead. In a two-state model with mixing t the exact levels are $\bar E\pm\sqrt{(E_A-E_B)^2/4+|t|^2}$. At the crossing a locally constant nonzero t makes their slopes coincide. The predicted slope contrast refers to localized states observed before mixing. A resolvable splitting or fast equilibration could erase it. The crossing itself was already known and its mixing time is uncomputed.

## A conditional test in nature

The first check is power. For the [LAW-0467 contact model](../LAW-0467/contact.md), take all local dark matter in one branch at one q, 0.4 GeV/cm³, the prior fitted 3.163 TeV cutoff and the previous free-neutron and transparent-target approximations. A perfect counter with no background has $P(N\ge1)=1-\exp(-R t)$. Even a rate of $10^{-12}$ per exposure unit would give less than $10^{-9}$ probability over 1,000 units. One unit is 22.5 kilotons of water for one year. This is a sensitivity study after seeing the model, with no event selection or data fit.

|q|A strength|B strength|B/A at equal incident number flux|A and B events per exposure at fixed mass density|Exposure units for 99% power|
|---:|---:|---:|---:|---:|---:|
|2,153.8051|18.45|89.21|4.83|9.39 and 45.38 × $10^{-15}$|$4.19\times10^{14}$|
|3,000|26.49|174.43|6.59|9.75 and 64.78 × $10^{-15}$|$2.32\times10^{14}$|
|10,000|95.56|985.14|10.31|10.78 and 116.31 × $10^{-15}$|$1.03\times10^{14}$|

[Power calculation](power.log) uses a one-sided Poisson test with A as null and size at most 1%. Among integer expected B counts the first successful designs require 19, 15 and 12 with triggers at 10, 7 and 5 respectively. Uncertain flux, coupling or charge distribution can mimic a change of interior even with unlimited count statistics. [SNO+](https://arxiv.org/abs/2205.06400) used oxygen de-excitation photons to constrain invisible neutron decay to a partial lifetime above $9.0\times10^{29}$ years at 90% credibility. This illustrates the relevant signature. The maximum proxy rate divided by $6.022\times10^{33}$ target neutrons is about $2\times10^{-47}$ per neutron year. Nuclear response and acceptance are missing. A [pion search](https://arxiv.org/abs/2511.18722) assumes a different final state. No existing discrimination is claimed.

### How to reproduce the strength

Use the same operator proportional to $X^2 S$ removing two charge units with the incoming neutron. The convention for annihilation is $X\propto e^{-i\omega t}$ with the same positive charge magnitude. Set $W_n=m_n/\mu+2\omega$ and $m_n/\mu=2.4$. The observable is inclusive over the localized ordered pair of signs and **one linearized quantum** in any kinematically open mode, plus the coherent channel. This is a Gaussian approximation. It omits multiparticle channels, vacuum corrections to the coherent amplitude, branch-changing overlaps, recoil beyond the heavy limit and strongly interacting final states.

For each angular momentum take $D=-\partial_r^2+\ell(\ell+1)/r^2$, $L_-=D+1.5-2f^2+1.5f^4-s^2-\omega^2$, $L_+=L_- -4f^2+6f^4$, $L_s=D+1-f^2+s^2$ and $M=-2fs$. Factor $L_-=R^TR$. In the rotating frame take radial perturbations $a\cos\nu t-i\nu y\sin\nu t$ and $d\cos\nu t$ divided by r. Then $(L_--\nu^2)y=2\omega a$. The symmetric matrix acting on $(a,Ry,d)$ is

$$
\begin{pmatrix}
L_++4\omega^2 & -2\omega R^T & M \\
-2\omega R & RR^T & 0\\
M & 0 & L_s
\end{pmatrix}
$$

with eigenvalue $\nu^2$ and unit radial norm. This norm follows from the oscillator energy at maximum displacement. Remove the phase redundancy and near-zero translations. The creation part of the charged perturbation is proportional to $a-\nu y$. Reversing that sign tests the opposite quadrature and nearly doubles some strengths. The real emission calculation uses the minus sign. With $p=W_n-\nu>0$ the dimensionless strength multiplying $|C_n|^2v^4/\mu^2$ is

$$
\rho^2\frac{W_n^2}{4\pi}\left|4\pi\int r^2dr\,j_0(W_n r) f^2s/2\right|^2
+\sum_{\ell,j}\frac{(2\ell+1)p^2}{2\nu}
\left|\int r\,dr\,j_\ell(pr)[fs(a-\nu y)+f^2d/2]\right|^2 .
$$

For exact parity states the first term requires an accessible opposite-parity partner with negligible splitting. It vanishes on A, which reduces to the previous neutral-only formula. At 3,000 on B the first term contributes only about 0.095 of 174.43. The enhanced response comes chiefly from mixed excitations. The same modes give the linear response of O through residues $4\pi|\int z d\,dr|^2$ over $\nu^2-(\nu_{\rm drive}+i0)^2$. B at 3,000 has a pole at 0.20670 with residue 94.57 below the charged continuum onset 0.223. A has zero classical linear residue for this probe. Pair creation can still occur quantum mechanically.

[probe.py](probe.py) and [results](probe.log) vary step 0.20, 0.125, 0.09, box 28, 32, 34 and maximum angular momentum 44, 48, 54. The two finer strengths agree within 0.2%, the final six partial waves contribute less than 0.01% and the rotation convention is explicit. These are numerical checks on a chosen approximation, not uncertainties on physical cross sections.

## Laboratory proposal

Extend the LAW-0467 electronic oscillator experiment to **all three** real degrees of freedom. Use 199 interior sites with zero endpoints, spacing 0.14, gain-calibrated nearest-neighbor coupling and four-quadrant multipliers or real-time programmable feedback. Simulate the radial variables directly. Measure the gain, loss, cross-coupling and detuning first on small oscillations. Verify the charge integrator with circular motion. Set a reference angular frequency of $2\pi$ times 1 kHz. The write and isolated intervals are about 64 and 19 ms. Disconnecting the bath leaves the programmed interactions running.

1. At q=3,000 randomize the first and sixth mode pulse order within eight matched pairs. Equalize integrated work to 1% and q to 0.1%. Reverse signs, use dummy drive loads and blind the detector to the preparation channel. Record every preparation including failed lock and saturation. Any missing pair invalidates this small fixed design.
2. Use the pair difference in mean isolated O divided by 974. Reject a history-independent response for a mean above 0.35. Under independent Gaussian pair errors with standard deviation at most 0.30 and common bias bounded by 0.10, worst size is 0.00922 or less and power exceeds 99% for underlying contrast at least 0.99. Verify these budgets on separate controls. A null with verified sensitivity rejects this writing protocol. A large signal alone also fits ordinary bistability.
3. Require a second reading. Sweep the neutral stiffness weakly in fresh copies, extrapolate to zero drive and resolve the predicted B resonance near **207 Hz** with no corresponding linear A peak. Use a longer read of at least 0.5 s for a 2 Hz bin, checking retention throughout. Independently mix the charged output against a common reference for a **40.1 Hz** difference. Compare heat and radius as well. A rival with the charged profile clamped loses the negative quartic term. A generic bistable circuit could still imitate the data by programming its response.
4. For a stronger transfer test measure the soft frequency and the barrier by quasistatic constrained work near the upper endpoint. Check the fourth power across charges without fitting a new coefficient. A classical oscillator cannot test the quantum lifetime exponent. A separate quantum implementation would have to measure a rate under controlled cooling, vary the action scale, bound dissipation and resolve tunneling from thermal activation.

No apparatus was built or data collected. This experiment tests nonlinear dynamics and readout. It does not identify a dark particle.

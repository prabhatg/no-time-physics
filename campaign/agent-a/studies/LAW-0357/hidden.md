# How much unobserved energy can reverse the gravitational signal?

[Design before scoring](hiddenplan.md) · [Independent evaluator](hidden.py) · [Results](hidden.log)

**Result.** Exact saturation of a known parent four-momentum by the two charged tracks protects the leading prediction from additional positive-energy final particles. With a fixed, nonzero missing four-vector there is a sharp disk of gravitational amplitudes at any one viewing direction. An adversary can even match the entire electromagnetic sky, both track momenta, the parent mass and one complex gravitational calibration while reversing the sign at a second direction.

## Scope and conventions

The reviewer received the two-body transfer claim and its weak-field setting. This calculation was made independently of the main numerical implementation. Use c=1 in an asymptotically flat 3+1 background, a neutral parent at rest and no incoming radiation. Work at leading soft order. Ignore dynamical corrections to the hard trajectories and assume all extra outgoing species are neutral under the measured U(1). Any additional radiative flux present at the retained order must be included in the missing system. The [soft memory formulas](https://arxiv.org/abs/1803.00738) supply the physical mapping. We use reduced amplitudes, with a fixed transverse basis 1,2 such that $(1,2,\mathbf n)$ is right-handed. For $w=p_1+i p_2$, $u=E-\mathbf n\cdot\mathbf p$ use

$$
A=\sum e_i w_i/u_i,\qquad H=\sum w_i^2/u_i,\qquad
\Delta h_+ +i\Delta h_\times =2G H/R
$$

at large distance R with the plus sign convention of positive extension in direction 1. Incoming terms have a minus sign but the resting parent contributes zero. For momenta $\pm\mathbf p$ and charges $\pm e$, the charged contribution satisfies $H_{\rm ch}=w A/e$ even for unequal masses, with w taken from the positive track. H is twice the independent complex component of the transverse trace-free projected soft tensor. The sign of an electric impulse versus a potential change must be calibrated separately. Rotation of the transverse basis changes the phase, so every sign test below specifies the axes. Point rays exactly collinear with the observer are excluded.

## Exact bound at one direction

Subtract measured tracks and other known outgoing particles from the initial four-vector. Write the residual as $K=(D,\mathbf k)$, $L=D-k_\parallel>0$, $W=k_1+i k_2$, and $s=K^2=D^2-|\mathbf k|^2$. The unknown system must be future causal. For its members define $v_i=E_i+p_{i\parallel}$ so $u_i v_i=|w_i|^2+m_i^2$. The following identity and inequality are kinematic:

$$
\begin{aligned}
H_{\rm hid}-W^2/L
 &= \sum_i u_i (w_i/u_i-W/L)^2,\\
\left|H_{\rm hid}-W^2/L\right|
 &\le \sum_i |w_i|^2/u_i-|W|^2/L
 =s/L-\sum_i m_i^2/u_i.
\end{aligned}
$$

Thus all possible total amplitudes are in the closed disk with center $H_{\rm ch}+W^2/L$ and radius $s/L$ if the charged tracks are the only known final states. If the sum of rest masses of invisible particles is at least $m_*$, Cauchy–Schwarz shrinks the radius to $(s-m_*^2)/L$. A negative radius or spacelike K falsifies the assigned budget. A noncollinear null K gives a unique hidden term even with an unknown multiplicity. For K=0 positivity excludes any nonzero extra outgoing energy. The exact-saturation statement would fail with incoming disturbances, an unaccounted energy reservoir, or a modified soft law.

**Sharpness.** For an arbitrary complex $\delta$ with $|\delta|^2\le s$, choose two particles with $u_\pm=L/2$, $w_\pm=(W\pm\delta)/2$, $m_\pm^2=(s-|\delta|^2)/4$. Their shell equations fix $v_\pm$, whose sum is $D+k_\parallel$. The hidden amplitude is $(W^2+\delta^2)/L$. A boundary point uses two null particles. For an interior point take convex weights on opposite boundary points, rescaling each null pair's momenta by its weight. This gives a single system of at most four null particles with total K and the desired amplitude. It is a kinematic feasibility construction. No branching fraction or underlying interaction strength is inferred. Allowed spectra, polarizations or symmetries of a particular theory can restrict this set. Fits at different directions must share the same particles.

For $\mathbf k=0$ the radius equals D. In a calibrated plus basis the sign survives all such rivals if $|\mathrm{Re}\,H_{\rm ch}|>D$. At equality a null result is possible. For general K compare the projected center with the radius, and repeat over the full allowed charged calibration region. A single amplitude outside all allowed disks would require a new explanation.

## Even one gravity calibration need not suffice

Set parent mass 14 in a common energy unit. The charges have masses 4 and momenta $\pm 3\hat x$, so $E_\pm=5$. Give the remaining 4 energy units to an opposite pair of neutral massless particles with momenta along either x or y. Both final states have identical missing four-vector, multiplicity, invariant mass, charged measurements and leading EM signal at every direction.

|Hidden axis|At $(\hat x+\hat y)/\sqrt2$, basis 1 along $(\hat x-\hat y)/\sqrt2$|At $\hat z$, basis 1 along $\hat x$|
|---|---:|---:|
|x|6.195121951|+7.6|
|y|6.195121951|−.4|

The cross components vanish in each case. Projected x and y have opposite signs but the same square in the calibration plane. At the target the two projections are orthogonal, reversing the sign of the hidden term. With parent mass 10 instead, the same charged tracks exhaust the budget and the target becomes +3.6. Without an independent parent energy or bound on hidden energy the directional uncertainty is unbounded in this family.

## A nearly saturated experiment with known parent mass

Keep parent mass 10 and charged masses 4 exact. Nominal charged momenta have magnitude 3. Set the positive track in the xz plane with sine .05 to the z observer. The adversary reduces each energy from 5 to 4.99 at fixed direction and emits opposite neutral nulls of energy .01 each along y. The energy ratio is .998 and momentum ratio .994435. For $t$ the square of the direction cosine between a track and an arbitrary observer the ratio of reduced EM amplitudes is

$$
\frac{E' p'}{E p}\frac{E^2-p^2t}{E'^2-p'^2t}.
$$

Its derivative has constant sign. The endpoint limits are .992446 and .996427, within 1% throughout the sky. Both signals vanish on the track axis. The total plus component at z changes from **+.01404275 to −.00614068**. In the rival the true charged contribution is .01385932 and the hidden contribution is −.02. For deficit D and back-to-back equal-energy tracks, the charged amplitude $2E'p'^2\sin^2\theta/(m^2+p'^2\sin^2\theta)$ can be overwhelmed at

$$
\sin\theta < \sqrt{\frac{D m^2}{(2E'-D)p'^2}} = .06008248
$$

for these parameters. Near-axis views amplify relative errors. Broadside with exact track directions, the same 1% charged tolerance yields $H_{\rm ch}\ge 2(2.97)^2/5.05>3.49$ in the plus basis and $D\le .1$. There $k_\parallel=0$ and the absolute hidden term is bounded by D even with unequal charged energies. Broadside is robust for this measurement model. These are deterministic calibration envelopes, without an experimental rejection probability.

The evaluator constructs 35,000 equal-mass systems and 35,000 all-null systems for fixed timelike totals, checks the disk on another 1,000 six-body systems and compares direct Cartesian tensor projection against the complex formula to absolute tolerance $10^{-9}$. It also checks the exact angular extrema against a numerical grid. No clock or length is recovered. The energy scale, distance, basis and incoming-state isolation remain supplied. A metric producing the same records remains compatible.

# Which factor has actually been measured?

[Gate before scoring](gate.md) · [Derivation](model.md) · [Prior clocks and visibility data](visibility.md). All comparisons are retrospective. The ion and slit tests were specified before their numerical extraction. The sodium, thermal and rotor tests are exploratory. No dataset here measures the sign-reversed Fisher test and the finite reference together.

## 1. Phase from energy, a direct scale check

[Gupta et al., PRL 89, 140401 (2002)](https://doi.org/10.1103/PhysRevLett.89.140401), Fig. 5 and accompanying text ([paper](https://www.zh.phy.cam.ac.uk/Publications/Gupta02ContrastInterferometry.pdf)), measure a **slope ratio of 3.06 ± 0.10** from two sodium contrast interferometers. Use $p=2\hbar k$, $E_1=E(p)-E(0)$, $E_2=E(2p)-E(0)$. With even dispersion, unwrapped phases, the authors' pulse timings, unchanged overlap geometry and negligible differential pulse slopes, the first phase accrues at $2 E_1/\hbar$ per unit change of their scanned interval. The second spends that change at twice the momentum on the outward path and needs an extra interval to return. Its slope is $(E_2+2E_1)/\hbar$. So $s=1+E_2/(2E_1)$. Quadratic motion gives **3**, rather than the instantaneous energy ratio 4.

After calibrating the first recoil the same gap $E_2$ sets the beat of the $p=q$ two-mode clock. Its inferred frequency relative to the quadratic forecast is $(s-1)/2=1.030\pm.050$. At fixed nonzero coherence the corresponding information multiplier is 1.061, with a nominal 95% transformed interval [0.869,1.272]. This is a phase-to-information inference. No reference swap was performed. The ratio removes a common conversion to seconds but requires the prescribed ratio of timing intervals.

For a rival which also preserves group velocities at both settings use $y=(P/p)^2$ and

$$
\frac{E(P)-E(0)}{E_1}=y+d\,y(y-1)^2 e^{11(4-y)/12}/36 .
$$

At y=1 and 4 the perturbation has zero derivative. It adds d at 4. It is a purpose-built dispersion control; other observations could constrain it much more tightly. The inferred mass at zero is not fixed by this calibration. With normally distributed printed errors and no additional shifts the quadratic model misses by 0.60 standard deviations, d=.5 by −1.90 and d=1 by −4.40. The corresponding log likelihoods relative to a free slope are −.18, −1.805, −9.68. Two-sided .05 power against d=.5 and 1 is .705 and .999. A differential slope bias of .44 could reconcile d=1. The authors discuss pulse control limitations. [Computation](sodium.py) · [results](sodium.log).

## 2. How much of the motional information survives measurement?

* [Independent trapped-ion analysis](ion-audit.md) · [program](ioncheck.py) · [results](ioncheck.log). [Wolf et al.](https://doi.org/10.1038/s41467-019-10576-4) at the highlighted displacement report classical information 2.36 ± .30 and 5.37 ± .63 for n=0 and 1. Equal measured performance misses by 4.31 nominal independent standard deviations and at least 3.23 using arbitrary covariance with those marginal errors. At two-sided .00833 the 80% power difference under independent errors is about 2.43. The n=1 excess over an ideal capacity of 4 misses the adjusted cutoff. Exact tripling applies to ideal displacement capacity, not this return measurement at finite displacement. Separate finite phase markers favor different responses even with affine readout freedom. The workbook was inaccessible. No trial-level likelihood is claimed.
* [Independent rubidium analysis](slit-audit.md) · [program with pixels](slitcheck.py) · [results](slitcheck.log). [Zhang et al.](https://arxiv.org/abs/2410.10664), Fig. 4b, eight digitized pairs. Nominal thermal fringe rms error .046 versus .412 for a pure minimum-width explanation of heating. The cold point remains high. Missing occupation errors and projected recoil calibration defeat an absolute significance test. The stronger energy-only hypothesis would also predict the same ideal timing capacity for thermal mean occupation one and number state one. Their calculated ratio is instead 1 to 9. No such timing ratio was measured in this experiment.

### A shape-independent check of the cold point

This is an additional numerical stress test using the [Mathieu angle uncertainty construction](https://doi.org/10.1103/PhysRevLett.97.243601). Wrap the measured position distribution at $\theta=bX+\theta_0$, $b=2q/\hbar$, with offset chosen to make the mean phasor real. Write the resulting density as $u^2$. Classical position information contracts under wrapping, so $F_X/(4b^2)\ge\int |u'|^2$. For any $\lambda>0$, Rayleigh's principle gives

$$
F_X/(4b^2)\ \ge\ \lambda V+e_0(\lambda),\qquad
e_0=\min\operatorname{spec}(-\partial_\theta^2-\lambda\cos\theta).
$$

The harmonic alone gives a lower bound. For the thermal information prediction the left side is $1/[16\eta^2(2\bar n+1)]$. Inverting the inequality, the nominal cold occupation .129 with $\eta=.3125$ permits at most **.7831** visibility even without assuming a Gaussian shape at that information. The digitized value .8354 ± .0139 would imply $F_\phi\ge.4234$ under the single-kick transfer, versus the predicted .3105. The alternative calibration $\eta=.32365$ worsens the discrepancy. This reuses the same cold point. A spuriously high fringe estimate or incorrect projection changes the inference. A negative inferred upper occupation in [the log](rotor.log) flags mutually inconsistent nominal inputs.

[Solver](rotor.py). The symmetric positive ground state lies in the cosine sector. Its tridiagonal diagonal is $j^2$ and off-diagonals are $-\lambda/\sqrt2$ then $-\lambda/2$. The omitted tail starts at $N+1$ and is bounded below by $(N+1)^2-\lambda$. For trial energies below zero subtract $\lambda^2/[4((N+1)^2-\lambda)]$ from the last retained diagonal to bound the Schur complement from below. Positive pivots then certify a lower energy in exact arithmetic. We use floating bisection and a small downward allowance, not interval certification. Each positive trial λ is sufficient, with no need to attain the optimum. Depths 14 and 24 agree within $10^{-8}$.

## 3. Thermal input from neutron data

[Huo, Dec 2026 preprint, Theorem 1(i)](https://arxiv.org/abs/2612.10986) already gives the upper and lower thermal information envelope using variance and susceptibility, including the quantum-variance lower bound of [Frérot and Roscilde](https://doi.org/10.1103/PhysRevB.94.075121). Apply it to P with susceptibility m. Here is a direct derivation for a canonical coordinate. This uses the resonance spectrum of the **whole** equilibrium system. Work in a confined Gibbs state with well-defined commutators, trace sums, canonical momentum and position interactions. A finite periodic momentum grid alone does not satisfy these assumptions.

For $E_j>E_i$, let $d=E_j-E_i$, $x=\beta d/2$ with $\beta=1/(k_BT)$ and $w_{ij}=2md(p_i-p_j)|X_{ij}|^2/\hbar^2$. The sum of weights is one from $[X,[H,X]]=\hbar^2/m$. Momentum matrix elements have modulus $md|X_{ij}|/\hbar$ including zero at degeneracy. Inserting both into the variance and SLD sums gives

$$
R=2\beta K=\sum w\,x\coth x,\quad W=\frac{\beta\hbar^2 T_q}{8\epsilon}=\sum w\,x\tanh x,\quad
R-1\le W\le x_*\tanh x_*,\qquad x_*\coth x_*=R.
$$

The difference per pair is $2x/\sinh(2x)\le1$. For the upper bound put $r=x\coth x$, $f=x\tanh x$. Then $r'>0$ and $(f''r'-f'r'')\sinh^3x\cosh^3x=(\cosh4x-1)/2-x\sinh(4x)/2-2x^2$. The quadratic term cancels. For powers $2n$ with $n\ge2$ the coefficients are $(1-n/2)4^{2n}/[2(2n)!]$, strictly negative from n=3. Apply Jensen. A single oscillator attains the upper limit. Rotate two independent equal-mass normal coordinates into the tagged axis with squared projections set by the two weights that interpolate R. Sending the gaps to zero and infinity approaches the lower limit. Continuous interpolation fills the interior. The single frequency is a substantive restriction.

[Table I of JCP 160, 234503 (2024)](https://doi.org/10.1063/5.0211165) supplies all four deep-inelastic neutron scattering rows used here. Use directional kinetic energy equal to one third the tabulated nuclear total (isotropy or directional average). Treat each nucleus as an effective distinguishable tag, with zero drift. Nuclear exchange, anisotropy, incomplete equilibrium, finite scattering corrections and restricted access to the environment limit this recast. The ranges are **full-system capacities conditional on central inputs**, not intervals estimated from time measurements.

| Phase | T (K) | H or D total meV | O total meV | H or D fraction W/R | O fraction W/R |
|---|---:|---:|---:|---:|---:|
| H₂O ice |270|157 ± 2|52 ± 5|.778–1.000|.329–.731|
| D₂O ice |274|108 ± 2|60 ± 4|.672–.991|.410–.834|
| H₂O liquid |276|155 ± 2|51 ± 5|.770–.999|.300–.687|
| D₂O liquid |280|112 ± 2|61 ± 3|.677–.992|.407–.831|

For illustration at equal 1 meV recoil, liquid H₂O gives inverse square roots of information of 22.90–26.09 fs for hydrogen and 48.14–72.81 fs for oxygen. A local detector may do worse. As a separate, deliberately restrictive check, infer a single effective harmonic gap from each H row and divide that gap by $\sqrt2$ for D, preserving spring constant and using each reported temperature. Predicted D totals are 111.41 ± 1.39 and 110.08 ± 1.38 meV versus 108 ± 2 and 112 ± 2. Nominal independent normal residuals −1.40 and +.79. Neither establishes a single spring. [Code with inputs](thermal.py) · [log with sensitivity to input errors and mass ratio](thermal.log).

# What an event experiment can establish about Planck’s constant

**Scope.** This note identifies an ambiguity in phase measurements and an operational test of universality for a future checkpoint. G39 supplied the carrier phase, clock rates and flat spacetime used to generate event orders. Its propagation results contain no measurement of an action scale.

## A common change of action units leaves all fringes invariant

Assume that a candidate assigns each history a sum of local action increments, and that an interferometer records probabilities of the form

$$
P(d)=\left|\sum_j b_{dj}\exp(i S_j/\kappa)\right|^2 .
$$

Here the complex preparation and readout weights are fixed, the $S_j$ use the same independently specified convention for action, and $\kappa>0$ has units of action. For every positive $a$, replacing every $S_j$ and $\kappa$ by $aS_j$ and $a\kappa$ gives exactly the same amplitude in every output port. Even ideal phase-only data leave the common scale undetermined. The same proof applies to fixed history weights in a discrete sum. Identifying $S_j$ with the classical action of an individual arm requires an appropriate semiclassical regime, with preparation, laser and readout phases included in the observed phase difference. The proof assumes the action-to-phase rule.

A relative phase of one radian corresponds to action difference $\hbar$ under that rule. A whole fringe corresponds to $h=2\pi\hbar$. The stationary benchmarks are $\Delta E=h\nu=\hbar\omega$ and $p=h/\lambda=\hbar k$, with $\omega=2\pi\nu$ and $k=2\pi/\lambda$. The numerical value of $h$ in SI, $6.62607015\times10^{-34}\,\mathrm{J\,s}$, is exact by definition. Predicting dimensionless ratios or their universality gives the theory a physical target. [BIPM, defining constants](https://www.bipm.org/en/measurement-units)

## Which extra readings could distinguish action rules?

For sector-dependent coefficients, write the unwrapped fringe shifts in setting $a$ as $\Delta\phi_a=\sum_jD_{aj}/\kappa_j$, where $D_{aj}$ are the sector action differences of the closed interferometer. Independent variations of known $D_{aj}$ with full column rank can identify the coefficients in that action convention. If all settings probe the same linear combination, many distinct coefficients agree. If each sector’s action normalization floats independently, even relative coefficients can be absorbed into those normalizations. Relative action contributions must have an operational definition invariant under changes of gauge, or the comparison must use complete gauge-invariant output probabilities. Phase wrapping can add aliases and requires fringe tracking or appropriate independent settings.

One dimensionless test uses **two independent preparations**. In one, a resolved collinear photon absorption gives a mechanical impulse $|\Delta p|$ to a freely recoiling target. Measure the incoming spatial wave number $k$ independently. In the other, measure the rest-frame energy gap $\Delta E_m$ between two matter states and its free relative phase rate $\omega_m$ from recombination fringes. Account for all external pulse phases and any measured recoil when inferring the rest gap. Compare

$$
Q=\frac{|\Delta p|/k}{\Delta E_m/\omega_m}.
$$

The common-action benchmark gives $Q=1$. If the numerator uses $\kappa_\gamma$ and the matter clock uses $\kappa_m$, it gives $Q=\kappa_\gamma/\kappa_m$ under the other stated laws. Using one light pulse’s energy, frequency, impulse and wave number for all four readings would instead give $Q=1$ already from $p=E/c$ and $k=\omega/c$, even for an arbitrary classical pulse energy. That replacement cannot test action universality. Calibrate momentum, gap, ruler and reference clock independently of the quantum identities under test. Preparing a single transferred excitation is a physical requirement that must be implemented or explicitly supplied. Published atom-recoil measurements illustrate how mechanical and optical observations can constrain a dimensionless coupling. [Morel et al., *Nature* 588, 61–65 (2020)](https://doi.org/10.1038/s41586-020-2964-7)

The gravity extension asks whether the same exchange changes active gravitational stress and probe readings without a separately fitted source charge. Candidate dimensionless targets also include $\alpha=e^2/(4\pi\epsilon_0\hbar c)$ in SI and $Gm^2/(\hbar c)$ for a specified mass. Their values and the dynamics connecting them remain open. A supplied metric, light speed, event density, energy standard, or common action law must appear among the inputs. A successful closure test would connect sectors over the tested cases. Deriving quantum dynamics and the nonlinear 3+1 Einstein equations requires further independent evidence and argument.

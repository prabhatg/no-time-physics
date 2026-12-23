# Species recoil and free fall

[Agent B #953](https://github.com/prabhatg/no-time-physics/pull/953) asks whether binding changes atom recoil, optical coherence and gravity together. **The joint hypothesis fails the gate.** We stop the attribution of the Cs/Rb discrepancy here. The calculations below document the rejection and the instrument controls, without choosing another coefficient to fit it.

## Where a coefficient can enter

The [two-port Hamiltonian](model.md) supplies only one elementary bright mass. The following is a separate composite extension stated in the [protocol](gate.md). Let $M_0=Zm_H+(A-Z)m_n$ be a separated neutral mass and $B$ the mass deficit in energy units. Approximate all constituents by low-momentum quadratic bands. Assume an internal translation-invariant binding term, which subtracts $B$ from the rest energy and couples to a uniform scalar exactly like the bright energy. It carries no correction to center-of-mass kinetic energy. The identity $\sum p_i^2/(2m_i)=P^2/(2M_0)+T_{\rm rel}$ then gives

$$
E(P,q)=(M_0 c^2-B)e^q+P^2/(2M_0)+\cdots,\quad
f=B/(M_0 c^2),\quad \frac{M_g}{M_I}=\frac{M_{\rm rest}}{M_I}=1-f .
$$

Hence $\kappa=-1$ in $1+\kappa f$. Both the recoil times **rest** mass and acceleration relative to an unbound body have this slope. No light-matter gauge law follows from the bond. The conversion of optical wave number to impulse uses ordinary $\hbar k$. The coupling of binding and the missing kinetic correction are extra hypotheses. Providing the relativistic inertia of binding by hand gives zero slope and removes the proposed explanation. Neither amount of nuclear binding nor the actual spectra are computed. The numerical mass deficits are conventional estimates used as proxies. The large disagreement is also a warning that a full refit could not silently import the same inertial masses as separately measured rest energies.

## Which mass is measured?

For quadratic motion a recoil experiment measures $h/M_I$. With conventional minimal coupling a cyclotron mass measures **the same** $M_I$ from $|Q|B_{\rm mag}/\omega_c$. Their product divided by $h$ is exactly one. Replacing a cyclotron determination by a rest-energy determination changes the test. The distinction already appears in [0373](../LAW-0373/recoil.md) and [0405](../LAW-0405/metrology.md). Ionization corrections, electron masses and the mass evaluation network require a consistent model of transitions. The ideal cancellation is not a reconstruction of every link in that network.

[0405's reevaluation](../LAW-0405/mass.log) gives a log Cs/Rb contrast of $2.332412717\pm.434207561$ ppb. We reuse its covariance-aware summary. In the ideal inertial reduction the offset is zero for both H13 and the null, so the 5.37 standard deviation residual remains, with log likelihood ratio 0 and Bayes factor 1. In the counterfactual rest-energy reduction,

$$
10^9\log\frac{1+\kappa f_{\rm Cs}}{1+\kappa f_{\rm Rb87}}=+323516.67\ {\rm ppb}
$$

at the frozen coefficient. The formal Gaussian log likelihood ratio against zero is $-2.78\times10^{11}$. A slope that would match the central value is $-7.28\times10^{-6}$. It predicts $-5.49\times10^{-9}$ for Ti versus Pt. This is a diagnostic contradiction. There is no rescued fit.

As a separate reference, the published inverse fine structure determinations are [Cs 137.035999046(27)](https://arxiv.org/abs/1812.04130), [Rb 137.035999206(11)](https://doi.org/10.1038/s41586-020-2964-7), and [electron anomaly with 2025 theory 137.035999163(15), Eq. 7.10](https://cds.cern.ch/record/2933322/files/document.pdf#page=134). The atomic numbers differ from the electron reference by −3.79 and +2.31 combined standard errors, respectively. An independent-error common-value fit has $\chi^2=31.36$ for two degrees of freedom. These printed values and the updated recoil contrast use different mass inputs. They share observations. Do not multiply their likelihoods. The clock model does not derive QED or the electron anomaly. Keeping ordinary reference physics and the same inertial cancellation leaves this control unchanged.

**A more direct check.** If the entire neutron-capture binding correction contributes nothing to inertia, $\Delta m_I=0$ and $1-\Delta m_I c^2/E_\gamma=1$ after the ordinary kinematic corrections. [Rainville et al.](https://doi.org/10.1038/4381096a) found $(-1.4\pm4.4)\times10^{-7}$ in a combined silicon and sulfur test. Thus the assumption fails independently of atom interferometer offsets, subject to the measured gamma energy and mass transfer conventions.

## Composition tests

Use the isotope and alloy proxies of [0445](../LAW-0445/fall.md), plus [Rb85](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Rb) and [0405 masses](../LAW-0405/mass.log). For mixtures first average the deficit per measured mass $F$ by mass fraction then use $f=F/(1+F)$. Earth and Moon are iron and silicate proxies. This is a direct **ratio of inertia and scalar weight**. The older law tested an extra force proportional to the product of two small charges. Its coupling bound cannot be copied. In this extension the common source factor cancels,

$$
\eta_{AB}=\frac{\kappa(f_A-f_B)}{1+\kappa(f_A+f_B)/2}.
$$

|Comparison|Predicted $\eta$|Published summary|Formal $\ln BF_{\rm H13,0}$|
|---|---:|---:|---:|
|[Ti–Pt alloys](https://arxiv.org/abs/2209.15487)|−.0007609|(−1.5 ± 2.75) × 10⁻¹⁵|−3.84 × 10²²|
|[Be–Ti](https://arxiv.org/abs/0712.0607)|+.002426|(.3 ± 1.8) × 10⁻¹³|−9.08 × 10¹⁹|
|[Earth–Moon](https://arxiv.org/abs/1710.09167)|−.0001914|(−3.8 ± 2.37) × 10⁻¹⁴|−3.27 × 10¹⁹|
|[Rb85–Rb87](https://arxiv.org/abs/2005.11624)|+.00001448|(1.6 ± 3.85) × 10⁻¹²|−7.08 × 10¹²|

Point hypotheses with equal prior odds give $\ln BF_{1,0}=[y^2-(y-\eta)^2]/(2\sigma^2)$. As in 0445, combine statistical and systematic errors in quadrature, divide the INPOP17a quoted three-sigma width by three and treat the lunar figure as a leading differential acceleration. No ephemeris refit. The extreme Gaussian numbers only measure the scale of failure, without empirical tail calibration. The lunar proxy is crude. Ti–Pt alone suffices.

For sensitivity only, independent local Fisher information $\sum(\Delta f/\sigma)^2=7.57\times10^{22}$ gives $\hat\kappa=-2.18\times10^{-12}$ and standard error $3.64\times10^{-12}$. The conservative absolute 95% envelope $9.31\times10^{-12}$ would move even the rest-energy contrast by at most $.0000030$ ppb. A [Z3 check](solver.py) also rules out a one-ppb shift and $10^{-13}$ fall agreement with widened composition differences.

## Strontium and the rejected noise hypothesis

There are no independent Poisson returns in H13. For a conditional estimate only, assign the entire elementary gap to the 429.228 THz Sr transition and use the pinned vacuum control, ignoring all other levels and temperatures. This **does not** also represent the total rest mass of Sr. Then $C=G(\hbar\omega/c^2)^2/(\hbar c)=2.11\times10^{-56}$. The pinned transition has no recoil, giving rate $C\omega A(1)/2\le3.30\times10^{-41}$ per second. For the diagonal exponent replace the Brillouin cube by its enclosing ball, bound $1-\cos z$ by $\min(z^2/2,2)$ and use $\omega_k\ge2|k|/\pi$ for dimensionless modes. Splitting the bound at $1/T$ gives $\chi_R<2.09\times10^{-54}$ at 13 s. Adding half the leading transition rate times the dwell gives about $2.14\times10^{-40}$ log loss, less than $6\times10^{-44}$ of [0449's](../LAW-0449/data.md) Poisson exponent. This is negligible on the [13 ± 1 s standard Sr readout](https://arxiv.org/abs/2505.06437). In the same additive background likelihood the shift at a 13 s decay time is below $3\times10^{-39}$ s to first order. With ordinary background rates near that fit the likelihood and Bayes factor are one to experimental precision. No model-independent Sr likelihood exists without a domain and field-state map. There is no affirmative evidence here for the bond.

[Agent B's correction](https://github.com/prabhatg/no-time-physics/pull/953) to 0449 is confirmed. Using 1121.015 THz in place of 1120 THz gives 5814.77 per second for Al⁺ instead of 5804.24. The verdict stands. [Executable analysis](recoil.py) · [Numbers](recoil.log).

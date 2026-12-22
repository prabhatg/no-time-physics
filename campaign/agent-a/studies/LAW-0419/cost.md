# From a matter record to heat, work or neither

[Protocol](protocol.md) · [numerical results](bench.log) · [theorems](Work.lean) · [finite controls](solver.py)

## What the recorder must do

At each supplied contact present one ternary label m. A blank pointer b receives b+m modulo 3. A reader can distinguish the three states perfectly. A running integer sum receives the signed value. Subtract m from the pointer while the source is present. This is a permutation, and the pointer returns to blank. Reversing the sum requires the same inputs in reverse order or equivalent information. With degenerate memories an ideal permutation need deposit no heat. [6,561 histories](solver.log) check a finite reversible implementation, signed sums modulo 17 over eight contacts. A pointer can be copied to another blank, but independent permanent output requires more storage or export. For superpositions the controlled addition correlates the systems. Erasing a retained copy without its correlations is a different physical task.

The witness uses a source of marks, controlled gates, access to the source, and capacity. It does not promise unlimited free random inputs, permanent records, or zero-power operation at finite speed. Cooling, preparation, clock control, angular labels, the cost of a later measurement and closing the cycle matter. In particular a single pointer is not the full tensor memory. For finite precision the tensor can be accumulated reversibly on a finite grid. No bound on its dissipation follows from the area of a cut. Perfect reversibility is a counterexample to a compulsory positive heat *per transient record* under the stated operations.

For fresh independent trits, n issued labels carry n ln 3 nats. If the task requires recoverable labels, a store of entropy capacity C can retain at most C. The rest must be exported, erased or left in accessible correlations. With no remaining reference, no ancillary entropy sink and a bath initially Gibbs and uncorrelated with the device, unitary evolution gives

$$
 Q_{\rm bath}/(k_B\Theta)=S_{\rm before}-S_{\rm after}+I_{\rm final}+D(\rho'_{\rm bath}\Vert\rho_{\rm bath}).
$$

This follows from joint entropy conservation and the Gibbs log density. The last two terms are nonnegative. One thermal erasure of a uniform isolated trit therefore costs at least $k_B\Theta\ln3$ into that bath, approached in an ideal limit. Side information, entanglement, unused blanks and a nonthermal bath change the accounting. [Reeb and Wolf](https://arxiv.org/abs/1306.4352) supply the finite-bath identity. Lean assumes the identity and nonnegativity, and checks the implication. Its capacity lemma assumes the entropy budget. In the earlier [quantum-clock experiment](https://arxiv.org/abs/2502.00096) substantial dissipation occurs in the reader. A reader cost cannot be assigned to the origin of spacetime.

## Stress test with actual budgets

Enforce one independent thermal reset each $1.130164\times10^{-43}$ s on **one stream only**, with no compression or side information. At 1 K its minimum power is $P_*=1.34210\times10^{20}$ W. This is a deliberately extreme premise. The source would have to supply that power to keep cycling. Let q be the fraction delivered to the stated channel, including duty cycle if needed. A tiny q cannot be inferred from the area law.

**One cooled oscillator.** [Delić et al.](https://arxiv.org/abs/1911.04406), main text near Fig. 2, report $f_x\simeq305$ kHz and $\Gamma_x/(2\pi)=(20.6\pm2.3)$ kHz. The abstract rounds to 21±3. The downloaded PDF SHA-256 is 6673a388943d8929be46406fdafe07d10ab56d4145a1fa2a7be367a0c8d211eb. The [script](bench.py) retains both inputs. Use $h f_x\Gamma_x$, with Γ in inverse seconds. This is injection into one motional mode balanced by cooling. Do not use the mode effective temperature as the hypothetical erasure temperature.

The total rate corresponds to $(2.616\pm.292)\times10^{-23}$ W. Ignoring frequency uncertainty and approximating the quoted uncertainty as Gaussian gives a one-sided 95% upper total of $3.096\times10^{-23}$ W. Nonnegative other sources imply $q\le2.307\times10^{-43}$ under this transfer. Abstract rounding gives $2.454\times10^{-43}$. The apparatus had known gas and recoil heating. No excess has been extracted. This comparison rejects full deposition under the assumption that the stipulated stream operates there. It does not measure trit formation.

**Suspended mirrors.** Take the two 40 Hz amplitude spectra in the [O4a release](https://dcc.ligo.org/LIGO-G2502630/public) and [40 kg, 4 km instrument](https://www.ligo.caltech.edu/LA/page/ligo-technology). For an extra independent force on only one free test mass, use $\sqrt{S_F}=m(2\pi f)^2 L\sqrt{S_h}$. This gives 1.013×10⁻¹³ and 7.903×10⁻¹⁴ N/√Hz. Only if one extrapolates **white** additive momentum diffusion does the one-sided force PSD imply kinetic power $S_F/(4m)$, by integrating the momentum variance over time. Equivalent scales are 6.41×10⁻²⁹ and 3.90×10⁻²⁹ W. Neither is a measured suspension heat flow or a confidence limit. Correlation, frequency color, feedback or deposition as internal heat require other transfer functions. See the [recent milligram-pendulum comparison](https://arxiv.org/abs/2611.37853) for a genuine collapse-noise spectral test.

**Cryogenic calorimetry.** A [CUORE commissioning measurement](https://pos.sissa.it/archive/conferences/213/217/TIPP2014_217.pdf) gives 9.5 μW cooling power at 12 mK in a specified dilution-unit test. Even allocating that entire budget to a stream erased at 12 mK requires q≤5.90×10⁻²⁴. This is refrigerator capacity, not a bolometer residual. [Bulk collapse heating](https://eprints.soton.ac.uk/426657/1/bulkheatingnoise_last.pdf) requires a model for how noise couples to matter. Here there is no universal prediction per kilogram. These two budgets have no supplied likelihood or trial counts, hence no empirical power or Bayes factors.

### What the statistics can and cannot rank

For the measured mode, with additional background set to zero only for the stress comparison, use $y\sim N(qP_*,s^2)$. For prior q uniform [0,b] the evidence is $[\Phi((bP_*-y)/s)-\Phi(-y/s)]/(bP_*)$. The locked full deposit q=1 versus b=1 has formal log₁₀ BF of −4.59×10⁸⁶. The Gaussian apparatus model breaks down long before this extrapolation. The credible statement is the power mismatch. At one-sided size .05, nominal 90% power needs q=6.37×10⁻⁴⁴ against a **known zero** baseline. Power at full deposition rounds to one in that mathematical model. Unknown background and deposition have Fisher rank one jointly and zero residual rank for q after profiling an unrestricted offset.

The reversible point q=0 versus a free deposit gives log₁₀ BF +25.84, −16.16 and −.092 for b=1, 10⁻⁴² and 10⁻⁴⁵ under the same artificial zero-background assumption. With conventional heating uniform on [0,2y] the free/zero BF for b=1 is about 1.95×10⁻⁴³. The latter uses y to define its sensitivity prior. These comparisons expose prior volume and should **not** be used as empirical support for either ontology. Neither ontology predicts q. At equal couplings and backgrounds the ratio is exactly one.

## An energy bound for the responsive alternative

For a linear bath drive the stored work, reversible in principle, is $\sum_j\hbar\Omega_j|\alpha_j|^2$. It becomes heat only if lost to an unobserved thermalizing bath. [The independent derivation](thermal419.md) gives a sharp lower bound from vanishing correlations at every sampled lag and a finite-lag estimate. Here is a complementary **single-delay** result in vacuum, using the response as well as the noise. It uses the supporting trigonometric inequalities familiar from [Margolus–Levitin speed limits](https://doi.org/10.1007/s11128-024-04375-0). We make no priority claim.

Use one calibrated self channel twice at separation L. Let V be the phase variance, C the normalized symmetric autocovariance and S the signed phase response divided by 2V. Use the positive sine convention. With probability weights $|\alpha_j|^2/V$ in vacuum these are the real and imaginary parts of $\mathbb E e^{ix}$ for $x=\Omega L\ge0$. A matched projection from a second channel needs independent gain and overlap calibration. If C=1 then S=0 and the infimum is zero. Otherwise put

$$
 \phi=2\operatorname{atan2}(1-C,S),\quad
 p=\frac{(1-C)^2+S^2}{2(1-C)},\qquad
 \frac{WL}{\hbar V}\ge p\phi.
$$

Indeed $1-p+p e^{i\phi}=C+iS$ with $0<p\le1$ by positivity. Take $a=(\sin\phi-\phi\cos\phi)/(1-\cos\phi)$ and $b=\phi\cot(\phi/2)-1$. The function $q(x)=x-a(1-\cos x)-b\sin x$ vanishes at zero and has a double zero at φ. Its initial derivative is positive since $\phi\cot(\phi/2)<2$, and $q''(\phi)=(\phi-\sin\phi)/(1-\cos\phi)>0$. Its derivative has only two roots per period. Hence q≥0 on the first period and increases by 2π from period to period. Averaging gives the stated bound. The spectrum on {0,φ} attains it if a static component is permitted. With strictly positive frequencies one can approximate the static vertex by shifting it along the unit circle and adjusting the chord for an interior point. For a nontrivial boundary point use just φ. Extra timing information can raise the floor. Moving power to aliases preserves every integer-lag measurement and raises the work arbitrarily.

At L=2T the midpoint forecast gives C=0, S≈−.002129 and floor 1.57293 in these units. Through propagation gives 1.49125. This test can fail if the deposited *mode work* measured before recovery is too small at fixed covariance and response. At nonzero temperature S carries a tanh weight, so the vacuum bound cannot be applied unchanged. One valid thermal bound is $WL/(\hbar V)\ge(1-C)/(1+\eta)$ with $\eta=k_B\Theta L/\hbar$. Use $\tanh t\ge t/(1+t)$ for t≥0 and $1-\cos x\le\min(x^2/2,2)$ on either side of x=2. There is no such bound for arbitrary classical marks. A fundamental quantum bath pays exactly the same price.

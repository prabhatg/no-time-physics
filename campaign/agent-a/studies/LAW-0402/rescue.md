# One literature check for a physical quark branch

**Yes for positivity. No validated mass forecast from gravity in this pass.** The optimized-cutoff equations in the earlier top paper admit a simultaneous interacting branch that the later quark paper needs. Its unadjusted hypercharge fails a simple low-energy check. The proper-time failure is specific to the tested closure.

I followed the references in [0401](../LAW-0401/theorems.md) and checked background and fluctuation calculations, Yukawa operator mixing and extra matter. The screen requires a simultaneous pair in one approximation, in the convention $\beta_i^{\rm grav}=-f_i g_i$ with the corresponding Yukawa convention. I did not combine coefficients across schemes. The scope is the one-loop common-dressing test, with $X=g_Y^2$, $B=y_b^2$, $T=y_t^2$ and vanishing non-Abelian UV couplings. A new gauge group or operator basis can change the branch test itself.

## The positive counterexample

[Eichhorn and Held, 1707.01107v3](https://arxiv.org/pdf/1707.01107#page=2), Eqs. 1–5 and 7–9, use Einstein–Hilbert gravity, Landau gauge, an optimized cutoff and SM counts of 4 scalars, 45 Weyl fields and 12 vectors. Their Yukawa term enters with a plus sign and their functions omit the overall Newton coupling. With $d=3+2\Lambda(-5+4\Lambda)$ the translation is

$$
 f_g=\frac{5G(1-4\Lambda)}{18\pi(1-2\Lambda)^2},
 \qquad f_y=-\frac{G[96+\Lambda(-235+\Lambda(103+56\Lambda))]}{12\pi d^2}.
$$

Their printed $(G_*,\Lambda_*)=(3.29,-4.51)$ gives $(f_g,f_y)=(.05516645,.00370364)$ against $f_g/82=.00067276$. Solving their Eqs. 7–8 to higher numerical precision gives $(3.29451,-4.51399)$ and $(.05520044,.00371484)$. Z3 excludes a sign failure for **any** positive G on $-5\le\Lambda\le-4$ by clearing positive denominators. The reference calculation at the printed point gives

$$
 X=96\pi^2 f_g/41=1.27486,\quad B=4\pi^2(82f_y-f_g)/123=.07977,
 \quad T=B+X/3=.50472.
$$

The positive quartic root of Eq. 2 is .07270 in their convention. The authors discuss the alternative Abelian branch on p. 3. **These simultaneous values are our evaluation.** Their actual trajectory in Eq. 11 starts at zero gauge couplings and zero bottom Yukawa. Its quoted top mass cannot validate this alternative.

Apply only the [0401 sharp matching check](../LAW-0401/matching.md). From $g_Y^{-2}(173)=1/X+41\ln(K/173)/(48\pi^2)$, with scales in GeV, the printed gravity point gives .50473, .49238 and .48090 for $K=10^{18},10^{19},10^{20}$ respectively. All exceed the .358 anchor. This is a consistency check with known input. It carries no held-out credit and no Gaussian significance for truncation error. In contrast, [1803.04027, Fig. 1 and p. 3](https://arxiv.org/pdf/1803.04027) uses (.0097, .0001188) calibrated against hypercharge and the bottom mass.

## What the other calculations support

* [Giacometti et al., Eqs. 33–34, 48–53 and Fig. 4](https://arxiv.org/pdf/2604.03033) use flat-background proper-time flow. Re-evaluating their sharp limit at gauge parameters 0 and 1 yields SM pairs (2.25003, −.00001795) and (1.88915, −.013620). [0401](../LAW-0401/pt.log) has the smooth m=3 pairs (1.80613, −.507436) and (1.48665, −.930523). The smallest threshold .01813 and the least negative dressing −.00001795 occur in **different** cells. The latter needs .02744. With their B−L counts (6 scalars, 24 Dirac fields, 13 vectors) the sharp pairs become (2.57144, −.00000205) and (1.99628, −.008593). Table 1 lists required values including (.0097, .002) for one B−L scenario. These are phenomenological targets. The extra gauge and Yukawa terms preclude a direct use of the SM denominator 82 there.
* [Pastor-Gutiérrez, Pawlowski and Reichert, Sec. III C–D](https://arxiv.org/pdf/2207.09817#page=11) examine fluctuation vertices. At regulator ratio zero the gravitational gauge contribution cancels at zero momentum. The Yukawa beta contribution changes sign near ratio 2.55 at zero momentum. Eq. 43 drops both graviton tadpoles at unit ratio on their Gaussian scenario. They do not report a matched constant pair on this interacting branch.
* [de Brito, Reichert and Schiffer, Eqs. 8, 15 and 37](https://arxiv.org/pdf/2510.09572) obtain a leading SM-content Yukawa exponent −.22 and a mixed exponent $2.2^{+1.3}_{-1.0}$ after enlarging the operator set. The latter is an eigenvalue of a coupled system. Using it as the common $f_y$ with another paper’s $f_g$ would manufacture a pair.

**Stop.** Before reopening, require a simultaneous solution that reproduces the electroweak gauge inputs without tuning, protects the splitting against the mixed operator in 0401, and predicts a second observable. Reserve a new independent extraction of $\overline m_b(\overline m_b)$ with a frozen uncertainty budget and no bottom calibration. The existing 0401 bottom input cannot serve as that test. Reproduce with [rescue.py](rescue.py) and compare [rescue.log](rescue.log).

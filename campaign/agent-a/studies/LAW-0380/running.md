# How accurately would the high-energy boundary have to be known?

[Inputs and decisions](boundary-plan.md) · [Two-loop flow](sm.py) · [SM results](sm.log) · [Box tests](envelope.log) · [QCD](qcd.py) · [Threshold results](qcd.log)

The [order test](boundary.md) yielded no compulsory coupling. We therefore treat two boundary conditions as **external hypotheses**. Use the unreduced Planck mass $M_P=1.22089\times10^{19}$ GeV and identify it with the putative order cutoff for this comparison only. The Standard Model is extrapolated without gravity, new particles or intermediate thresholds above the top. Use natural units for running.

## Weak-scale data and the boundary value problem

|Coordinate|Reference reading|Scope|
|---|---:|---|
|Higgs pole mass|125.13 ± 0.11 GeV|[PDG Higgs](https://pdglive.lbl.gov/Particle.action?home=&node=S126)|
|Top pole mass|172.1 ± 0.6 GeV|[Cross-section extraction](https://pdgprod.lbl.gov/pdgprod/pdgLive/DataBlock.action?node=Q007TP4), not a Monte Carlo reconstruction mass|
|Five-flavor strong coupling|0.1180 ± 0.0009|[PDG 2026 QCD](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-qcd.pdf), Eq. 9.25|

Set $M_Z=91.1876$ GeV and hold the electroweak reference of [Buttazzo et al.](https://arxiv.org/abs/1307.3536) fixed, including $M_W=80.384$ GeV. Use their local weak threshold formulas (55), (57)–(60) at the trial top mass. Integrate $g_1,g_2,g_3,y_t,\lambda$ in MS-bar to two loops with Appendix B, GUT-normalized hypercharge, top Yukawa only. The code differentiates against log μ, including the factor of two relative to log μ² in the quartic. Solve by shooting to the high boundary, then integrate the double-zero solutions back with another solver. Forward DOP853 versus RK45 and return differences are below $10^{-8}$ in couplings. This is a floating-point truncation test. Short threshold interpolations, neglected Yukawas, matching and higher orders matter much more.

![Conditional Higgs comparisons](results.svg)

|Imposed condition|Numerical result at central strong coupling|Variation using 0.1171 and 0.1189|
|---|---|---|
|None|Measured inputs give λ = −0.00816 at the assumed cutoff|At eight one-error corners λ ranges from −0.01472 to −0.00168|
|λ = 0, top 172.1 GeV|Higgs 127.78 GeV|127.03–128.53 GeV at that top, 125.79–129.81 GeV among the ±0.6 top corners|
|λ = βλ = 0|Top 174.05 and Higgs 131.93 GeV|Top 173.50–174.59 and Higgs 131.52–132.33 GeV|

These are local solutions and endpoint or corner spreads, not confidence intervals or certified global extrema. Free electroweak inputs, thresholds, additional branches and theory errors are outside those spreads. The farthest trial masses extrapolate local matching fits. At central measured inputs $g_3=0.48718$ at the cutoff, hence $\alpha_s\simeq0.01889$ in this truncation.

**Independent comparison.** Evaluate the published Eq. 61 parameterization (two-loop weak thresholds and higher-order running) directly. At central inputs it gives λ = −0.00720. Inverting the quartic condition gives 127.61 GeV. Combining its high-scale couplings with the top-only two-loop β at λ=0 gives a conditional pair 174.19 and 132.36 GeV. This hybrid check is not a full three-loop boundary solve. The approximately 0.001 difference between the two central quartics already exceeds the closest one-error-box margin.

Arb encloses the printed Eq. 61 expressions. Subdivision of the allowable high-scale top Yukawa through 0.382 at λ=0 bounds the approximate beta function above zero by at least $5.05\times10^{-5}$. Eliminating the top mass on the λ=0 plane confines that Yukawa below 0.375 throughout the two-error box. [Z3](gates.log) verifies exact rational box feasibility for the affine fit and the necessary beta inequality. Quartic zero misses the one-error rectangle, survives the two-error rectangle, and double zero fails both **within this approximation**. An extra finite offset in the quartic can change the comparison. The real data are correlated, particularly the pole extraction and strong coupling. A negative running quartic by itself is neither a lifetime calculation nor a constraint on the additive vacuum energy.

### Prior art and costs

[Froggatt and Nielsen](https://arxiv.org/abs/hep-ph/9511371) reported 173 ± 5 and 135 ± 9 GeV from their multiple-point hypothesis. [Shaposhnikov and Wetterich](https://arxiv.org/abs/0912.0208) obtained a mass near 126 GeV in an asymptotic-safety scenario. Their gravitational transition and fixed-point assumptions differ from requiring two exact zeros of a purely Standard Model flow at one externally chosen scale. See also [Eichhorn and Held](https://arxiv.org/abs/1803.04027) and [the modern vacuum stability analysis](https://doi.org/10.1103/PhysRevD.110.115017). None of these results licenses a precision exclusion from this two-loop exercise.

Charge two units for each supplied coordinate among the measured triple. No condition costs six and fits by definition. Quartic zero costs four with top and strong coupling supplied. Double zero costs two with only the strong coordinate supplied but misses the stated simultaneous test. Allowing a fitted matching offset costs two more per offset. The cost omits common electroweak parameters and the Planck anchor, and does not reward imposed axioms as derived physics. It is not a likelihood. The common-trace candidate fails even before a fit to the overall magnitude. Its three-coefficient color repair simply trades three observed kinetic coefficients for three fitted numbers.

## Proton-to-Planck sensitivity

With the supplied mass 0.93827 GeV the reference $(m_p/M_P)^2=5.9061\times10^{-39}$. [B #802](https://github.com/prabhatg/no-time-physics/pull/802) used one-loop evolution from 0.1179 with switch 172.7 GeV and a six-flavor transmutation proxy. We reproduce $\alpha_P=0.01905331$, logarithmic slope 94.22 and local factor-two precision 0.736%.

For the threshold test take fixed MS-bar switches 1.27, 4.18 and 162.5 GeV. Use the two-loop QCD evolution alone with continuous matching there. This convention omits higher-order finite matching. For n flavors,
$$
-\frac{d\alpha}{d\log\mu}=B_n(\alpha)=b\alpha^2(1+c\alpha),\quad
b=\frac{11-2n/3}{2\pi},\qquad c=\frac{102-38n/3}{8\pi^2 b}.
$$
The implicit function $F_n=1/(b\alpha)+(c/b)\log[b\alpha/(2(1+c\alpha))]$ has derivative $-1/B_n$. It changes by the log scale ratio. Solve by monotone bisection with Arb endpoint guards. Define $\Lambda_3=m_c\exp[-F_3(\alpha_c)]$ in this integrated convention. Assume **fixed** $m_p/\Lambda_3$ and heavy thresholds while varying the high coupling. Transporting derivatives through matching gives
$$
\frac{d\log\alpha_G}{d\log\alpha_P}=
 \frac{2\alpha_P}{B_6(\alpha_P)}
 \frac{B_6(\alpha_t)}{B_5(\alpha_t)}
 \frac{B_5(\alpha_b)}{B_4(\alpha_b)}
 \frac{B_4(\alpha_c)}{B_3(\alpha_c)}.
$$
Each ratio is about 0.90. The two-loop result is **69.824**. At the central input $\alpha_P=0.01886356$, with endpoint interval [0.01884108, 0.01888575] from the quoted low-energy uncertainty. Inverting the flow to halve or double the gravitational coupling gives −0.980% and +1.007%. The forecast of a strictly sub-percent tolerance fails on the upper side. Changing the cutoff by a factor two alone changes the required high-scale coupling by roughly 1.45%. A claimed derivation must fix both the boundary and its scale.

An independent DOP853 calculation agreed with the central coupled-threshold numbers. At the positive factor-two limit the charm-scale coupling approaches 0.49. Perturbative precision there is limited. Heavy quark thresholds, electromagnetic corrections, light quark masses and the hadronic matrix element are physical inputs. A common moving electroweak scale would change the derivative. No absolute proton mass, αG or binding energy has been derived.

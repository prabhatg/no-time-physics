# Does stored exchange energy fall differently?

**Result. The unit binding-energy force H9B is rejected.** The geometry argument alone leaves this extra force optional. Its failure does not establish that the metric emerges. The [supplement](supplement.md) specifies the comparison after [Agent B's review](https://github.com/prabhatg/no-time-physics/pull/943). The measurements were already known through LAW-0400.

## Two consistent choices for feedback

In the pure metric case integrate out a small, isolated, nonspinning bound body. At monopole order with no additional long-range charges or external structure the invariant action is $-m\int ds$. All internal energies contribute once to the same rest mass, including binding and the stresses of supports. Equivalently insert $T^{\mu\nu}=\int m u^\mu u^\nu\delta_g(x-z)\,ds$ in $\nabla_\mu T^{\mu\nu}=0$. Integration against a test covector gives $D(mu^\nu)/ds=0$. Parallel and perpendicular projection give constant mass and geodesic motion. Thus $\eta=0$ for coincident equal velocities, up to finite-size, tidal and nongravitational effects. In pure GR the Nordtvedt coefficient also vanishes. The exclusion of other charges is an input.

The surviving [single determinant](theory.md) allows another choice. Use a canonical scalar $\phi$ of range much greater than an AU, $u=\phi/(\sqrt2 M)$ near zero, and represent each atomic species by a massive field with the following local gap in the potential. Its weak, slow particle limit gives $-m_i(u)\int ds$.

$$
B_i=Z_i m_H+(A_i-Z_i)m_n-m_i(0),\qquad
m_i(u)=Z_i m_H+(A_i-Z_i)m_n-B_i e^u,\qquad
q_i=\partial_u\ln m_i|_0=-B_i/m_i=-f_i .
$$

Only the net neutral mass deficit, including nuclear kinetic, strong and electromagnetic contributions and atomic binding relative to the chosen reference, carries the extra coupling. No separate lepton, baryon, constituent QCD, free kinetic, heat, chemical or photon charge is added. All still gravitate metrically. The exponential and its unit slope are strong postulates. This is a low-energy model near $u=0$, without a microscopic explanation of isotope masses, scalar lightness or screening. The charge structure is a special case of [dilaton phenomenology](https://arxiv.org/abs/hep-th/9401069) and [composition-dependent scalar exchange](https://arxiv.org/abs/1007.2792).

Exchange gives $-m_i'm_s'/(4\pi r)$ with primes here denoting $\partial_\phi$. Adding gravity gives $-G_*m_i m_s(1+q_i q_s)/r$ with $G_*=1/(8\pi M^2)$. Pair forces are reciprocal. The divergence of matter stress due to the field-dependent gap cancels that of the scalar by its sourced wave equation. Energy conservation does not cancel the force. Two bodies can have equal total rest energies by adjusting amounts, identical auxiliary clocks, equal velocities and unequal $f$. Allowing the slope to be $\sqrt g$ for sensitivity only,

$$
\eta_{AB,S}=\frac{2(a_A-a_B)}{a_A+a_B}
=\frac{g C}{1+g U},\quad C=f_S(f_A-f_B),\quad U=f_S(f_A+f_B)/2.
$$

H9B fixes $g=1$. The two hypotheses share the same tensor characteristics. The zero-gradient geometry test cannot choose between them.

## Composition and data

[Inputs and computation](fall.py) use representative [neutral isotope masses](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&isotype=all) and [neutron mass in u](https://physics.nist.gov/cgi-bin/cuu/Value?mnu). Mass-weight the fractions with [these recipes](supplement.md). For example the Ti and Pt alloys have .00935005 and .00858234, Earth .00901001, Moon .00881686 and Sun .00189731. These simple mixtures approximate actual bodies. The table uses the first minus the second body, so Pt minus Ti gives the opposite sign.

|Pair and source|Unit prediction|Observed summary and effective one-sigma error|ln BF unit vs zero|Fisher information at zero|
|---|---:|---:|---:|---:|
|[Ti and Pt alloys, Earth](https://arxiv.org/abs/2209.15487)|+6.9165 × 10⁻⁶|(−1.5 ± 2.746) × 10⁻¹⁵|−3.17 × 10¹⁸|6.35 × 10¹⁸|
|[Be and Ti, Earth](https://arxiv.org/abs/0712.0607)|−2.2038 × 10⁻⁵|(0.3 ± 1.8) × 10⁻¹³|−7.49 × 10¹⁵|1.50 × 10¹⁶|
|[Earth and Moon, Sun](https://arxiv.org/pdf/1710.09167) |+3.6645 × 10⁻⁷|(−3.8 ± 2.367) × 10⁻¹⁴|−1.20 × 10¹⁴|2.40 × 10¹⁴|

MICROSCOPE errors 2.3 and 1.5 are combined in quadrature. Use the rotating balance Earth result and INPOP17a Table 6 corrected green plus IR result, dividing the quoted 3σ lunar uncertainty by three. Treat the last as a differential acceleration summary to leading order. Pure Ti and Pt give +7.78 × 10⁻⁶. Earth and Moon iron fractions (.25,.05) or (.40,0) give lunar predictions +2.44 or +4.89 × 10⁻⁷. Nothing near the observed scale results. Natural abundances, exact source profiles and instrument nuisance parameters would matter for a precision limit.

**Self-gravity.** Following the [Nordtvedt question](https://doi.org/10.1103/PhysRev.169.1014), keep particle content, shape and radius fixed. For $E_b=-C_bG_*(1+q^2)m^2/R_b$, $\Omega=E_b/m<0$, differentiating $\ln(m+E_b)$ in $u$ gives

$$
q_{\rm eff}=q+\Omega\left(q+\frac{2qq'}{1+q^2}\right)+O(\Omega^2),\qquad q'=q-q^2.
$$

The relative acceleration coefficient of $\Omega$ is the parenthesis times $q_S/(1+q_S q)$. For Earth and Moon toward the Sun it is respectively $1.6784$ and $1.6430$ times $10^{-5}$. Using the Earth-dominated signed difference $-4.45\times10^{-10}$ gives about $-7.5\times10^{-15}$, far below the direct composition signal. This estimate assumes a homogeneous charge distribution in each body and omits structural readjustment and source corrections. It is neither a universal PPN parameter nor a full lunar fit. We score the leading composition term alone.

## Evidence and the cheapest test

For independent Gaussian summaries $y_i,s_i$, use $\ln[L(g)/L(0)]=\sum_i(y_i\eta_i-\eta_i^2/2)/s_i^2$. Each fixed point has prior mass one under its own hypothesis. The zero model has $\chi^2=2.904$ across three summaries. The unit point has combined log ratio $-3.18\times10^{18}$. The huge magnitude diagnoses an obvious scale mismatch. Extrapolating the Gaussian tails that far has no calibrated probability interpretation.

Integrate this likelihood under three normalized priors. The [results](fall.log) favor zero over free strength by $3.00\times10^9$ for uniform [0,1], 29.96 for uniform [0,10⁻⁸] and 3.20 for log-uniform [10⁻¹⁴,1]. Assigning 7.1 × 10⁻¹⁴ as one lunar sigma gives $2.98\times10^9$, 29.80 and 3.20. The prior matters for a free coupling. No refit rescues the specified point.

The local score $Z=\sum C_i y_i/s_i^2\,/\,\sqrt I$ has $I=\sum(C_i/s_i)^2=6.361\times10^{18}$. Under zero it is standard normal. A one-sided .01 test uses $Z>2.32635$. For local positive $g$ its power is $\Phi(g\sqrt I-2.32635)$, reaching .99 at $1.845\times10^{-9}$ and .578 at $10^{-9}$. To test the unit point directly, reject below its own mean minus 2.32635 standard deviations along the predicted direction. MICROSCOPE alone exceeds .99 power against zero whenever its total error is below $6.9165\times10^{-6}/4.6527=1.49\times10^{-6}$ in the stipulated Gaussian model. Reusing the published summary costs no additional hardware. These are retrospective checks with conditional design powers, without new flight data.

## Separate correction to the older short-range line

LAW-0443's force correction $0.789021062 L/r$ corresponds to half that coefficient in the relative potential. Thus $\beta_2=0.000394510531(L/\mu{\rm m})$ for a relative potential $\beta_2(1\,{\rm mm}/r)$. [Adelberger et al., Eq. 18 and Table I](https://arxiv.org/pdf/hep-ph/0611223) fit the combined [Kapner data](https://arxiv.org/abs/hep-ph/0611184) directly. Their 68% scale $|\beta_2|=0.00045$ gives **1.141 µm**, eight times tighter than the 9.125 µm Hoyle comparison in LAW-0444. This translation assumes the leading template holds across the apparatus. It gives no measured grain.

[Lee et al.](https://arxiv.org/abs/2002.11761) report a 38.6 µm 95% limit for a gravitational-strength Yukawa interaction. A Yukawa exclusion curve lacks the signed torque residuals and their joint covariance for a superposition of ranges. It cannot simply be substituted for a power-law likelihood. A further recast needs the apparatus response and a joint fit or a published matching template. The 68% limit alone likewise supplies no unique Bayes factor. This short-range test concerns a different model and is excluded from the composition product.

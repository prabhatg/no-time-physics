# Challenge ledger · quantum vacuum and field scale

This entry applies to [LAW-0129](../LAW-0129/README.md) and [LAW-0131](../LAW-0131/README.md) as requested. The former's spectrum result is conditional on its family of generators. It does not select an electromagnetic vacuum. The latter's common-cone selection works inside a specified classical class. It cannot be imposed on the full low-energy quantum response of ordinary charged matter without a further mechanism.

## One electron loop

Use rationalized units $c=\hbar=1$, $S=(E^2-B^2)/2$, $P=\mathbf E\cdot\mathbf B$. For a constant field in a parallel frame the renormalized spinor proper-time integral uses the product $x\coth x\,y\cot y$, $x=eBs,y=eEs$, with constant and quadratic pieces subtracted, multiplier $-e^{-m_e^2s}/(8\pi^2s^3)$. See [Dunne's review](https://arxiv.org/abs/hep-th/0406216). Expansion gives $-(x^4+5x^2y^2+y^4)/45$. Using $\int_0^\infty s e^{-m_e^2s}ds=m_e^{-4}$ and $e^2=4\pi\alpha$ yields

$$\Delta L=C(4S^2+7P^2),\qquad C=2\alpha^2/(45m_e^4).$$

Weak, slowly varying fields and frequencies well below charged-pair thresholds are assumed. This is the ordinary minimally coupled electron determinant at fixed metric. An open metric depending on F itself can induce other terms from vacuum energy, the Maxwell subtraction, gradients and counterterms. This calculation does not fix those Wilson coefficients.

For $L=S+c_1 S^2+c_2 P^2+\dots$ linearized at pure $B_z$ with wave along x, $n_y^2=L_S/(L_S-B^2L_{SS})$ and $n_z^2=(L_S+B^2L_{PP})/L_S$. BI expansion adds $1/(2T)$ to each coefficient. The electron adds $4C,7C$. Therefore $n_z-n_y=3CB^2+O(B^4)$ at this order. The **loop contributions** have ratio 7/4. The total coefficients including the tree term do not. A common tree shift cannot cancel the splitting. An independent counterterm could be tuned at one order. Radiative stability is open. The handoff's universal cone is tenable here only as a classical leading approximation.

## Does the previous magnetic test reject the loop?

Keep the longitudinal geometry of [LAW-0133](../LAW-0133/physics.md), $a=\partial_t\phi_1,b=\partial_x\phi_2,F_{yz}=m$. For a correction f relative to a calibrated baseline, $\Delta\rho=af_a-f,\Delta P_x=f-bf_b,\Delta\mathcal M=-f_m$. The test statistic is

$$\mathcal R=\Delta(\rho-P_x)+2m\Delta\mathcal M+2 f=(a\partial_a+b\partial_b-2m\partial_m)f.$$

Set $f(a,b,0)=0$ by subtracting the entire zero-field response at each gradient. Reconstruct f by integrating minus the intensity correction from zero. Neither the integral nor the pressure may be refitted on the held-out setting. Subtracting instead the **zero-gradient curve at every field** is a different test that hides an additive pure magnetic term.

| Correction at κ=2 | Residual at a=b=1/2 |
|---|---:|
| Any $f((abm)^2)$ | 0 |
| Electron term on fixed flat metric, $C m^4$ | $-8 f$ |
| Same operator with induced volume, $C m^4\sqrt{(1-2a^2)(1+2b^2)}$ | $-26f/3$ |
| Exploratory evaluation on G, previous row divided by $(1+2m^2)^3$ | $[-26/3+24m^2/(1+2m^2)] f$ |

For G the yz metric entries both gain the factor $1+2m^2$. The fourth power of magnetic induction contributes four inverse factors and the volume returns one. This is just that operator evaluated on the background. [Exact response table](pressure.csv) uses C=1 for the coefficient of the loop term. For the flat correction at m=1/2 the residual is −C/2. Separate two model bands if each absolute error in the reconstructed residual is below C/4, including covariance of intensity, pressure and baseline. These are formal coefficients in the chosen normalization. The dimensionless strong cases cannot be inserted into a weak-field laboratory expansion.

**Yes, the absolute identity rejects the electron term as a member of the one-invariant correction class.** The pure magnetic experiment sees only the $S^2$ coefficient. It cannot establish the 7/4 ratio. The same test after subtracting a measured flat QED baseline could again be consistent with a residual single-invariant interaction. Measure both photon polarizations as an independent challenge.

## How large could it be?

[Ellis, Mavromatos and You](https://doi.org/10.1103/PhysRevLett.118.261802) interpreted ATLAS light-by-light data as requiring roughly $M=T^{1/4}\gtrsim100$ GeV in their BI extension. This is a model-dependent 2017 interpretation. It is neither a direct determination of T nor a bound on an arbitrary scalar sector. Use the threshold solely as a reference scale.

[Conversion and coefficients](response.py) equate $B_{\rm SI}^2/(2\mu_0)$ in J/m³ to the natural energy density. In eV units one tesla corresponds to $\sqrt{(\hbar c/e_{\rm J/eV})^3/(\mu_0 e_{\rm J/eV})}=195.35277$ eV² with rounded reference constants. Thus $M^2$ corresponds to $5.12\times10^{19}$ T or $1.53\times10^{28}$ V/m. For 2.5 tesla,

* The BI common refractive shift is at most approximately $1.19\times10^{-39}$ at this reference lower limit. The tree split is zero.
* The leading QED split is $2.48\times10^{-23}$. [PVLAS](https://arxiv.org/abs/2005.12913) reports $(12\pm17)\times10^{-23}$ there. That result did not resolve the QED signal. The objection rests on the theoretical prediction, with this experimental uncertainty.
* A nominal $10^{20}$ V/m gives a squared BI field fraction about $4.25\times10^{-17}$. This is not an ion frequency prediction. A bound-state matrix element and finite-source calculation are needed.

The optical test fields in this study are dimensionless mathematical interventions. For a wave of energy per area I, $\Delta t=I/T$ in natural units, or $\Delta t_{\rm SI}=I_{\rm SI}/(c T_{\rm SI})$ if T is expressed as an energy density and I in J/m². From $T_{\rm SI}=B_{\rm BI}^2/\mu_0$, 1 J/m² at that reference gives about $1.6\times10^{-54}$ s. Fractional nonlinear stresses scale as energy density over tension. Without a justified field normalization, the κ=2 values in earlier guides remain model predictions. No laboratory detectability is asserted.

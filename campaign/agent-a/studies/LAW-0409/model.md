# The paired vertex and the charged gate

## One interaction

Use the [0408 orbit EFT](../LAW-0408/model.md), canonical fields in four-dimensional flat spacetime with signature (−,+,+,+), the 45 and 126 backgrounds, one real 10 and three Weyl 16s. Work near the ordered, spatially uniform vacuum. A neutral right triplet orientation gives a traceless matrix $N=2\Delta_R\Delta_R^\dagger/\mathrm{tr}(\Delta_R\Delta_R^\dagger)-I$, up to a sign making $N=\sigma_3$ on the reference vacuum. The two projectors $P_\pm=(I\pm N)/2$ split the columns of the real bidoublet Φ. The local interaction in left-right notation is

$$-\mathcal L_Y=\bar Q_L\Phi (P_+Y_u+P_-Y_d) Q_R+
\bar L_L\Phi(P_+Y_D+P_-Y_e)L_R+
\tfrac12 L_R^T C i\sigma_2\Delta_R f L_R+\mathrm{h.c.}$$

Choose triplet conjugation to cancel the right-doublet charges. Family and gauge matrices act on distinct factors. The scalar orientation transforms by right conjugation. This realizes independent effective vertices in the broken phase using the existing fields. The adjoint vacuum distinguishes quarks and leptons. On an orbit, extending any stabilizer-invariant interaction by translating fields back to a chosen vacuum is well defined because two choices differ by the stabilizer. This gives a local action and supplies no polynomial extension at the symmetric origin.

**Proposal.** Assign the neutral family index the dual of the antisymmetric pair of the other two charged family indices. With a common left and right family identification, the product on this pair space is the second compound matrix of the charged vertex. For positive diagonal charged entries $(e,u,t)=(y_e,y_\mu,y_\tau)$ it has complementary eigenvalues $(ut,et,eu)$. Divide by the largest charged singular value t to make the rule homogeneous of degree one. For an invertible complex symmetric matrix the covariant choice in a common Takagi convention is

$$Y_D=\lambda\frac{|\det Y_e|}{\sigma_{\max}(Y_e)}(Y_e^\dagger)^{-1},
\qquad Y_e=V^*{\rm diag}(e,u,t)V^\dagger.$$

Substitution gives $V^*\lambda\,{\rm diag}(u,e,eu/t)V^\dagger$. The modulus removes a determinant phase. An uncorrected adjugate would generally transform incorrectly. A common rescaling of the charged vertex rescales the neutral one, and the largest neutral coupling is exactly the charged muon coupling at λ=1. The product $D_i y_i$ is independent of i in this frame. This is one phenomenological law with real costs. Antisymmetrization alone does not pick the denominator, forbid a linear term, protect the relation under loops or force a common flavor frame. It is imposed only at the lower matching scale. The required suppression was known. The flavor consequence makes the proposal risky.

## Charged matching, with the cost exposed

A single linear real bidoublet in unbroken 3221 enforces equal up and down spectra and trivial physical CKM mixing. Even a strict real 10 plus 126 assignment faces the [0408 common-scale bound](flavor408.log). At the five-error corner the Schur ceiling .00023572 falls below the muon floor .00055785. These renormalizable controls stop there. The effective coefficients in 0408 already relaxed that restriction. Requiring a controlled decoupling expansion from the upper scale would close this interpretation too. The leading analytic column splitter scales as $v_R^2/M_U^2$ per unit coefficient. At $g_R=.6$ this ratio is about $1.5\times10^{-17}$ in the common benchmark. The [independent physical audit](physical409.md) exhibits the growing Goldstone contact and the resulting UV problem.

For the EFT gate use [Antusch, Hinze and Saad, Table 2](https://arxiv.org/pdf/2510.01312#page=14). Interpolate 13 central values and their marginal errors in log scale. Set $Y_u$ diagonal, $Y_d=V^*d_dV^\dagger$ and $Y_e=V^*d_eV^\dagger$ with CKM matrix V. [gate.py](gate.py) checks all three Takagi decompositions and singular spectra. It minimizes 13 squared standardized displacements plus the squared pull against [ATLAS single-top](https://arxiv.org/abs/2407.15594), $|f_{LV}V_{tb}|=.97\pm.10$. Assume unit left form factor and negligible other initial flavors. For the last check use the 1 TeV angles .04275 and .00377 rad multiplied by the fitted fractional changes at the higher scale, and $|V_{tb}|=c_{23}c_{13}$. The small scale difference to the weak vertex is negligible relative to .10 in this diagnostic. No full covariance is asserted. The 13 charged observations alone give **0 residual degrees of freedom**. The extra comparison gives nominal χ²/1 = .08456 throughout. Any overlap in published CKM inputs further limits interpretation. This is a consistency gate with nuisance parameters shared between the rivals.

## Two-loop and proton controls

Use the old gauge-only beta matrices, broken-vector constants, independent inverse-coupling ODE integration by DOP853 and integral iteration, reproduced in [flow.py](flow.py) and [gate.log](gate.log). No Yukawa feedback. The common EFT still has $S=8+70+1=79<152$. No change in the scalar Hessian at tree level. This does not check running scalar stability.

|At identical low inputs|Tree matching, MI (GeV)|0408 vector correction, MI (GeV)|
|---|---:|---:|
|One real bidoublet|8.8793×10⁸|1.3928×10⁸|
|Two complex bidoublets|1.4980×10¹⁰|3.5395×10⁹|

The reference light spectrum is explicit in [Meloni, Ohlsson and Pernow, §II E](https://arxiv.org/pdf/1911.11411#page=9). The crossed entries are diagnostics holding the indicated offsets fixed, with zero scalar log splittings. At κ=1 the logarithmic scalar thresholds **vanish**. The shift from the tree-matched reference spectrum to the common root comes from a factor 16.87 in spectrum at tree matching and a further 6.38 in vector matching, in that order. The factorization depends on path. This corrects the causal attribution in [B's review](https://github.com/prabhatg/no-time-physics/pull/869), while keeping both scales.

|Choice|MI (GeV)|MU (GeV)|1/αU|Median years|Fraction below Super-K|
|---|---:|---:|---:|---:|---:|
|κ=.5|1.3713×10⁸|6.2865×10¹⁶|45.318|6.78×10³⁸|0 sampled|
|κ=1|1.3928×10⁸|5.9243×10¹⁶|46.613|5.66×10³⁸|0 sampled|
|κ=2|1.4145×10⁸|5.5830×10¹⁶|47.907|4.71×10³⁸|0 sampled|
|Reference, rounded gauge inputs|1.4765×10¹⁰|5.2714×10¹⁵|44.210|3.19×10³⁴|.314|
|Published scales using replay coupling|1.57×10¹⁰|5.18×10¹⁵|44.210|2.97×10³⁴|.358|

The last two are sensitivities using the same gauge-decay normalization. They do not inherit a claim about the reference paper's actual proton amplitude. For each row use the [0408 gauge-only formula](../LAW-0408/decay.py), fixed scales, 65536 Sobol points, seed 409, hadron amplitude .159±.03536 GeV² and log evolution factor ln(2.726)±.20, independently truncated at three errors. At fixed common alignment the two electron amplitudes contain $1+|V_{ud}|^2$ with fitted $|V_{ud}|\simeq.97432$. Preserve this alignment through the upper threshold as an assumption. The [Super-K limit](https://arxiv.org/abs/2010.16098) is a decision threshold, not a likelihood here. All rows clear the specified 95% gate. The original full 0408 forecast stays frozen.

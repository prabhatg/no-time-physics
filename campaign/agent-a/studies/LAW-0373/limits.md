# An efficiency that erases the spin signal

[Plan](limitsplan.md) · [Independent check](limits.py) · [Numbers](limits.log)

I received the 0372 vertex, decay setup and windows. I froze the checks before reading the main [protocol](protocol.md), then used its recoil definition and normalization. This audit challenges the leading collinear term. It does not use the other evaluators' finite amplitudes.

## What the detector can hide

In the leading pole term for one emitting leg, the visible energy fraction x has weights $f_D=4x(1+x)^2$ and $f_γ=16x^2$. The intermediate propagator contributes $1/(M^4s^2)$ in the square, the collinear vertex $g^2(M/2)^4 f_i$ and the extra phase space $M^2 ds\,dx/(16π^2)$. Integrating over $h<s<2h$ gives per-leg probabilities $p_i=C I_i$ with
$$
 C=\frac{g^2M^2}{512π^2 h}=\frac{aG_N M^2}{256πh},\qquad
 (I_D,I_γ)=\int_{1/4}^{3/4}(f_D,f_γ)dx=(115/48,13/6).
$$
The per-leg difference is $11C/48$. Leading-pole probabilities require $C I_i\ll1$ and a bin that resolves the propagator. Two possible emitting legs double the selected count per Born decay under the stated tag.

A detector can partition each selected physical outgoing mode into a recorded flag with amplitude $\sqrt{η_i(x)}$ and an orthogonal unread flag with amplitude $\sqrt{1-η_i(x)}$. This is an isometry with a positive two-outcome measurement. The flags can be energetically degenerate, with the missing record retained in the environment. The incoming final-state probabilities and four-momentum need not change. Take
$$
 η_γ=1/2,\qquad η_D(x)=\frac{2kx}{(1+x)^2}.
$$
At $k=1$ the efficiencies match at the elastic endpoint $x=1$. Yet $η_D f_D=η_γ f_γ$ throughout every radiation window. Both accepted counts are $13C/12$. The unread target probabilities are $21C/16$ and $13C/12$. Recording that an event failed to pass is insufficient if that outcome also contains all non-target events. A second apparatus that labels failed target events would change this conclusion.

Even calibrating the total signal efficiency in both channels to 1/2 can lose the shape. Set $k=115/104$ on the cut, then interpolate to efficiency 1/2 at x=1 outside the cut. Now half the target events of each species are read and both accepted shapes are identical. The total rate difference survives. These two attacks preserve different calibrations. They do not refute an ideal complete detector. At finite h, on regions where both densities are positive, separate acceptances proportional to their pointwise minimum divided by the individual densities can likewise equalize the accepted distributions.

**A control.** Split each channel at x=1/2. The true lower-half fractions are 557/1840 and 7/26. Their odds ratio D over γ is $R=10583/8981$. After independent calibration at the relevant energies, directions and occupancies, suppose each corrected bin has residual multiplicative error at most ε. Then the worst odds ratio is $R[(1-ε)/(1+ε)]^2$. The sign survives for $ε<0.0205143$ and at 1% the lower bound is 1.08777. This bound concerns the leading model with no migration and negligible background. A useful calibration would inject visible daughter pairs matching the two measured energies and opening angle, tag each preparation independently, count failures and test bin migration. Neither two-body calibration nor three values of h suffice for a shared x-dependent bias.

## A missing photon costs much more than a shift in the mean

Use one PeV, $a=10^{-5}$, nonreduced Planck mass $1.22\times10^{19}$ GeV and h=1/4096. The per-leg rates are $8.198\times10^{-31}$ and $7.414\times10^{-31}$. Write $A=p_D+p_γ$ and $D=p_D-p_γ$. For independent rare counts with equal leg exposure N per channel, mean difference divided by its standard deviation is $D\sqrt{N/A}$. Setting this to five gives $6.35\times10^{33}$ leg exposures per channel, or about $3.17\times10^{33}$ two-leg Born decays per channel. This is a design comparison with known normalization and ideal readout, without significance or discovery claims.

If the Dirac field is charged, an ordinary photon lost completely also passes a zero missing-mass test. As a sensitivity exercise take unit charge and fixed α=1/137. The [real QED splitting kernel](https://arxiv.org/abs/hep-ph/0205172) gives a leading collinear probability per leg
$$
 b=\frac{α}{2π}\log 2\int_{1/4}^{3/4}\frac{1+x^2}{1-x}\,dx
 =\frac{α}{2π}\log 2(2\log3-3/4)=0.00116536.
$$
This assumes a bare track with a hard photon and no recombination. The kernel vanishes in the neutral control when multiplied by charge squared. The weighted leakage fraction needed to equal D is only $6.73\times10^{-29}$. This is a tolerance estimate, not a measured background.

Take a second disjoint window with lower edge 4h in the same preparations and subtract the second raw contrast from the first. Constant leakage B per window cancels in expectation since the QED leading integral is independent of h. The signal becomes $3D/4$. In the rare Poisson approximation the required leg exposure becomes $25(5A/4+2B)/(3D/4)^2$, or $1.41\times10^{34}$ at B=0 and $1.68\times10^{49}$ at $B=10^{-12} b$. A drift in leakage survives the subtraction. Neutral matter eliminates this particular channel but also requires a way to measure its energy. No apparatus at this sensitivity has been established.

## Two limits that fail to commute

With two equal massive daughters and massless χ, keep the measured $s=1-2E_{recoil}/M$ and $μ=m/M$. The emitting pair has invariant $M^2(s+μ^2)$. Boosting its two-body phase space gives
$$
 x_\pm=\frac{s+2μ^2\pm s\sqrt{(1-s)^2-4μ^2}/(1+s)}{2(s+μ^2)} .
$$
For $μ=0.02$ in the last window the lower endpoint is .62123 at h and .45080 at 2h. Even $μ=0.01$ gives .29082 at h, above the .25 cut. At fixed mass ratio the endpoint tends to one as h vanishes. The leading massless statistic requires $μ^2\ll h$. This support test supplies no massive amplitude.

A separate sensitivity test replaces $s$ by $s-b_h h$ in the propagator alone, $b_h=\pm G_N M^2/(16h)$. This is the scale of a unit-coefficient quartic shift at energy M/2. The integrated multiplier is $2/[(1-b_h)(2-b_h)]$ outside a pole crossing. At $G_N M^2/h=.01$ either sign passes the 1% test. At 1 the factors become .91266 and 1.10108. At 16 the positive shift puts the pole on the lower endpoint and perturbative integration fails. For identical shifts this particular multiplier drops out of normalized shapes. It need not cancel between species. In a physical calculation altered external shells, vertices, recoil reconstruction and potentially a finite width must change consistently. An independently measured propagator and a hierarchy of mass, shift, instrumental resolution and bin scales are required before an extrapolation to narrower windows.

All tests assume a rest frame, matched energy calibration, a known source and a record of preparations. They impose no independent time or length standard on the ratios beyond that setup. A fundamental metric yielding identical detector statistics survives.

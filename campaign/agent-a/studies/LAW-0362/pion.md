# Real pions challenge the transfer from current to shear

[Prior test design](pionplan.md) · [Calculation](pion.py) · [Output](pion.log)

**The common analytic amplitude fails for a composite pion.** Two independent obstructions are the different elastic phases and the different slopes. A single timelike probability could still agree. The timelike *range* tests below require stronger assumptions, which can be challenged independently.

## Which tensor is measured?

In the center of mass let Q be the total pion four-momentum and r the difference, with t = Q² in the timelike convention. Use equal masses and isospin-symmetric QCD, with electromagnetic effects subtracted and a weak external current. Crossing the conserved spin-zero matrix element gives, up to convention,
$$
 J_i=q r_i F(t),\qquad T_{ij}=\tfrac12 r_i r_j A(t)+\tfrac12 (Q_iQ_j-g_{ij}t)D(t).
$$
For distinct spatial x and y the second tensor vanishes. The proposed $(r_x J_y+r_y J_x)/(4q)$ contains F instead of A. The two normalizations $A(0)=F(0)=1$ follow from translations and charge conservation. Equality as analytic functions would require equal slopes. For the charged two-pion contribution at a nonzero projected momentum, the ratio of actual shear rate to the rate inferred from the current is $R(t)=|A(t)/F(t)|^2$. The same factor survives common angular acceptance for this scalar pair. A sum over neutral, charged and inelastic channels need not have this property. A spin-two pion form factor differs from a quark tensor bilinear, the trace, a pressure or a Breit-frame energy density.

## Comparison of published inputs

Use $r_X^2=6(\hbar c)^2 X'(0)$ with momentum in GeV and $\hbar c=.1973269804$ GeV fm. Entries are sensitivity ranges, taking twice the quoted errors on the inputs. They are neither joint confidence intervals nor bounds on omitted systematics.

|Source and input|Central squared radius in fm²|Sensitivity range|
|---|---:|---:|
|[Colangelo, Hoferichter and Stoffer, Eq. 7.2](https://arxiv.org/pdf/1810.00007), electromagnetic, spacelike and timelike data, .429(1)(4)|.429|.419–.439|
|[Physical-point lattice electromagnetic determination](https://arxiv.org/abs/2102.06047), .42(2)|.420|.380–.460|
|[Physical-mass dispersive calculation, Eqs. 46–48](https://arxiv.org/pdf/2507.05375), tensor slope matched to mass 1.275(20) GeV|.14372|.13510–.15318|
|[Full lattice data](https://arxiv.org/abs/2307.11707) at pion mass about 170 MeV, [monopole reanalysis](https://arxiv.org/pdf/2405.07815) with 1.24(3) GeV|.15194|.13824–.16779|
|[Lattice plus chiral matching, after Eq. 29](https://arxiv.org/pdf/2411.10354), pion mass 140 MeV, quoted tensor pole 1.270(40) GeV|.14485|.12819–.16498|

The dispersive charge paper gives .004 as total uncertainty. Adding .001 again deliberately widens the screen per design. The tensor entries use $r_A^2=6(\hbar c)^2/M^2$. The first tensor slope is a **matching input**. The last two use the same underlying lattice ensemble including quark and gluon contributions, so they cannot be averaged as independent measurements. The lattice is near the physical point. The 140 MeV value is a model-assisted extrapolation. No independent, directly measured physical-point gravitational radius is claimed. As a sensitivity check, substituting the printed $L_{12}=-.0022(1)$ from the last source into its NLO Eq. 23 at an illustrative decay constant .093 GeV gives .119 fm². This differs from the quoted matched-pole conversion. Do not count those estimates as independent evidence.

The doubled input ranges are disjoint. Even using the larger matched tensor slope and the smaller dispersive charge slope gives a difference of .2540 fm². The derivative of $A(-Q^2)/F(-Q^2)$ at zero is therefore at least 1.087 GeV⁻² **in these ranges**. A form-factor or extrapolation error outside them can change this numerical claim. The physical-point electromagnetic lattice comparison alone reduces the lower screen to .920 GeV⁻².

## Timelike phase test

Elastic unitarity gives the tensor phase $\delta^0_2$ [in the D wave](https://www.nature.com/articles/s41467-025-62278-9) and the isovector electromagnetic phase $\delta^1_1$ [in the P wave](https://arxiv.org/pdf/1810.00007), both modulo π. In [García-Martín et al., Eqs. 1–3 and Table IV](https://arxiv.org/pdf/1102.2183), use their best values in pion units $a_1=.0381(9)$, $b_1=.00537(14)$ and $a_2^0=.00178(3)$. For $x=k/m_\pi$ and outgoing relative momentum k, expanding $\sin(2\delta_l)/2=x^{2l+1}(a_l+b_l x^2+\cdots)/\sqrt{1+x^2}$ gives
$$
 \arg(A/F)\bmod\pi=-a_1 x^3+(a_2^0-b_1+a_1/2)x^5+O(x^7).
$$
Thus even minimizing the amplitude discrepancy over an unknown real magnitude gives $|A/F-1|^2\ge\sin^2(\delta_2^0-\delta_1^1)$ with leading coefficient .001452 on $x^6$. This is a phase-sensitive inference in the elastic limit, not a measured absorption deficit. At threshold both kinematic amplitudes vanish. The expansion is not a prediction at the rho resonance. A measurement would require a relative phase reference and oriented charge tags to avoid cancellation of even and odd partial waves.

## Exploratory constraint on timelike rates

To go beyond the phase test consider $h(z)=A(t(z))/F(t(z))$, where $t=4t_0 z/(1+z)^2$, $t_0=4m_\pi^2$ and $m_\pi=.13957039$ GeV as a charged-pion scale. This idealizes coincident isospin cuts. The circle maps to $t=t_0/\cos^2(\theta/2)$. The doubled-range slope above gives $h(0)=1$ and $|h'(0)|\ge.33888$.

* If h is bounded analytic on the disk, Schwarz–Pick on $h/M$ with $M=\Vert h\Vert_\infty$ gives $|h'(0)|\le M-1/M$. Thus the essential supremum of R on the cut is **at least 1.401**. This permits zeros of A but requires cancellation or absence of poles from F. The corresponding softer comparison with the physical electromagnetic lattice input gives 1.3309.
* If an analytic log exists with the real part converging radially in L¹ to its boundary values, the first harmonic gives $h'(0)=\int_0^{2\pi}\log R\cos\theta\,d\theta/(2\pi)$ by real analyticity. Therefore $\Vert\log R\Vert_\infty\ge\pi |h'(0)|/2\ge.53231$. The cut has essential infimum at most .58725 **or** essential supremum at least 1.7028. These alternatives need not locate a finite experimental bin. No numerical timelike fit is used.
* A zero counterexample is $h=[(b-z)/(1-bz)]/[(b+z)/(1+bz)]$. With $b=.91886143$ to the shown precision this has the adverse derivative but $R=1$ on the circle. The denominator zero violates both hypotheses. This complex-analysis control need not satisfy the pion phases or the full QCD asymptotics.

These are applications of known analyticity tools to the proposed ratio. The hierarchy $r_A<r_F$ is already explicit in [Broniowski and Ruiz Arriola](https://arxiv.org/pdf/2405.07815). [Logarithmic dispersion approaches](https://arxiv.org/abs/2503.10465) to the pion charge form factor also predate this test. The search through December 2026 included [recent holographic calculations](https://arxiv.org/abs/2611.35855) and [an analysis using dispersive trace input and holographic A](https://arxiv.org/abs/2608.14347). They are model calculations. No historical priority or new observation is claimed.

This independent challenge received the proposed matrix-element law and the earlier vector benchmark. It uses no main evaluator. The current data constrain QCD form factors and do not set Newton's constant. The momentum scale, clocks, rods and conversion to fm are supplied externally. An equal-record fundamental metric remains compatible.

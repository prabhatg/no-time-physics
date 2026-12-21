# Adversarial check · Which volume and which entropy?

**Verdict.** One massless free scalar in 3+1 dimensions is enough to distinguish two statements. Geometric-volume equilibrium, with specified Wald and matter terms and an independently imposed Einstein source, forces a coefficient match on a separating family of variations. A change of the volume constraint preserves equilibrium for a continuum of different source laws. Thus attributing the match to emergence alone requires a further reason to select the constraint.

This analytical review uses the [0175 geometry](../LAW-0175/modular/README.md), [0398 scalar conventions](../LAW-0398/scalar-audit.md) and [0174 running](../LAW-0174/cut/higgs/README.md). It is independent of the numerical fitting code. All variations below are around a flat vacuum, to first order only. Set ℏ=c=1 and use signature −+++.

## Track the two surface terms

Write the curvature action as $(M^2-\xi_g\phi^2)\mathcal R/2$ with $M^2>0$. Vacuum-subtract the composite operator and absorb its reference value into M². On a ball of radius R let $f=(R^2-r^2)/(2R)$, $U=\delta\int_B\langle\phi^2\rangle$ and $E=\delta\oint_{\partial B}\langle\phi^2\rangle$. Use a common regulator for bulk and rim. Retain the area, the linear nonminimal Wald term and the first-law matter variation on the reference geometry. Hold fixed the cosmological reference and exclude extra state or shape terms. In particular this is a hypothesis about the generalized entropy split.

In flat space $T_{nn}^{g}=T_{nn}^0-\xi_g\nabla^2\phi^2$ in the rest frame of the ball. The improvement tensor is identically conserved there. Two integrations by parts give

$$
\int_B f\,\delta T^g_{nn}
=\int_B f\,\delta T^0_{nn}+3\xi_g U/R-\xi_g E.
$$

The completed massless **matter** modular variation divided by $2\pi$ is $\int_B f\,\delta T^0_{nn}+3\xi_m U/R$, with $\xi_m=1/6$. Expressed in terms of the metric stress it contains **plus** $\xi_g E$. The Wald entropy from the curvature action divided by $2\pi$ contributes $M^2\delta A-\xi_g E$. Their rim terms cancel. Counting this contact twice or dropping one sign changes the proposed test. Compare [Herzog and Nishioka](https://arxiv.org/abs/1610.02261), [Longo and Morsella, Corollaries 5.5–5.6](https://arxiv.org/abs/2012.00565), and [Chen](https://arxiv.org/abs/2202.00680) on the cancellation for thermal Killing flow. The ball calculation here uses its own conformal weight.

Using the 0175 identity $\delta A-2\delta V_3/R=-\int_B f\,\delta G_{nn}$ gives

$$
\frac{\delta S_{\rm gen}}{2\pi}
=\int_B f\, (\delta T^g_{nn}-M^2\delta G_{nn})+
\frac{3(\xi_m-\xi_g)}{R}U+\frac{2M^2}{R}\delta V_3.
$$

If the Einstein source is this very metric stress, the geometric three-volume is fixed and stationarity holds with at least one $U\ne0$, equality follows. For several noninteracting scalars the corresponding vectors of U variations must span the species directions. Otherwise only linear combinations are constrained. A common symmetry multiplet can impose a single coupling separately. Assuming equality of the two completed operators from the outset would already contain most of the conclusion.

### A perturbation that actually tests the hypothesis

At a faithful regulated cut, mix the vacuum with probability p of a coherent wave whose initial field is a constant a on B and a collar, smoothly tapered outside with zero initial momentum. This needs finite energy outside the ball. Take the one-sided first derivative in **probability** at p=0. Then $U=4\pi R^3a^2/3$, $E=4\pi R^2a^2$, and the local stress variation vanishes inside. The matter first-law change divided by $2\pi$ is $4\pi R^2 a^2\xi_m$. The Wald contact contributes $-4\pi R^2 a^2\xi_g$. This is an explicit separating variation if admitted by the equilibrium principle. It also exposes the problem with retaining exactly the area term and omitting the nonminimal Wald term when the completed scalar algebra is used. Varying the amplitude of a pure coherent family at zero instead gives zero first derivatives of these quadratic observables. The relative entropy of a finite displacement alone is not a first entropy variation.

### A rival passing every ball

Keep the metric action and the same matter algebra. Change only the constrained variable to

$$
 V_* = V_3+\frac{3(\xi_m-\xi_g)}{2M^2}\int_B\langle{:}\phi^2{:}\rangle.
$$

At fixed $V_*$ the last two terms above cancel identically in every frame and at every radius. In particular minimal coupling with $V_*=V_3+\int_B\langle{:}\phi^2{:}\rangle/(4M^2)$ now passes. The coefficient has the right units and the volume density remains positive for sufficiently small changes around the reference. Equilibrium then gives exactly the same weighted Einstein constraint with the chosen source. This is a deliberately constructed first-order countermodel. It adds a material contribution to the volume standard. A separately calibrated purely geometric volume would exclude it. For the constant-profile example it requires $\delta V_3/V_3=-a^2/(4M^2)$ at minimal coupling, versus zero for the geometric rule. An equivalent ambiguity at fixed geometric volume would be to allow an additional $-3(\xi_m-\xi_g)U/R$ in the normalized entropy budget. Neither modification follows from the ordinary reduced-state first law.

[Jacobson](https://arxiv.org/abs/1505.04753) specifies the small-ball hypothesis. [Bueno et al.](https://arxiv.org/abs/1612.04374) derive a generalized volume for different gravitational actions and explicitly flag nonminimal matter. [Casini, Galante and Myers](https://arxiv.org/abs/1601.00528) and [Jacobson and Visser, §4.2](https://arxiv.org/abs/1812.01596) motivate checking scalar terms. None is being cited as deriving this particular $V_*$. A contribution quadratic in a one-point change around zero cannot by itself cancel a term linear in that change.

## Massive field test independent of the regulator

For a local quadratic ansatz with momentum weight F=f and field operator $V=-\nabla\cdot f\nabla + m^2f+6\xi/R$, stationarity of the symmetrized mixed covariance requires $FP=XV$. Here X and P are the equal-time field and momentum covariances. At distinct interior points x,y separated by $r=|y-x|$, the massive vacuum gives

$$
 X(r)=\frac{m K_1(mr)}{4\pi^2r},\qquad
 P(r)=(-\nabla^2+m^2)X(r)=X'(r)/r .
$$

The first equality follows by Fourier transforming $1/(2\sqrt{k^2+m^2})$. The second also follows by differentiating the Lorentz-invariant correlator twice in time. Put $s=y-x$. With $\nabla_y X=sP$, stationarity becomes $(f(x)-f(y))P=y\cdot sP/R + 6\xi X/R$. Consequently

$$
 \xi_{\rm necessary}(r)=-\frac{r X'(r)}{12X(r)}
 =\frac16+\frac{mr}{12}\frac{K_0(mr)}{K_1(mr)}.
$$

At positive m this exceeds 1/6 for every finite separation and tends to 1/6 as $r\to0$. No constant coefficient makes this trial generator exact, even with adjustable rim terms, since the test is interior. At r=R/2 and r=R use two points symmetric about the origin so both points are strictly inside.

|mR|r=R/2|r=R|
|---:|---:|---:|
|.1|.16731841|.16871922|
|.3|.17058413|.17789428|
|1|.18991981|.22495699|

Each entry follows directly from the displayed expression using the modified Bessel functions of the second kind. These are necessary pairwise values, not fits to the full ball. They separate a change of modular operator from a change of physical curvature coupling. Compare [Cadamuro on massive double cones](https://arxiv.org/abs/2312.08525).

## Extrapolation to an interacting Higgs

The [0174](../LAW-0174/cut/higgs/README.md) one-loop equation is homogeneous in $\xi-1/6$ as in [Herranen et al.](https://arxiv.org/abs/1407.3141). A zero deviation stays zero. Every other boundary value also evolves consistently. Beyond that truncation the conclusion depends on field content, renormalization convention and matching. [Kamada and Kuwahara](https://arxiv.org/abs/1909.04229) find no inhomogeneous term through two loops in scalar QED and discuss a higher-order contribution in quartic theory. This neither computes the corresponding Standard Model shift nor proves an all-order fixed point. Even a finite redefinition $\xi'=\xi+F(g_i)$ changes $\beta_{\xi'}$ by $\sum_i\beta_i\partial_iF$. A running coupling needs an operational definition and a matching scale. In 0174 conventions the large positive coupling of [conventional metric Higgs inflation](https://arxiv.org/abs/0710.3755) is $\xi_{\rm HI}=-\xi_g$. To exclude that model by equilibrium requires transferring the extra postulates to the inflationary action.

**Counting decision.** One conditional equality for a specified source and massless-field algebra is meaningful. No independent Higgs parameter has been eliminated by the general principle. A fundamental-metric theory can adopt the same Weyl-covariant completion. A relational theory can choose the rival volume rule.

# One hop, two rules and three ways to lose the proposed electron

[Decision record](gate.md) · [Directional extension](direction-gate.md) · [Charged-sector review](spin.md) · [Independent integration](audit.md) · [Fluctuating-link bound](decay.md) · [Clock](ps.md)

## What is new relative to the earlier studies?

[0180](../LAW-0180/README.md) and [0181](../LAW-0181/README.md) separated mobile charge from a magnetic loop that can move by itself. Here the same fermion determinant must supply the full gauge response. [0201](../LAW-0201/README.md) and [0414](../LAW-0414/README.md) warn against inferring spin structure and handedness from an oriented record. This construction supplies spin and does not explain weak chirality. [0293](../LAW-0293/README.md) through [0296](../LAW-0296/README.md) already showed the distinction between quadratic symmetry and higher dispersion. [0500](../LAW-0500/README.md) through [0502](../LAW-0502/README.md) separated rate agreement, acceleration and actual displacement. A repeated lattice step still needs a spatial interpretation. [0503](../LAW-0503/README.md) separated dimension from speed, [0504](../LAW-0504/README.md) exposed the vacuum problem, and [0505](../LAW-0505/README.md) produced four near-free tastes. The new question is whether removing them survives integration of the same phases that would have to become light.

The [Nielsen–Ninomiya obstruction](https://doi.org/10.1016/0550-3213(81)90361-8) is relevant to the translation-invariant chiral limit. The [spin analysis](spin.md) gives the particular staggered shift obstruction. In a smooth sector keeping those shifts leaves the four tastes degenerate. The new rule **changes the degrees of freedom** and uses the Wilson momentum-dependent scalar mass. It breaks the naive chiral anticommutation at m=0. Gauge and lattice symmetries allow an additive scalar counterterm. A small free mass is unprotected.

Alternatives include [Ginsparg–Wilson](https://doi.org/10.1103/PhysRevD.25.2649), [Kaplan](https://arxiv.org/abs/hep-lat/9206013), [Neuberger](https://arxiv.org/abs/hep-lat/9707022), [Adams](https://arxiv.org/abs/1008.2833) and [Misumi, Onogi and Yamaoka, 2026](https://arxiv.org/abs/2604.02078). One must check locality on the actual ensemble. [Hernández, Jansen and Lüscher](https://arxiv.org/abs/hep-lat/9808010) give a sufficient smoothness condition. [Brower and Svetitsky](https://arxiv.org/abs/hep-lat/9912019) and [Berruto et al.](https://arxiv.org/abs/hep-lat/0105016) find problems with wall fermions in their strong-coupling color theories. Those are warnings for compact U(1), not a proof here. Compare [compact Wilson QED near its chiral limit](https://arxiv.org/abs/hep-lat/9412005), [lattice vector positivity](https://arxiv.org/abs/2303.03109) and [random magnetic localization in two dimensions](https://arxiv.org/abs/1101.2139). The four-dimensional determinant estimate in [decay.md](decay.md) uses different hypotheses. I found no exact match in this targeted literature check. Inducing charge itself has a long history, including [Terazawa, Akama and Chikashige](https://doi.org/10.1103/PhysRevD.15.480) and [Hasenfratz and DeGrand](https://arxiv.org/abs/hep-lat/9304001).

## Generator and mode count

For link phases z and Grassmann spinors with four extra labels, use $Z=\int\prod_e dz_e\,\det D_T$ with Haar differentials and

$$
 D_T=(4+m)I-\sum_i T_i\otimes H_i,\quad
 H_i=P_i^- U_i S_i+P_i^+ S_i^\dagger U_i^\dagger .
$$

A forward hop transports one unit of charge, selects a spin projection and mixes labels in one amplitude. The reverse uses the opposite spin projection and conjugate phase. A local rephasing of matter with the corresponding change of link phases cancels. Integrating each link projects the expansion onto balanced powers of z and its conjugate, including any inserted external lines. There is no bare plaquette coupling or update schedule. The graph, gamma matrices, compact charge, fields, Haar rule, isotropic weights and boundary conditions are supplied.

* **Control.** For $T_i=(J-I)/3$ with J all ones, the uniform singlet is Wilson at m. Sublattice rephasing and constant normalization give three exact Wilson partners at $8+3m$. This holds on arbitrary compact links of the even torus. The raw sign of a mixed reflection [fails](spin.md) before rephasing. A two-layer interpretation or changed translation convention matters. This is a direct sum in disguise.
* **Directional.** Let P project on the uniform singlet, $v_i=2(e_i-\mathbf1/4)/\sqrt3$ and $T_i=P+Q_i$ with $Q_i=v_i v_i^T$. It preserves i and averages the other three. On their three-dimensional span, $\sum Q_i=4I/3$. The map taking f to the four components $v_i^T f$ has norm $\sqrt{4/3}$. Sandwiching the diagonal unitary with blocks $H_i$ between this map and its adjoint bounds the triplet hopping norm by 4/3 on **every** field. The triplet inverse norm is at most $3/8$ for $m\ge0$. The singlet is unchanged. Each cut has one propagating heavy branch and two auxiliary combinations in the free theory. The [Schur calculation](spin.md) gives rest energies $\log(1+m)$ and $\log(11/3+m)$ per layer, versus $\log(9+3m)$ for each heavy control. The free heavy energies are about $1.5863\times10^{19}$ and $2.6826\times10^{19}$ GeV under the benchmark conversion. A regulator excitation need not be an observable particle.

In the triplet, the trace of a cyclic word of projected hops is the product of successive tetrahedral overlaps, $(-1/3)^b$ for b changes of **axis**, compared with $3(-1/3)^n$ for n control hops. Thus the triplet plaquette weights are $1/81$ and $1/27$. A planar 1 by 2 rectangle and the skew six-step path $+1,+2,+3,-1,-2,-3$ have relative directional label weights 9 at equal length, before spin trace and path multiplicities. This changes the gauge response. It does not mix the singlet into a heavy clock partner, since each block conserves its own vector number.

## Where a common speed would come from

At a symmetric smooth saddle, $D_{\rm light}(k)=m+\sum_i(1-\cos k_i)+i\sum_i\gamma_i\sin k_i$. At small momentum the hypercubic transformations with reflections force the linear Dirac term to have just one normalization. Gauge invariance and the same symmetry give $K(q^2\delta_{ij}-q_i q_j)$ to quadratic order in the local even gauge response. This assumes the low-momentum expansion exists, or is taken at fixed positive m before the small-m limit. A common logarithmic form factor can also occur. If both poles exist after continuation, with finite appropriate residues or a charged threshold, their leading limiting speeds agree in the massless scaling regime. The electron group velocity at rest is zero. This argument fixes no velocity in metres per second and gives no strict bound on all high-momentum propagation.

No clock cut is preferred. For example, change the temporal hopping of the singlet by a factor h and compensate the onsite constant by $h-1$ to keep the free zero. The fermion slope becomes $1/h$. A separately allowed electric stiffness changes the wave slope to $\sqrt{K_B/K_E}$. This illustrates what a clock that breaks the imposed symmetry could spoil. A moving neutral clock would still need its own dispersion and lifetime measurements. [0505's flux test](../LAW-0505/cone.md) remains a distinct control at gap .1, with fitted propagation curvature −.187138 against elementary −.083333 and target error .0295. The next test below measures a Euclidean response, a different quantity.

## Independent calculation of the induced coefficient

For axial probe momentum q along x and polarization y, set $S=D^{-1}$ in momentum space, $V_i=\partial_i D$. In infinite volume the constant-field contact term cancels the q=0 bubble. Subtract that bubble, differentiate the shifted propagator twice and integrate once by parts. Since $V_y$ is independent of $k_x$ and $\partial_x S=-S V_x S$,

$$
 K=-\tfrac12\left\langle\operatorname{tr}[(S V_x S V_y)^2]\right\rangle_{[-\pi,\pi]^4}.
$$

For one Wilson species put $W=m+\sum(1-\cos k_i)$, $R=W^2+\sum\sin^2 k_i$, $V_i=\sin k_i+i\gamma_i\cos k_i$. The trace is $4(2u^2-1)/R^2$ where

$$
 u=\sin k_x\sin k_y\left[\frac{2(W+\cos k_x)(W+\cos k_y)}{R}-1\right].
$$

[charge.py](charge.py) partitions the positive zone by its largest component $p=m\sinh t$, integrates the other three as fractions of p, and averages permutations. [audit.md](audit.md) integrates one axis analytically and independently proves a global determinant maximum for the control. For masses .1, .3, 1 and 8 the two K evaluations agree within $10^{-10}$, exceeding the $10^{-5}$ target. For $m=\operatorname{expm1}(m_e/\Lambda)$ both give .88353561838. These are converged estimates, with no rigorous quadrature enclosure. The favored smooth configuration and the typical fluctuating field are different questions.

On the directional triplet the vertices include $Q_i$, have norm one and rank four, so $|K_T|\le2(3/8)^4=.039551$ and $4\pi |K_T|<.498$. Direct midpoint matrix quadrature at 11 and 13 nodes per axis gives .00008720671066 and .00008720671091. The [charge log](charge.log) converts the sum by $\alpha^{-1}=4\pi K$ for minimally coupled unit charge. The triplet adds only .00109587 in inverse-charge units. The [control bound](audit.md) limits all n-label equal no-stay generalizations with $n\ge3$ to an added .095. These calculations are conditional diagnostics after failure of the charged-state test. There is no estimate of the full fluctuating vacuum coupling here.

## A discrimination experiment after matching the charge

In a small-field emulator impose a transverse Fourier phase and measure the second derivative per volume of minus log determinant by reversing the amplitude and extrapolating to zero. Set the same light mass and match the q² term using one elementary plaquette coefficient for each rule. This extra term is allowed only for the rival test. Subtract $4K\sin^2(q/2)$ from each response. The light term cancels in the difference. [shape.py](shape.py) evaluates the subtracted bubble with symmetric shifts and the full triplet inverse.

| q in inverse steps | Directional minus control after matching | Target standard error of difference |
|---:|---:|---:|
| .37 | $-9.12265\times10^{-8}$ | $2.58\times10^{-8}$ |
| 1 | $-3.93026\times10^{-6}$ | $1.11\times10^{-6}$ |

The [13 and 15 node evaluations](shape.log) agree to better than $10^{-12}$ absolute. Use q=1 as the primary exploratory contrast. For a Gaussian estimate Y with error s, the log likelihood ratio against zero is $(2Y\Delta-\Delta^2)/(2s^2)$. The targets divide the separation by 3.53 for approximately 90% power at two-sided size .025 including a small rounding margin. Require finite-size interpolation, calibration covariance, amplitude error and correlated detector errors in s. Reject a claimed discrimination if extra loop coefficients are freely adjusted or if only dynamical, uncalibrated flux data are available. This probes microscopic rules in a simulator, far beyond ordinary laboratory momentum at the chosen physical cutoff.

## Existing data and the frozen mass ratios

[Agent B #1074](https://github.com/prabhatg/no-time-physics/pull/1074) arrived during this study. Both B scripts reproduce their published output. [shape.log](shape.log) independently inverts the same leading-log equation. Take the listed charged fermion masses as external approximate thresholds. The sum $\sum_f 2 N_c q_f^2\log(\Lambda/m_f)/(3\pi)$ is 77.22234 at B's rounded cutoff $1.22\times10^{19}$ GeV. With deficit G=59.81366 and extra squared-charge weight w the required common ratio is $\exp[-3\pi G/(2w)]$.

| Assigned extra content | w | Required mass divided by cutoff | Generated free rest ratio |
|---|---:|---:|---:|
| Three extra sets of charged leptons | 9 | $2.504\times10^{-14}$ | 2.197 for control |
| Three extra sets of all charged fermions | 24 | $7.934\times10^{-6}$ | 2.197 for control |
| One extra set with directional pole count | 8 | $4.994\times10^{-16}$ | 1.299 for directional |

Threshold logs are used only below the cutoff. These ratios are targets under a continuum approximation, with the remaining two directional combinations treated as auxiliary. The actual cutoff determinants were evaluated above. Three extra electron copies above 1.14 TeV supply at most 23.50 in this approximation. Granting a block per known charged species, with the small-m Wilson finite term plus directional correction weighted by eight, gives about 78.58. This imports the Standard Model charge list, omits QCD matching and electroweak effects and cannot count as unification. A continuous replacement $T=P+s(I-P)$ has free heavy rest ratio $\log((4+m)/s-3)$ for positive s. Setting it to B's all-fermion target at negligible m requires $1-s\simeq1.98\times10^{-6}$. That would fit the ratio by hand and leave the singlet obstruction intact.

* [Rubidium recoil](https://doi.org/10.1038/s41586-020-2964-7) gives $137.035999206(11)$ for inverse alpha. The directional one-electron estimate gives 11.10393 and the control 11.10494. Neither supplies the charge. The comparison uses an independent charge measurement so the electron magnetic anomaly remains a separate test.
* [OPAL](https://arxiv.org/abs/hep-ex/0505072) found .00440 ± .000782 in spacelike running from 1.81 to 6.07 GeV². With measured charge, one electron contributes .000937 and eight .007495, a 3.96 standard-error excess for eight even before other positive contributions. With the directional induced charge the **electron alone** would contribute .01156 at leading log. [Fan et al.](https://arxiv.org/abs/2209.13084) measured $a_e=.00115965218059(13)$ against the same model's leading .01433. See [0505](../LAW-0505/running.md) for the unchanged light-copy anomaly exclusion. These extrapolations assume ordinary low-energy QED and are diagnostic, without a controlled theory error on the proposed model.
* [CMS](https://arxiv.org/abs/2410.09164) reaches 1.14 TeV under the stated stable weak-singlet assumptions. Neither free heavy branch is accessible. Even treating the heavy modes as ordinary continuum Dirac particles and granting measured charge, $\log(1+x)\le x$ bounds each contribution by $\alpha\Delta Q^2/(15\pi M^2)$ and $(\alpha/\pi)^2 m_e^2/(45 M^2)$ at leading vacuum polarization order. Using $M\ge\Lambda\log(8/3)$ gives less than $4.61\times10^{-42}$ and $2.19\times10^{-52}$ for the directional branch. These analogies cannot bound general regulator effects.
* The [positronium test](ps.md) uses the same charge to predict a dimensionless lifetime. With directional charge and leading terms it gives 7,375 cycles against 175,225,809 ± 26,922. Higher-order QED with observed charge gives about 175,228,996. Agreement of conventional QED tests the atomic physics. A time parameter and an equivalent relation among observed records make identical predictions.

The first two gates are mathematical comparisons. No sampling distribution or discovery power attaches to them. The third gate has no viable full-theory prediction after the second fails. Reporting a precise likelihood for an uncomputed physical coupling would give spurious confidence. The [clock comparison](ps.md) and shape design above state the narrower statistical assumptions under which scores can be used.

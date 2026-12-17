# Does the observed particle content induce the right coefficient?

**CONDITIONAL mechanism.** Use a free covariant matter completion in four Euclidean dimensions, no bare Einstein term. Supply one smooth metric, vacuum prescription, kinetic operators and a single resolution filter. Work to first order in curvature, away from boundaries. This comparison isolates which numerical coefficient an order theory must explain. The operator, state and determinant prescription do not follow from a Lorentzian sprinkling. See [Visser](https://arxiv.org/abs/gr-qc/0204062), [Solodukhin](https://arxiv.org/abs/1502.03758) and [Frolov, Fursaev and Zelnikov](https://arxiv.org/abs/hep-th/9607104).

## Count first, then curvature

**VERIFIED identities within the prescription.** Write $\Gamma=-\tfrac12\operatorname{STr}g(\ell^2 P)$ with $P=-\nabla^2+E+m^2$ and $g(u)=\int_u^\infty f(v)dv/v$. Choose $0\le f\le1$, $f(0)=1$, regular enough for a local smoothed spectral expansion. Count the response modes per flat real component, without statistics signs, before turning on mass,

$$
\int {d^4p\over(2\pi)^4}f(\ell^2 p^2)=\ell^{-4}
\quad\Longleftrightarrow\quad \int_0^\infty u f(u)du=16\pi^2 .
$$

This is one mode per component per element. It is an assumption about resolution. A single total mode shared among all components would be a different theory. The proper-time cutoff has $f=e^{-u/(4\pi)}$ and lower time $\ell^2/(4\pi)$. Using $\ell^2$ as the lower time without matching counts gives a different prediction. Within a gauge multiplet the ghosts must use the same prescription.

**VERIFIED reduction.** Let signed ranks be $a_0$ and define $wR=\operatorname{str}(R\,I-6E)$. With $q=m^2\ell^2$,

$$
\Gamma=\int\sqrt g\,\left[-\sum_i{a_{0i}\over32\pi^2\ell^4}\int_0^\infty u\, g(u+q_i)du-{M_{\rm ind}^2\over2}R+\cdots\right],\quad
M_{\rm ind}^2\ell^2={\sum_i w_i J(q_i)\over96\pi^2},\quad
J(q)=\int_q^\infty(1-q/v)f(v)dv .
$$

Integrate the local heat coefficients $I$ and $R I/6-E$ using $\int g(u+q)du=J(q)$. The massless volume term is $-a_0/(4\ell^4)$ since $\int u g(u)du=8\pi^2$. Vacuum subtraction is a separate decision. The normalization of the field-independent log determinant is fixed here. With $J=4\pi$ at zero mass we get the following checks per species.

| Field | signed rank | w | flat polarization area proxy in units $1/(12\ell^2)$ | contact in same units |
|---|---:|---:|---:|---:|
| real scalar | 1 | $1-6\xi$ | 1 | $-6\xi$ |
| Weyl | −2 | 1 | 1 | 0 |
| Dirac | −4 | 2 | 2 | 0 |
| Maxwell per generator | 2 | −4 | 2 | −6 |

**VERIFIED signs.** Spinor squaring gives $E=R/4$ and a minus trace. The Feynman-gauge vector has $E_\mu{}^\nu=R_\mu{}^\nu$ and two negative scalar ghost components. On a smoothed planar replica cone, $\int R$ gains $4\pi(1-n)A$. Consequently $(n\partial_n-1)\Gamma_n|_1/A=2\pi M_{\rm ind}^2$ for the local area term. [Independent quotient and Hodge calculation](replica/README.md) checks the contact signs and its analytic continuation assumptions. Generalized entropy and the curvature coefficient agree by variation of the same action. They cannot calibrate each other independently. The polarization proxy omits contact and is not a unique gauge-invariant entanglement entropy without specifying the center, edge measure and state.

**VERIFIED independently in weak curvature.** [Spectrum sums](sphere.py) use the round four-sphere, $R=12/a^2$, volume $8\pi^2a^4/3$, and $g=E_1(u/4\pi)$. The scalar eigenvalues times $a^2$ are $n(n+3)+12\xi$ with degeneracy $(n+1)(n+2)(2n+3)/6$. Exclude the minimal constant. Dirac squared has $(n+2)^2$ with both-sign degeneracy $4(n+1)(n+2)(n+3)/3$ starting at zero label. Maxwell transverse modes have $(n+1)(n+2)$ with degeneracy $n(n+3)(2n+3)/2$ for $n\ge1$, minus a nonconstant scalar for the net longitudinal and ghost sector. See [spin spectrum](https://arxiv.org/abs/gr-qc/9505009) and [vector spectrum](https://arxiv.org/abs/hep-th/9610011). Subtract the signed flat trace at every radius. [Results](sphere.log) at 64ℓ give .999562, −.0000093, 1.999900 and −3.999123 for minimal, conformal, Dirac and Maxwell. Refinement from 24a to 36a modes is below printed precision. At 16ℓ the gauge error still exceeds .01.

## A bound that does not select a filter

**VERIFIED.** Put $A_*=\sqrt{32\pi^2}$. For any admissible f, $(u-A_*)(f-1_{u<A_*})\ge0$. Integration and the count identity give $J(q)\le J(0)\le A_*$. The edge is a supremum for smooth filters. A sharp cutoff can have extra oscillatory finite-size terms. This concerns the local smeared coefficient. For a positive mixture of proper-time cutoffs $f=E[e^{-u/L}]$, $E[L^2]=16\pi^2$ gives the stronger $J(0)=E[L]\le4\pi$. Neither fixes J uniquely. In fact every smaller positive mean is possible with two positive L values and the same second moment. Use any lower point below the desired mean m and upper point $m+(16\pi^2-m^2)/(m-L_{\rm low})$ with probabilities giving m. A Poisson first-arrival filter in the **momentum** Weyl variable $u^2/(32\pi^2)$ gives $J=\sqrt{8\pi^3}$. Its statistical assumption does not follow from random spacetime points.

**REFUTED under these assumptions.** Reaching $M^2\ell^2=1$ needs at least $12\sqrt2\pi=53.314595$ positive scalar weights, even allowing complete suppression of negative vector contributions. The Standard Model contributes at most 49, or 52 with three sterile Weyl fields, for nonnegative scalar ξ. Therefore even this relaxation reaches at most .919073 or .975343. With common massless response and minimal couplings $W=\sum w=4+45-48=1$ or 4. The real gauge response matters. Counting polarizations only gives 73 or 76, the latter within 1% of $24\pi$. Conformal Higgs coupling gives −3 or zero. With minimal SM the heat prescription would need 8.683 times the momentum cutoff, 5,685 times as many modes, or a fitted common ξ of −3.09993. None follows from the count. These are free ultraviolet inventories, with no interacting running or anomaly-free completion beyond the stated field content.

| **CONDITIONAL** massless inventory | W | heat $M^2\ell^2$ | sharp ceiling | Poisson momentum filter |
|---|---:|---:|---:|---:|
| One real scalar or minimal SM | 1 | .013263 | .018757 | .016623 |
| SM plus three sterile | 4 | .053052 | .075027 | .066490 |
| Minimal supersymmetric SM | 111 | 1.47218 | 2.08198 | 1.84511 |
| Bicubic visible fields counted below | 117 | 1.55176 | 2.19452 | 1.94484 |
| Visible plus specified hidden sector | 54 | .71620 | 1.01286 | .89762 |
| Add dilaton and two Kähler multiplets | 63 | .83556 | 1.18167 | 1.04722 |
| Also add 21 neutral chiral directions | 126 | 1.67113 | 2.36333 | 2.09445 |

**VERIFIED counting.** For minimally coupled chiral and gauge multiplets, $W=3(C-V)$ and $a_0=0$ for equal masses within multiplets. The [LAW-0164](../LAW-0164/thresholds.md) zero-mode example has $C=3(16)+4=52$, $V=13$ including B−L. Its [hidden counts](../LAW-0164/hidden/README.md) give $112-133=7-28=-21$ before and after Higgsing. The 105 pairs removed are invisible to this coefficient at degenerate masses. Mass splitting, curvature improvement and thresholds can spoil the identity. The partial inventory omits unspecified hidden moduli, supergravity, Kaluza–Klein and string states. Heterotic gravity already has a tree term. These rows test hypothetical matter-only induction, not the complete compactification.

**CONDITIONAL thresholds.** For $x=q/(4\pi)$ the heat fraction is $e^{-x}-xE_1(x)$. In a common split MSSM toy spectrum $W_{\rm eff}=1+110F(x)$, matching needs $m\ell=1.263265$ and leaves vacuum coefficient $+3.179844\ell^{-4}$. For 24 degenerate chiral multiplets on the 54 row, $54+72F(x)$ matches at $m\ell=2.642800$ without splitting their vacuum supertrace. Both masses were fitted. The minimal SM massless volume term alone is $+15.5\ell^{-4}$ in this scheme, about $2.18\times10^{121}$ times the inherited dark-energy height. A Lorentzian weak-field limit requires independent control of this term.

**VERIFIED finite rival.** Give each of three groups four real scalars and one Dirac field at equal mass within a group. Take squared masses $m^2(1,2,3)$ and common scalar ξ of 0, 3/4 and 0 respectively. Each signed rank vanishes. The curvature numerator becomes $6e^{-s m^2}(1-e^{-s m^2})^2$, making its integral against $ds/s^2$ finite. Integration by parts gives $M^2=6m^2(3\ln3-4\ln2)/(96\pi^2)$. Positive induction can survive removing the regulator at this order. The required $m=17.37M$ is an input and lies beyond the original cutoff. Higher-curvature divergences and radiative protection remain. [Arb enclosures](ledger.log) · [Code](ledger.py).

## Contact terms on finite cells

**VERIFIED for a different explicit regularization.** [Finite test](cells.py) takes the face poset of a triangulated bipyramid as a Euclidean normal two-sphere with two tips and crosses it with a 6×6 periodic tangent lattice. Give the cochains unit weights, spacing one, mass 1/4 as infrared regulator, lower time $s=1/(4\pi)$. Under n-fold branching about both tips multiply the spoke count by n. The signed de Rham heat traces satisfy $K_1-K_0-K_2=-\chi=-2$ by pairing nonzero spectra. For one-form gauge theory on the product the two tangential components cancel the two ghosts. Subtract the remaining normal primal and dual scalar traces. Relative to n independent copies the residual defect is $2(n-1)K_{\rm tan}$, hence per tip per area the gauge contact is $-\langle E_1(s(\lambda_{\rm tan}+m^2))\rangle/2=-.534039$ in this measure. Keeping the regulated zero modes is part of the prescription. For a scalar insert $4\pi(1-n)\xi$ on each tip. The entropy slope per area is $-2\pi\langle [e^{-sP}/P]_{\rm tip,tip}\rangle_{\rm tan}$. At replica one it changes from −1.06632 to −.29955 as the base changes from four to sixteen spokes. [Data](cells.log). The lattice dimensions and weights alter short-distance physics.

**UNRESOLVED on a general causal order.** The normal cell complex is supplied. A Lorentzian order and its scalar propagator do not supply the local spin lift, link gauge measure, replica continuation or a preferred Euclidean section. [Scalar source on the actual pruned order](contact.md) gives an independent ξ response. There is no calculation here of all three spins on a single Lorentzian order. A metric determinant is an explicit rival. Transferring its Newton coefficient to the order without those ingredients would beg the main question.

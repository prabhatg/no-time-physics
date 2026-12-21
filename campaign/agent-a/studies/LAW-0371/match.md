# How the clock determines the response

[Original protocol](protocol.md) · [Endpoint variation](clock.md) · [Joint scores](balance.log) · [Dynamics](foliation.md) · [Record challenge](finiteplan.md)

## Candidate and assumptions

A marked point process supplies a simple family of clocks. On each of two stationary worldlines let the time to the first event of a growing flat diamond have survival probability exp(−b₀ N⁴t⁴) for coordinate duration t. Here N is the proper rate, b₀ is the common intensity times a shape constant and the diamonds are nested, with independent replicas for calibration. This follows from the probability of an empty Poisson region. In a nonuniform metric use a local auxiliary calibration in the small-diamond limit. Using large signal diamonds directly to calibrate the rate would add curvature terms at the very order under test. The k-th moment is Γ(1+k/4) b₀^(−k/4) N^(−k). Equal pooling and comparison to unit rate select the power mean with exponent −k. Order k=8 uses the second moment of the four-volume proxy. The geometric case is the zero-moment limit. Choosing a moment is an assumption. The [two-way stamps](records.md) can implement each mean. This establishes accessibility, without a dynamics selecting which clock to use.

Use the four-layer rule and normalization of [0370](../LAW-0370/stationary.md), with the same stationary shift integral. The input metric is
$ds^2=N^2[-(dt-A_i dx^i)^2+h_{ij}dx^i dx^j]$.
Write $N=e^\phi$, and $T=\Delta t-\int A$ along the optical spatial geodesic. Weight pairs by $G_j(M_{-k}T/T_0)$, with $G_j(x)=(1-jx)1_{0<x<1}$. A shutter can draw a fixed endpoint T₀ with probability 1−j or a cutoff uniform on [0,T₀] with probability j. Work in the expectation of the action with proper intensity times T₀⁴ denoted ρ. Fix the window before taking the smooth spatial expansion. The density and the rule generating h and the timelike laboratory congruence are supplied. This is no microscopic derivation of that congruence.

The [calculation](clock.md) gives $U(\phi)=e^{4\phi}U(0)$, $F(\phi)=e^{2\phi}f$. A **single** volume term now suffices for a flat homogeneous background. We choose its coefficient. This fixes neither the measured vacuum density nor radiative stability. The mixed gradient coefficient is 2f. Define $\delta=c-3f$, with c the lapse gradient coefficient. The static ratios of 0370 reduce to
$$
 \gamma=1,\quad a=2\delta/f,\quad E=1-a/2,\quad
 \mathcal D=E f/H .
$$
The extra scalar exchange has weight a/2 in dust normalization when H=f and the scalar and tensor cones coincide. In 0370 the symbol m was a/4 in this case. The previous nonzero γ−1 timing formula no longer applies.

## Exact identity and balance

Write w for squared radial speed inside the reference cone and use the weighted integral $\mathcal I$ of [0370](../LAW-0370/stationary.md) with $W=e^{-z}(1-9z+8z^2-4z^3/3)$. Pointwise in that integral the following identity holds.
$$
 \delta_k=\tfrac52(H-f)+(k-6)P,\qquad
 P=\mathcal I[(w^2+3w)W/6].
$$
It follows by subtracting the two polynomials. It holds for switches with the same scaling and admissible integrations by parts. [Lean](Work.lean) also verifies arbitrary finite weighted sums. At k=6, matching H=f eliminates the scalar at this order at **every density** where a regular match exists. The singular limit of the dynamical constraints at a=0 is separate. GR is available by setting the extra couplings to zero. An interacting scalar theory at that exact limit is not established.

Two independent conditions within the [specified dynamics](foliation.md) motivate H=f. One is a tensor moving at matter speed. The other is silence between spacelike separated conserved probes in the exact linear continuum model. Since the gap is affine in j, distinct endpoint values of opposite signs give a unique convex mixture. The [evaluation](balance.py) independently computes H−f with t=√(1−y), y the squared interval in shutter units. The radial polynomial before the common prefactor is $t^2[6-5y-j(72-44y-13y^2)/15]$. Integrate against W from t=0 to 1. Where $\sqrt{\pi\rho/24}\, y>25$, the deleted integral is below $10^{-230}$ by the Gaussian envelope. Arb ball arithmetic checks the integral against the k=6 identity, including the signs of the two ±.001 changes to j. A separate direct edge variation at densities 16 and 256 agrees within the frozen tolerance. The printed tiny k=6 midpoints represent intervals enclosing exactly zero. The f endpoint strip was reduced to 2⁻³⁰⁰ after the 2⁸⁰ width check missed at 2⁻²⁴⁰.

The matched mixture is density dependent. A fixed j across all cutoffs is a different proposal. With $e=(2j-1)\sqrt6/(\pi\sqrt\rho)$, the expansion gives $H-f=-8e/5+(18-24j)/(\pi\rho)+O(\rho^{-3/2})$. Balance requires $e=15/(4\pi\rho)+O(\rho^{-3/2})$. Thus
$$
 \pi\rho\,\delta_k\longrightarrow 3(k-6)/4 .
$$
The original prediction was (k−6)/2. An incorrect Γ factor in the second term of the [variation](clock.md) caused this failure. At 2³⁶ four of five frozen moment predictions miss .01, with only the exact k=6 zero passing. The corrected formula agrees there to .00017. At k=8 we predicted both absolute satellite cuts would pass at 2¹⁶. The actual −60.495 ppm fails the tighter one. Keep the miss. At 16 the direction even reverses and the k=8 branch has negative a. At 256 the common-cone mode is healthy at linear order, with a large excluded motion effect. All seven densities from 2¹⁶ upward have the predicted mixture and scalar signs.

## Direct readout and a restriction on the apparatus

In the constrained calculation let an independent acceleration probe add −n u to the source, with u the divergence of its polarization. Using B=1/(1−β), C=2/a, replace r by r+u only in the lapse vertex. The scalar square bracket becomes $s+(h+BM)r+Cu$. Expanding in M leaves the radiative square $(s+hr+Cu)^2/M$. After tensor and vector recombination the instantaneous coefficient, in the normalization of the [action calculation](foliation.md), is exactly
$$
 -C\big[(B-1)r-u\big]^2 .
$$
[Lean](Work.lean) verifies the split and [216 rational inversions](corner.log) test it including correlated sources. For an identical source and detector, cancellation for every probe requires u=(B−1)r. Independent variation of u violates that condition even with luminal tensors. At β=0 the minimal metric probes have u=0. A clock with a direct acceleration coupling faces a separate problem. For compact polarizations the integral of u vanishes. A proportional compensation for a body of nonzero total energy is then impossible unless B=1. This statement concerns an identically zero coefficient. Contact terms or a special source shape can make a particular separated observation vanish. Ordinary clock transfer can use metric signals without accessing u. The clock protocol does not explain how the foliation would be maintained by microscopic matter.

## Finite records can reverse the sign

For each of two independently calibrated samples let S and T be sums of n squares of unit exponential variables. These variables represent first-hit volumes in rate-normalized units. Put q=S/(S+T). Average the logarithms of the two weighted −8 means with q and 1−q swapped. This defines the [finite estimator](finiteplan.md), with the cutoff applied after symmetrizing. If endpoint log rates are φ±d, expansion gives φ−16q(1−q)d², hence effective $k=32\mathbb E[q(1-q)]$ in the mean action. Neither the log-symmetrization nor noisy weights follow from covariance. They are a controlled attack on clock selection. Equal fixed weights give exactly 8.

For n=1 the fraction X/(X+Y) for two unit exponentials is uniform. Direct integration gives $8(2-\pi/2)=3.433629...$. At infinite n the strong law and bounded convergence give 8. For finite n let $L(t)=\int_0^\infty e^{-x-tx^2}dx$. Since $(S+T)^{-2}=\int_0^\infty t e^{-t(S+T)}dt$,
$$
 k_n=32\int_0^\infty t\,[n L(t)^{n-1}L'(t)]^2dt .
$$
The [integrator](finite.py) uses log t from −24 to 28, scaling x by min(1,1/√t), cutting its scaled value at 50. For t below exp(−24), bound $|L'|\le2$. Above exp(28) use $|L'|\le\sqrt\pi/(4t^{3/2})$, $L\le\min(1,\sqrt\pi/(2\sqrt t))$. These give truncation below 10⁻¹⁰ over the cases. The scaled x tail is exponentially suppressed. The two Gaussian refinements are numerical checks. Independent Monte Carlo uses 131072 pairs per n, with a simultaneous Hoeffding band $8\sqrt{\log(3600)/(2N)}$ under the ideal iid model. [Results](finite.log) put n=5 at 5.91276 and n=6 at 6.13854. Even the simultaneous bands separate the signs. This is the first crossover on the tested grid. It does not show that laboratory gravity changes with data acquisition. The sensitivity is a liability of using the estimator in the action.

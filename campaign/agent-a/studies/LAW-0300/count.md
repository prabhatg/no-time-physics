# Can compensation suppress the vacuum source?

[Forecast](count-plan.md) · [incidence enumeration and intervals](count.py) · [results](count.log)

**Conditional result.** A local exchange rule with unit site variance can suppress the averaged source to a surface law. It also changes the correlations of nested past cones. The [LAW-0299 amplitude posterior](../LAW-0299/alpha.md) cannot simply be reused as a likelihood for this process. A pure boundary action by itself gives no bulk Einstein equation.

## One exchange, two signs

Use integer coordinates in a fixed frame. Each site sends one directed link along each of the six displacements $(1,\pm e_i)$, $i=1,2,3$. Time and spatial steps both correspond to length ℓ with unit signal speed. Assign independent centered unit-variance currents $J_e$ and put

$$
s_x=\frac{1}{\sqrt{12}}\left(\sum_{x\to y}J_{xy}-\sum_{y\to x}J_{yx}\right),\qquad S_A=\sum_{x\in A}s_x .
$$

Use Gaussian currents for the sign test. Alternatively let each site have a Poisson(1) number of events and route each independently to one of the six destinations with equal probability. The split counts $N_e$ are independent with mean 1/6. Setting $J_e=\sqrt6(N_e-1/6)$ gives the same covariance. Each event deposits $+1/\sqrt2$ and $-1/\sqrt2$ at its two endpoints. This version need not have the Gaussian sign probabilities. The one-site variance in both versions is one. No fitted continuous coefficient was introduced. The common frame, links and exact cancellation are additional dynamical assumptions.

At any finite region the interior links cancel. Let $\partial A$ count crossing links without orientation. Then
$$
\mathrm{Var}(S_A)=|\partial A|/12,\qquad
\mathrm{Cov}(S_A,S_D)=-\#\{\text{links joining A and D}\}/12
$$
for disjoint A,D. More generally the covariance sums products of signed incidences. An $L^4$ box has $6L^4$ links originating in it, $6L^2(L-1)^2$ internal links and equal outgoing and incoming cut sizes. Its variance is $L^2(2L-1)$. At fixed microscopic G and ℓ the [Einstein conversion](../LAW-0299/scale.md) would assign the rms squared-expansion amplitude
$$
\alpha_A=\frac{8\pi G}{3\ell^2}\sqrt{\mathrm{Var}(S_A)/|A|}.
$$
For $G=\ell^2$ the box ratio $\alpha_{16}/\alpha_8=0.71879529$, while independent site noise matched at size 8 predicts 1. An illustrative box of $10^{60}$ steps gives $1.185\times10^{-29}$. This rule would severely suppress late-time fluctuations. It cannot account for a nonzero mean acceleration. The large box is an illustration, not a measured cosmic four-volume.

At fixed physical side R, $L=R/\ell$. Holding G fixed while varying density $\nu=\ell^{-4}$ gives asymptotic $\alpha_A\propto G\nu^{3/8}/\sqrt R$. Varying G with $G=\ell^2$ instead gives $\alpha_A\propto\nu^{-1/8}/\sqrt R$. Independent unit site noise has constant amplitude in that second convention. If an independent volume source contributes a fraction f of the site variance, the box factor inside the square root becomes $f+(1-f)(2/L-1/L^2)$. For $G=\ell^2$ the large-volume floor reaches the old comparison amplitudes .14162 and .0080265 at f approximately $2.858\times10^{-4}$ and $9.179\times10^{-7}$ respectively. These are amplitude conversions. Exact compensation needs protection against uncorrelated defects.

## Two past-cone challenges

Take the graph cone with time slices $t=0,\ldots,L-1$ and spatial Manhattan radius $L-1-t$. Include the entire interior. This is a test shape using causal inequalities, including sites of both parities, without imposing reachability by exactly null hops. At radius d the number of sites is $B(d)=(4d^3+6d^2+8d+3)/3$ by counting signed triples with at most d total absolute displacement. The total is $L^2(L^2+2)/3$. Each incoming link to an interior time slice starts in the cone. Incoming cut links therefore number $6 B(L-1)$, all at the base. Outgoing cut links have the same count. The variance is exactly $B(L-1)$, giving a large-L variance per site of $4/L$ to leading order.

For two nested cones with the **same base time** and apex times differing by at least two steps, every outgoing cut link of the smaller cone ends inside the larger. Only the incoming cut at the common base contributes to both. The covariance is half the smaller variance. For lengths 8 and 16 the variances are 575 and 4991, covariance 287.5. Thus for Gaussian fluxes the regression of later integrated source on earlier source has slope 1/2. Independent shell increments as in [LAW-0299](../LAW-0299/response.md) would give 1. The regression of the corresponding mean densities includes the additional ratio of the two region sizes.

**Failed exploratory control.** Translating an entire cone by two time steps also moves the base. An initial check assuming zero covariance failed. Earlier outgoing links crossing into the later base have the opposite sign there. The corrected covariance for $L\ge3$ is $-[B(L-2)-B(L-3)]/2$. The script checks both constructions by direct enumeration through eight layers.

## Independent clock and distance comparisons

For two equal disjoint $L^4$ gates sharing one face, adjacent in time, there are $6L^2(L-1)$ joining links. For gates adjacent along one spatial axis there are $2L^2(L-1)$. After normalizing by the single-gate variance their correlations are respectively $-(L-1)/[2(2L-1)]$ and one third of this. Duration in the first test is counted in supplied clock steps. The second uses a calibrated translated spatial mask at synchronized times. Neither supplies an absolute unit. For centered bivariate Gaussian records of correlation ρ the opposite-sign probability is $1/2-\arcsin(\rho)/\pi$ by the angular measure after whitening.

| L = 8 | ρ | Opposite probability | Pairs n | Reject white if opposite count ≥ | Size | Power |
|---|---:|---:|---:|---:|---:|---:|
| Temporal | −7/30 | .57496333 | 1748 | 979 | $2.7981\times10^{-7}$ or less | .90028 |
| Spatial | −7/90 | .52478246 | 16065 | 8350 | $2.8269\times10^{-7}$ or less | .90002 |

Choose one primary statistic before acquisition. The numerical search proposed thresholds. Arb checks the binomial probabilities for independent, identically prepared pairs with nonoverlapping link sets between trials. The null has independent white action matched in single-gate variance and hence opposite-sign probability 1/2. This is an ideal **simulator** design using signed residuals of a linear response. No direct vacuum-action detector is established. A differential readout of shared link noise produces exactly these anticorrelations. Inject independent pre-gate standards, translate by an extra site to remove contact links and retain rejected starts and silence. If the physical signal and detector use the same noise, record statistics cannot decide which creates the effect.

## What survives the physical audit?

* **Variation.** The sum of the divergences alone is a boundary term. Changing only interior currents with fixed boundary cannot change it. A genuine local response example couples a probe field by $I[h]=\sum_x h_x^2/(2\kappa)-\sum_x h_xs_x$, giving $h_x=\kappa s_x$. This adds a susceptibility and an external current law. It proves that a local scalar can respond, without deriving a conserved stress tensor or a covariant gravitational action. If currents themselves depend on h the variation changes.
* **Lorentz symmetry.** The six null directions select a frame. A nontrivial locally finite translation- and Lorentz-invariant random graph of point events in unbounded Minkowski space cannot have positive finite mean out-degree in the rest-frame-free law viewed from a typical event. Otherwise normalize its expected outgoing displacement measure to a probability. A boost rescales a light-cone component by any positive factor. Disjoint dyadic shells of its absolute value would all have equal probability, forcing that component to vanish almost surely. Repeating for both signs and all axes forces zero displacement. A preferred matter frame, finite boundaries or an infinite neighborhood changes the premise.
* **Gravity.** The variance suppression is kinematic until a physical source coupling is justified. Even with that coupling, an underlying fundamental metric with the same exchange graph reproduces every reading. The result narrows which fluctuation mechanisms can be tested and leaves the origin of geometry open.

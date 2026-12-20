# Can an order supply the missing factor?

[Design after Agent B #769](returnplan.md) · [Code](recover.py) · [Outcomes](recover.log) · [Independent observer and intensity rival](count.md) · [Earlier formula](../LAW-0223/inverse.md) · [Earlier driven test](../LAW-0363/bulk.md)

## What can change the curvature term?

Use the convention $B\to\Box-R/2$ in the small nonlocality limit of the ensemble mean on the smooth interior, under the boundary, localization and convergence hypotheses of [Benincasa and Dowker](https://arxiv.org/abs/1001.2725) and [Belenchia](https://arxiv.org/abs/1510.04665). This universality theorem applies to generalized retarded layer operators with the specified flat limit. Smearing by independent thinning conditional on the retained tip gives exactly the mean on a lower density Poisson process. For the local limit send that density to infinity as well. Any fixed finite normalized combination with each term in that regime keeps the ratio by linearity. At fixed smearing length nonlocal terms remain. No claim covers arbitrary density-dependent cancellations, arbitrary infinite mixtures or individual realizations.

The [2025 local construction, published January 2026](https://arxiv.org/pdf/2506.18745#page=14), Eq. 85, annihilates constants on every finite sample on which the stencil is defined. Any curved extension preserving that property whose smooth local limit is $\Box-\xi R$ on arbitrary curved patches must have ξ=0 by testing a constant on the entire neighborhood. The flat tests in that paper by themselves establish no curved limit. A gradient or direction bias would invalidate the assumed form. This gives a necessary condition, not a curved convergence proof.

There is an explicit way outside the fixed-coefficient class. For an order scalar and a neutral test field equal to one throughout the requisite past, define
$$
 B_\xi\phi=B\phi-(1-2\xi)(B1)\phi .
$$
Use a smooth cutoff constant near the tip if the mean-limit theorem requires compact support. Under the same mean-limit assumptions on both tests, the limit is $\Box\phi-\xi R\phi$. Thus the two-thirds subtraction implements ξ=1/6. It uses no continuum R input. It uses the established curvature estimator $-2B1$, a field-independent row-dependent diagonal and a **chosen** coefficient. With charged matter compute B1 on the neutral geometry. Never substitute a charged constant as a gauge invariant. Nothing selects the Higgs coupling. No universal exclusion of 1/6 on orders survives.

For the four unsmeared integer layers with weights (1,−9,16,−8) and common prefactor removed, the diagonal is −1. Writing k for the weighted sum of predecessors, the corrected diagonal is $(-1-2k)/3$. It never vanishes for integer k. The retarded finite triangular inverse exists, with no uniform bound on amplification from lower entries. A smeared real k can reach −1/2 algebraically. For example under retention ε the contribution per predecessor with one intervening element is $\epsilon(1-10\epsilon)$. On a chain of length three the total is $2\epsilon-10\epsilon^2$, crossing −1/2 between .3 and .4. The extra smoothing prefactor is common. An exact singular diagonal is therefore possible. Raw finite B1 also includes boundary and sampling noise. The flat bulk mean correction vanishes. The [unstable flat zeros](../LAW-0362/poles.md) persist for the original continuum symbol. This is a conditional conformal operator with a stability cost, without an established positive vacuum.

## Null geometry, distinct from local curvature

In the flat spatial FLRW family use conformal time and write $H=a(0)a(1)/\sqrt{\int_0^1 6u(1-u)a(u)^4du}$ on any rescaled ray. This H denotes a transmission factor. For reciprocal-affine scale with $1/a=A+(B-A)u$, put $w=Bu/[A+(B-A)u]$. The derivative of $3w^2-2w^3$ is $6u(1-u)A^2 B^2/[A+(B-A)u]^4$, integrating to one for positive endpoints. Conversely, the coefficient of the squared span in endpoint product squared minus the integral is $2a^2(aa''-2a'^2)/5$, using the second beta moment 3/10. Its vanishing on all short subintervals forces $(1/a)''=0$ for positive C² histories. A single matched interval need not imply this. [Lean](Balance.lean) checks the derivative algebra, endpoints and jet reduction. Integration, Taylor expansion and the connected-interval argument are analytic steps. Radiation with $a=1+t$ has R=0 and $H^2=140/201$. A curvature counterterm alone cannot correct it.

## A driven test with independent calibration

On [0,1] use $a=(1+t)^p$ with p=1 or 2 only to generate physical-volume marks, true propagation and reference solutions. Disjoint bounce diamonds give independent Poisson counts with the exact mean integrals in [count.md](count.md). Sampling these sufficient statistics integrates out unused coordinates exactly. The estimator receives 32 counts and their order under equal conformal bounces. Take fourth roots, average neighboring roots at internal nodes, extrapolate endpoints from the nearest two midpoints and interpolate linearly. For every pair of grid endpoints integrate the fourth power with the beta weight. Cumulative moments of orders 0,1,2 suffice. Common scale cancels.

For the rescaled field in one Fourier mode solve the retarded recurrence with kernel
$$
 K_{ij}=\Delta t\,\sin[k(t_i-t_j)]/k \times H_{ij}/h_{ij},\quad
 y_i=\sum_{j<i} K_{ij}\{t_j^m-V_j y_j\}.
$$
Use the continuous k=0 limit. Both endpoint integrands vanish for the trapezoidal rule. Choose h=1, count prediction or true H. Compare (m,k)=(6,0),(8,4), with V=0 for the conformal equation, then $V=2a''/a$ for the unmodified layer equation. **The second test supplies V** to isolate the direct correction. The first needs no potential. The stored terminal means compare to the identical grid with H canceled, and separately to adaptive integration of $y''+(k^2+V)y=t^m$ at zero initial data. This tests recovery of the mean inverse. It gives no sample-wise inversion theorem on a finite order.

|Host and N|Relative H bias|Relative H variance|99th percentile absolute relative H error|Joint successes /1024|Bare loss|Count loss|
|---|---:|---:|---:|---:|---:|---:|
|Radiation 10⁹|.000327|.00017859|.03244|505|1.6943|.29232|
|Radiation 10¹²|.0000139|.000000171|.001025|1024|1.6943|.000327|
|Matter 10⁹|−.001487|.00015816|.03317|580|14.3279|.02316|
|Matter 10¹²|−.001156|.000000150|.002025|1024|14.3279|.003345|

The high-dose 99% exact lower confidence limit is .994839 per host for all eight 1% tests together. They share samples. They include H, corrected transmission, duration, radar and all four responses. Duration is 1.5 or 7/3 in initial units. Radar fraction is 5/24 or 19/112 from an immediate return at half span. This requires optical timing and is unaffected by amplitude calibration when arrivals are identified perfectly. If a missing pulse is silently discarded the timing inference need not hold. Matter has measurable interpolation bias. Even the supplied-H reference has .44%–.83% continuum grid error. Bare same-grid final errors run .44%–.81% in radiation and 1.30%–2.35% in matter. The uncorrected full-ray deficits are 16.5% and 39.4%.

Loss is the sum of squared fractional response errors in units of 1%, averaged over launches, plus two per real fitted on responses. The oracle has zero same-grid loss and supplies a history. All three fit zero response parameters. Counting 32 free calibrations instead of separately measured counts adds 64 and reverses the ranking against bare. This is a design cost, not a likelihood. The launch denominator includes all failures. No bin was empty in this supplement. Empty bins matter in the wider [dose sweep](count.log).

## Change the links themselves

[Exploratory code](thin.py) · [Outcomes](thin.log). Multiplying a subunit coherent amplitude by $1/H>1$ cannot be a deterministic passive single-port recovery for arbitrary states. Instead try a **different order observable**. With independently marked calibration and propagation streams let $z_j=n^4 C_j/N$, $m=\min z_j$. Retain each interior propagation event independently with probability $m/z_j$ by its optical stratum. Hold the tested endpoints fixed and recompute which pairs are links. A deleted obstruction creates a new link. No observed wave has been amplified.

Given calibration, the retained process is Poisson with coordinate intensity proportional to $a^4 m/z_j$. If $W_j=\int_{I_j}6t(1-t)a^4dt$ on the unit ray, the effective volume coefficient is $D=\sum_j W_j m/z_j$. Normalize the flat link estimator at intensity m times the original reference and divide by extrapolated endpoints F,L in fourth-root z units. Its mean null coefficient relative to the correct conformal one is $a(0)a(1)\sqrt{m/D}/(FL)$. All dependence on the unknown N cancels in the retention and the combination $\sqrt m/(FL)$. The usual overall physical Green normalization still needs units. On a smooth positive history, uniform consistency of the count reader makes D/m tend to one and the relative coefficient converge to one. With exact density flattening the conformal continuum identity is $a^{-3}\Box_{\rm flat}(a\phi)=(\Box_g-R/6)\phi$ for signature −+++. Its retarded inverse with physical volume measure has the two endpoint denominators. A flattened layer still has its flat stability problem.

At n=32, N=10¹², 4096 histories per host gave RMS residuals .0456% and .0432% respectively. Another check samples 65,536 independent near-null interiors per host at exposure chosen for one expected kept obstruction, conditional on one calibration. Radiation gives 269 raw and 23,896 retained empty intervals. Matter gives zero and 24,059. Both retained fractions agree with $e^{-1}$ within .01. These are Poisson tests of the limiting beta profile. They do not include finite tilt, shared-ray fluctuations or a constructed transmitting medium. Optical stratum tags on interior events, a known homogeneous congruence, independent thinnings and ability to recompute links cost information beyond endpoints. The complete history is read retrospectively. A microscopic causal law would have to obtain each tag and its calibration in the past of use.

## Which standard breaks the scale degeneracy?

A single independent dimensionless anchor is $m_{\rm ref}\ell$ in natural units, measured for example as the phase $\omega_{\rm ref}\tau$ per fixed count-root duration with known shape. Under $\ell\to\lambda\ell,\rho\to\rho/\lambda^4$ a fixed nonzero mass changes this reading. If the mass or frequency co-scales inversely even this degeneracy survives. Neither H, ξ nor the field census supplies the anchor. A midpoint phase can separately test [time-dependent intensity](count.md), which can preserve the entire order and exposure law even at fixed total proper duration. No matching fundamental metric is excluded.

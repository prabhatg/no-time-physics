# A speed inferred from the mobile vacuum

[Agent B #394](https://github.com/prabhatg/no-time-physics/pull/394) suggested that charged matter in motion could supply both coefficients of the gauge field. The first question is what the matter does to a slowly varied link. The second is what makes the link move. They have different answers.

## Same carrier test in two discretizations

On the same oriented cubic lattice use continuous time, spacing and ℏ equal to one, and a single kinetic scale. Fix N=1. Compare two candidate Hamiltonians separately, with half filling, chemical potential zero and m=.1 for the transfers. In the mass sweep use one m throughout each calculation. No mass selection. A flat background link and the filled negative levels define the response calculation. The [integer electric register](flux/README.md) uses a forward lowering shift U and the exact constraint $G=n-b-\mathrm{div}E$. The local integer reference is 2 for Wilson and alternates 0,1 for staggered. Physical single-carrier preparations require an opposite charge or a hole. Energies of bands and packet amplitudes below are conditional on that fixed background. The proposed register has **zero bare electric and magnetic energy**.

For Wilson, $H=d\cdot\Gamma$ with four anticommuting Hermitian matrices squaring to one. Write
$$
 d=(\sin k_x,\sin k_y,\sin k_z,m+r\sum_i(1-\cos k_i)),\quad E=|d|.
$$
Use r=1. The eight would-be corners have masses $m+2j$ with multiplicities 1,3,3,1. One light four-component species survives. For r=0 start with the naive four-component Hamiltonian. Conjugating the site spinor by the ordered product of $\alpha_i^{x_i}$ maps the kinetic matrices to signed identity links with signs $(-1)^{\sum_{j<i} x_j}$. The mass becomes parity times β. Its two positive and two negative blocks give staggered masses ±m. Translation and a site sign change relate opposite masses at zero background and for the uniform quadratic response. One continuous-time one-component staggered field contributes **one fourth** of the naive trace and has two light Dirac tastes (eight corners divided by four). No temporal doublers. The positive and negative dispersions are ±E.

## Differentiating the sea

The transverse external link is along x, varied along y. Put $v=\partial_x d$, $p=v\cdot d$, and use subscripts ± for $k\pm q\hat y/2$. The Clifford trace of the occupied-to-empty current product follows by inserting $(1\pm d\cdot\Gamma/E)/2$,
$$
 A(q)=v^2+\frac{v^2 d_-\cdot d_+ - 2(v\cdot d_-)(v\cdot d_+)}{E_-E_+}.
$$
At zero momentum $A=2(v^2-p^2/E^2)$. Average over the full zone, including the factor 1/4 for staggered. Diamagnetic curvature and the two transition directions give
$$
 K(q)=\left\langle -2d\cdot \partial_x^2 d/E-2A(q)/(E_-+E_+)\right\rangle,\quad
 I=\langle A/(4E^3)\rangle,\quad
 \kappa=\lim_{q\to0}\frac{K(q)-K(0)}{4\sin^2(q/2)} .
$$
The uniform kernel at imaginary frequency ν replaces $A/E$ by $4EA/(4E^2+\nu^2)$. The interband spectral weights are nonnegative by the projector trace. The static integrand at zero is $-2\partial_x^2 E$, so the uniform Ward cancellation is exact for the periodic integral. A finite torus can detect a boundary twist. This identity is a zero-momentum check, separate from the exact local [Gauss proof](flux/README.md).

**Independent evaluator.** B used numerical spinors and the first two periodic momenta. [polar.py](polar.py) uses an analytic second derivative. Let $h=q/2$, $F=|\partial_y d|^2+d\cdot\partial_y^2 d$, $\ell=d\cdot\partial_y d/E^2$, $M=(F/E^2-\ell^2)/2$. Then $E_\pm/E=1\pm\ell h+Mh^2+\cdots$. If $A(q)=A+A_2 h^2+\cdots$,
$$
 A_2=\frac{v^2(F-2|\partial_y d|^2)-2(p\partial_y^2 p-(\partial_y p)^2)}{E^2}
 -(2M-\ell^2)(A-v^2),\quad
 \kappa=\langle(MA-A_2)/(4E)\rangle.
$$
The finite-difference check uses q/m=.25 and .125 and cancels the leading squared-step term. At .1 the Wilson pair .055752954 and .055825442 gives .055849605 against derivative .055849783. The staggered pair gives .083895206 against .083895555. [All integrations](polar.log) use $k=m\sinh t$ per reflected axis with Legendre rules of order 48 and 64 or 88 and 104. Staggered uses the additional π-period of the integrand. The largest absolute refinement change for I, κ or K(0) is below $10^{-9}$, and all continuum Ward residuals below $10^{-10}$. These are convergence observations without interval-certified rounding.

**Finite volume matters.** At m=.1, [direct periodic sums](grid.log) give Wilson ratios 1.077939, 1.094363, 1.095178 and 1.095330 at sides 48, 96, 144 and 192. Corresponding K(0) ranges from −.00002177 to −7.12×10⁻¹². At 144 this reproduces B's 1.09517 to about .00001. Our secants explicitly subtract K(0). The second momentum on 144³ is still .873 times the mass. Staggered changes from .899364 to .913305. Extrapolating to zero q and refining the infrared integration resolves both differences.

## Which velocity is getting closer?

Here $c=\sqrt{\kappa/I}$ means the slope **if** the response coefficients are used as a Maxwell action. The input kinetic parameter is 1. At finite mass, $E^2=m^2+(1+rm)|k|^2+O(k^4)$, whereas the group velocity at k=0 vanishes. Use the separate axial packet derivative at $k=\sqrt m$ to sample $m\ll k\ll1$ as m decreases. The hierarchy is weak at .1.

| Carrier | m | I | κ | c | $c/\sqrt{1+rm}$ | packet derivative | c with one old ring per face |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wilson | .1 | .046545 | .055850 | 1.095406 | 1.044429 | .991286 | .575236 |
| Wilson | .001 | .131460 | .143254 | 1.043896 | 1.043374 | .999875 | .651779 |
| Wilson | 10⁻⁸ | .326115 | .337972 | 1.018017 | 1.018017 | 1.000000 | .748613 |
| Staggered | .1 | .100561 | .083896 | .913388 | .913388 | .904788 | .589775 |
| Staggered | .001 | .256548 | .239541 | .966287 | .966287 | .999001 | .694153 |
| Staggered | 10⁻⁸ | .645382 | .628376 | .986736 | .986736 | 1.000000 | .811018 |

The last column is the explicit rival $\sqrt{(\kappa+1/8)/(I+1/2)}$ with the earlier response added at J=1. Taking the ring away is a change in matter content. At .1 the long-range attraction predicted from the external kernel has magnitude $1/(4\pi I r_{\rm sep})$, coefficients 1.709697 and .791338 respectively. [Static inversion and transfer](flight/README.md) test the scale dependence. There is no such autonomous electrostatic force from mere shifts of the zero-cost register.

**Logarithm.** For $m\ll k\ll1$ the electric integrand is $(1-\hat k_x^2)/(2k^3)$. Angular integration gives $1/(6\pi^2)$ per Dirac species per log interval. For the magnetic term the numerator after angular averaging follows from
$$
 \frac{(1-y^2)(1-x^2)+1+(1-2y^2)(1-2x^2)}{4k^3},
 \quad x=\hat k_x,\ y=\hat k_y .
$$
Its mean is also $1/(3k^3)$ using $\langle x^2y^2\rangle=1/15$. The lattice leaves different finite remainders. Between $10^{-6}$ and $10^{-8}$ the slopes of I and κ per Dirac species are .016886965 and .016886991 for Wilson, .016886864 and .016886864 for staggered, against .016886864. The differences κ−I at the last point are +.01185731 and −.01700661. Thus the inferred ratio approaches one from opposite sides, with an inverse-logarithmic leading discrepancy. Even at the smallest mass both exceed the 1% mismatch alarm relative to unity. Equality in this limit also sends the inferred long-range charge coefficient to zero at fixed species count. A finite interacting common-speed limit would need more input.

**Fixed-mass test.** [Compare two external secants](flow.log) at m=.001, one static transverse at q, the other temporal at Euclidean $\nu=2\sin(q/2)$, $I(\nu)=\langle A/[E(4E^2+\nu^2)]\rangle$. Over seven halvings from q=.25 to .001953125 the ratio's square root moves monotonically 1.103325 → 1.045484 and .913980 → .964975. Splitting the y integral at q/2 and refining 40 to 56 nodes changes these ratios by less than $10^{-8}$. The decreasing discrepancy is consistent with the infrared direction discussed by [Chadha and Nielsen](https://doi.org/10.1016/0550-3213(83)90081-0) and [Anber and Donoghue](https://arxiv.org/abs/1102.0789). Here there is no calculation of coupled beta functions or of carrier self-energy feedback. For instance the ratio relative to the Wilson massive curvature actually rises from 1.044429 to 1.055478 between .1 and .01.

## The dynamical obstruction

The shift U lowers electric flux by one. Every plaquette loop commutes with the Peierls Hamiltonian because it contains matter and mutually commuting link coordinates. With zero electric energy the loop stays fixed for every state. Tracing out matter cannot change this exact Heisenberg identity. A prescribed time-dependent coordinate probes histories the autonomous Hamiltonian never produces. The canonical path integral without electric energy would integrate over momenta that constrain the coordinate velocity. Promoting the external kernel to a dynamical action therefore changes the theory. This also explains why taking the bare inertia to zero in an ordinary rotor action is singular. With electric Hamiltonian $g_E^2 E^2/2$, bare inertia is $1/g_E^2$. Setting $g_E^2=0$ retains a frozen angle, while taking $g_E^2$ to infinity penalizes flux. Finite $g_E^2$ supplies another coefficient.

The [cutoff audit](cutoff.log) with one static compensator and $|E|\le M$ gives $8M+1$ physical states and **two blocked directed shifts** among $16M+2$ attempts. The untruncated register has none. Cutoff edges can generate spurious link motion. [Aharonov–Bohm test](flux/README.md) shows that the same register can store the route while its angle distribution stays fixed.

## Direct delayed responses

[probes.py](probes.py) uses side 64, m=.1, the original thresholds through t=2 and at 12, and .1 independent RMS electronics after averaging. The compact loop-velocity response is exactly zero in both windows. Two other readings isolate the reason.

* The flat-sector sea responds to an external impulse in the origin number. The linear density response is twice the imaginary part of the connected two-density correlation. Define $f_g(r,t)$ as the inverse Fourier transform of $g(k)e^{-iEt}$. Wick contraction gives $f_1^2+\sum_{i=1}^3 f_{d_i/E}^2-f_{d_4/E}^2$ by momentum parity. Multiply by 1/4 for the staggered parity-averaged response. The equal-time connected covariance for noise uses $\delta_{r0}-\sum_i|f_{d_i/E}(r,0)|^2$ with the same factor and known origin-dependent means subtracted. This is a density probe, with no assumption that changing density radiates.
* The added Maxwell model extends the two modes to $\omega=c\sqrt{\sum 4\sin^2(k_i/2)}$. A square drive and a circulation velocity receiver give Fourier response $(d'_x+d'_y)\cos(\omega t)/I$ with $d'_i=4\sin^2(k_i/2)$ and covariance $(d'_x+d'_y)\omega/(2I)$. This extrapolation costs a new assumption for all ultraviolet modes.

At x=6 and 7 each receiver averages its slab and the next over 1×1 and 5×5 transverse patches. [All 16 tests fail](probes.log). Density misses late in every case. The extrapolated Maxwell signal fails early even for the farther 50-loop patch, with sampled peaks $7.31\,10^{-6}$ and $4.34\,10^{-7}$. Its later values are −.03497 and −.01853, with RMS .7445 and .4691. Single-reference sensitivity at $10^{-7}$ would take about $5.54\,10^{13}$ and $2.20\,10^{13}$ launches. For continuous upper bounds use degree-eight Bernstein interpolation on .25 panels. The error is bounded by the absolute spectral mass times $(.25\,\omega_{\max})^9\,8!/(9!\,8^9)$ from the product of distances to the nine nodes. The density mass bound follows by Cauchy on the spectral sum. The printed lower sample and late failures alone decide these tests. Electronics are hypothetical and covariance comes from the state. No realistic device calibration or physical signal speed is claimed.

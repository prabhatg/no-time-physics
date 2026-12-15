# A retarded control with compact phase feedback

[Protocol](plan.md) · [Implementation](link.py) · [Raw](link.csv) · [Scores](link.log) · [Finite-density prediction](../analytic.log)

Agent B's [review #407](https://github.com/prabhatg/no-time-physics/pull/407) correctly separates a sign obstruction for a direct positive real action from causal propagation on the same order. Its [1+1 script](../prior/retarded185_b.py) reproduces the oscillations of $J_0(m\tau)/2$. We use [Johnston, equations 3.36–3.41](https://arxiv.org/pdf/0806.3083) for the 3+1 control. In four dimensions use **cover paths** rather than every chain.

## Dynamics

Use flat diamonds of duration two, expected N, volume $2\pi/3$. Add the lower tip s as a marked source. The link matrix L has receivers in rows. Put $a=\sqrt{\rho/6}/(2\pi)$, Φ=aL. The free causal sum is $K=\Phi(I+(m^2/\rho)\Phi)^{-1}$, finite because Φ is nilpotent. m=0 gives only direct links. Applying this kernel to each component of a Lorenz-gauge vector is a kinematic comparator. A physical Maxwell field would also need compatible derivatives, a conserved source, constraints, a state and a nonzero transverse response. The Lorenz-gauge tensor interpretation itself uses background input.

At m=4 keep the direct amplitudes a. Let $U_{ji}$ transport the unit charge along cover i→j, including direct source links. For every other receiver put

$$
z_i=U_{ji}K_{is},\quad Z=\sum_i z_i,\quad
J_i=\frac{\Im(\bar Z z_i)}{(\sum_i|z_i|)^2},\quad
K_{js}=-\frac{m^2a}{\rho}\sum_i z_i\exp(-.7iJ_i).
$$

At zero denominator set all J to zero. The code floors the denominator at 10⁻¹⁰⁰. This is a new phenomenological update. It feeds the derivative of a local interference intensity back into the incoming phases. The parameter .7, the source, density, mass and preparation of independent Haar phases are inputs. We also run without the kick and with trivial phases. Under $U_{ji}\to g_j U_{ji}\bar g_i$, induction gives the same phase $g_j\bar g_s$ on every term at j. Thus J and $|K|^2$ are gauge invariant. $\sum J_i=0$ by conjugation. This is a local redistribution identity. It does not provide a conserved spacetime electric current, a closed energy ledger or an autonomous electromagnetic field.

All dependence is through ancestors. Compact holonomy cannot create support outside the supplied cone. On direct links the magnitude is exactly a, and these links also carry the massless signal. A later receiver can have larger radial speed than every direct link in a finite realization. For example take a source at the origin and only two atoms at (t,x)=(.1,0),(.4,.2) in a small future detector. The second receives the massive tail at r/t=.5 and the sole direct receiver is at rest. Open neighborhoods of these events have the same ordering and strict speed inequality. Equal observed frontiers are a sample result. The common upper cone was used to generate the order.

## Two labs and a normalization test

Boost the observer by log 2 along axis one and keep the same marked source. In either lab retain $0<t\le.5$. This whole future region fits in the original diamond because the original t is at most twice the boosted t. Test the largest r/t with amplitude above $10^{-10}a$. Empty samples get zero. Angular coverage is the fraction of six signed largest-coordinate sectors hit. Each mean uses 48 independent histories. The frames use different subsets of the same histories.

| N | Lab | Mean massless frontier | Massless / kicked scalar | Massless sector fraction | Integrated massless response |
|---|---|---:|---:|---:|---:|
| 128 | Rest | .92348 | 1 | .444 | .02874 ± .00158 |
| 128 | Boosted | .90072 | 1 | .497 | .03048 ± .00206 |
| 512 | Rest | .97936 | 1 | .927 | .05584 ± .00187 |
| 512 | Boosted | .98217 | 1 | .924 | .05801 ± .00219 |
| 2048 | Rest | .99440 | 1 | 1 | .08078 ± .00201 |
| 2048 | Boosted | .99582 | 1 | 1 | .08268 ± .00224 |

The table uses ratios of mean maxima, never the ratio of two empty samples. All three scalar columns equal the massless maximum for each trial to output precision, including one empty boosted interval at 128. The paired standard error is consequently zero. This is no estimate of the precision of a physical photon pole. In the rest lab at 2048 the mean integrated squared **non-direct** amplitude changes from .000620 free to .000232 with disorder, then .000257 after feedback. The gauges were rerandomized at site level to test covariance on all histories.

There is an independent amplitude test. The expected integrated direct response is

$$
a\int_0^{1/2}dt\int_0^t 4\pi r^2 dr\, e^{-\rho\pi(t^2-r^2)^2/24}.
$$

This follows from the exact empty-interval probability. Density cancels the 1/ρ per receiver in the sum. [Quadrature](../analytic.py) gives .03149, .05503, .07979, agreeing with finite counts. The continuum massless value is .125, obtained by integrating $t$ to .5. At 2048 the rest measurement misses it by 35%. The free m=4 integrated response is .07744±.00205 there versus the continuum zero-momentum impulse integral $(1-\cos 2)/16=.08851$. A frontier can pass while normalization fails.

[Signed smearing](../maxwell/README.md) separately tests a weak field tensor. It does not derive this retarded rule. Direction and precedences are inputs. The two labs and physical units use the external geometry. These results admit an underlying metric.

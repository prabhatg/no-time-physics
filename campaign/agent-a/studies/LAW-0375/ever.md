# Can an everpresent vacuum walk determine a matter coupling?

[Pre-score prediction](everplan.md) · [Calculation](ever.py) · [Arb enclosures](ever.log)

**Answer for the tested dynamics.** An unsmoothed Gaussian action walk divided by cone volume cannot be the actual energy density of the same homogeneous canonical scalar that moves the masses, if changing those masses is its only energy exchange. This failure holds for every finite coupling under the regularity conditions below. Reading the walk as a separate source instead leaves the matter coupling free. Even a complete action record can be insensitive to total event intensity when some events carry zero action. These conclusions do not cover arbitrary quantum growth laws.

## What the older calculations leave open

[0331](../LAW-0331/cosmology.md) used an endpoint-conditioned covariance on a reference geometry. [0332](../LAW-0332/cosmology.md) evolved the cone and expansion together. Its named pure A=.7 walk had no survivors in either 4096-history ensemble and the small pure A=.01 example missed distances. Keep both failures and the unresolved sampling uncertainty of its additive model. [0350](../LAW-0350/data.md) separately tested an endpoint-conditioned smooth model against Pantheon+ and DESI DR2. Its best relative mean profile likelihood on the grid was about .00708. The following calculation uses none of those likelihoods. It tests whether a proposed matter sector can even carry the varying energy.

[0354](../LAW-0354/ward.md) already excludes four-volume white scaling for a positive, conserved, Poincaré-invariant vacuum stress spectrum without a zero atom, under its specified smearing. [0358](../LAW-0358/theorems.md) retained G, Λ and event density as inputs. A growing cosmological cone evades the flat vacuum assumptions. It still needs energy conservation.

## A bound on all rises, even between falling episodes

Let $N=\ln a$, $x=\phi'/M$, with prime denoting $d/dN$, M the fixed reduced Planck mass and h the Einstein metric. Use an expanding homogeneous universe, a regular canonical scalar with time-independent potential, and species with $\partial_\phi\ln m_i=d q_i/M$. Assume the only exchange is through these masses, with matter continuity source $d q_i x(\rho_i-3p_i)$ per e-fold. Set $\rho_c=3M^2H^2$ and $g=d\sum_i q_i(\rho_i-3p_i)/\rho_c$. Conservation requires
$$
\frac{\rho_\phi'}{\rho_c}=-x^2-gx=\frac{g^2}4-(x+g/2)^2 .
$$
The derivative acts on the numerator alone. Hubble friction costs more than a linear matter transfer can supply at large field speed. Equality requires $x=-g/2$ pointwise. No slow roll, sign of the potential or monotonic field trajectory is needed.

Use **fixed** reference $H_*$, $\rho_*=3M^2H_*^2$, and $X=\rho_\phi/\rho_*$. On $1/2\le a\le1$, assume $H^2\le4H_*^2$ and $|g|\le |d|Q$. Then for **every ordered partition** of that interval or a subinterval,
$$
\sum_j (X_{j+1}-X_j)_+\ \le\int (X')_+dN\ \le B=(dQ)^2\ln 2 .
$$

|Absolute d|Q|Upper budget B|Necessary absolute d for even one +.01 rise at this Q|
|---:|---:|---:|---:|
|10⁻⁶|.28|5.44×10⁻¹⁴|.42897|
|10⁻⁶|1|6.94×10⁻¹³|.12011|
|2.44×10⁻⁶|1|4.13×10⁻¹²|.12011|

The entries are conditional scales. The last d is a rounded long-range example from 0374. The local equivalence-principle constraint cannot be assigned to unseen dark charges. Q bounds the entire trace weighted sum. A separate energy supply would have to contribute at least $.01-B$ in positive integrated energy per reference density over the rising interval. An inferred dark energy density obtained by subtracting an assumed $a^{-3}$ matter law can increase even when this bound holds for the **actual** scalar. A rolling potential alone is also distinct from kinetic plus potential energy. A separately conserved exact vacuum with $p=-\rho$ is constant.

## A finite probability test and a continuum obstruction

Specify a Gaussian process in physical past-cone volume V, with zero initial action, independent increments of variance $A^2V_*\Delta V$, and a constant added density L. Test $X=L+S(V)/V$. Fix $V_*$ before drawing the history. In $u=V_*/V$ its covariance is $A^2\min(u_i,u_j)$, hence the increments on nonoverlapping u cells are independent. The signs reverse as the universe expands. Conditioning only on the value at fixed u=1 leaves increments on [1,2] unchanged. An actual random terminal volume would require another analysis.

Consider histories traversing **the entire fixed interval** from u=2 down to 1 during the above expansion window. For n equal u cells the chronologically signed increments have independent Gaussian laws with standard deviation $s=A/\sqrt n$ under the original volume process. If the geometry responds to the walk, we bound the **joint probability** of traversal, the expansion and charge conditions, and matching at the n+1 points. This only uses that the joint event implies a necessary event on the predetermined process. No independence after selecting surviving geometries is assumed.

For exactly k positive increments the negatives cost a probability $2^{-(n-k)}$. Bound the density of the positive increments by its maximum and integrate over their simplex of volume $B^k/k!$. With $t=\sqrt{2/\pi}\,B/s$ this gives
$$
 P_{\rm joint}\le\min\left(1,2^{-n}\sum_{k=0}^n {n\choose k}\frac{t^k}{k!}\right)
 \le 2^{-n} e^{2\sqrt{nt}} .
$$
Indeed $\binom nk\le n^k/k!$ and the sum of squared nonnegative terms is at most the square of their sum. The exponent correction scales as $n^{3/4}$. The bound tends to zero for every finite B and positive A. Adding any component of bounded negative variation merely increases the budget by that variation. For a random finite variation use the countable union over integer upper budgets. A smoothed walk, a colored process, discrete evolution with no continuous interpolation law, or a separate exchanging reservoir must be tested on its own terms.

For d=2.44×10⁻⁶, Q=1 and A=.01, the ceilings for n=16, 64 and 256 are respectively **1.526×10⁻⁵, 5.422×10⁻²⁰ and 8.637×10⁻⁷⁸**. A=.7 satisfies the same ceilings. At A=10⁻¹² and d=10⁻⁶, Q=1, the n=64 ceiling is 2.112×10⁻⁷. These are bounds on a model event, with no survey significance attached. For a uniform mismatch ε allowed at each sample, each Gaussian increment need only obey the necessary condition $Z_j\le B+2\epsilon$. Thus a separate upper bound is $\Phi((B+2\epsilon)/s)^n$. At n=64 in the A=.01 example, ε=10⁻⁴ gives 1.15×10⁻¹⁶ and ε=10⁻³ gives .02714. That particular ceiling reaches .05 at ε≈.001055. It does not prove a match is achievable.

**Geometry control.** Choose $V_*$ equal to the present past-cone volume of a flat dust plus constant reference with $\Omega_m=.315$. The reference has $\max H^2/H_*^2=3.205$ on the chosen interval. Its cone volume at a is proportional to
$$
a^6\int_0^1 \frac{u^{7/2}\,du}{D_a(u)}
\left[\int_u^1 \frac{dv}{\sqrt v\,D_a(v)}\right]^3,\qquad
D_a(v)=\sqrt{\Omega_m+(1-\Omega_m)a^3v^3}.
$$
Here u is a dummy scale-factor fraction. Using $\sqrt{\Omega_m}\le D_a\le1$ gives $V(1)/V(1/2)\ge64\Omega_m^2=6.3504$. This demonstrates a geometrically possible crossing. It neither enforces the crossing on stochastic histories nor fixes radiation-era initial data.

## Two distinct ambiguities

**Intensity.** For independent marked Poisson events of intensity r, the log characteristic function of accumulated action on a shell of volume v is $rv(\mathbb E e^{itJ}-1)$. Raise the intensity to cr for c≥1. Retain an original mark J with probability 1/c, otherwise assign zero. The whole exponent is unchanged. Coupling the histories by adding silent points preserves the action on every shell, hence any expansion update reading only those actions. This remains true with a specified position-dependent thinning factor. The script tests joint shell transforms at factors 2 and 100. Raw total counts, relations involving silent points or a growth law using every birth can distinguish the alternatives. With no silent marks allowed, rescaling symmetric unit marks by $1/\sqrt c$ keeps the second cumulant but divides the fourth by c. Thus full non-Gaussian information can recover an intensity in a specified mark family. No preferred density or fluctuation law for density follows from a variance alone.

**Coupling.** Even a prescribed event intensity and an active history do not fix a scalar force. As a restricted counterexample, take two equal-number homogeneous dust species with masses $m_0 e^{\pm d\phi/M}$ and an even stable potential. At $\phi=\dot\phi=0$ their scalar sources cancel throughout expansion. Keep any common smooth external energy history with its own conserved pressure $p_X=-\rho_X-\rho_X'/3$ and the same event rules. The background, cone counts and active history agree for all d. The same-sign short-distance scalar force relative to gravity is $2d^2$ for unscreened point probes at separations small compared with the in-medium range. Changing d from 10⁻⁷ to 10⁻⁶ changes that ratio by 100. This deliberately different matter content is a counterexample to inferring the coupling from homogeneous dynamics alone. It supplies no fit to the Standard Model, perturbations or force data.

## Literature and limits

[Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274) motivate stochastic Λ. [Zwane et al.](https://arxiv.org/abs/1703.06265) distinguish two implementations. [Das, Nasiri and Yazdi I](https://arxiv.org/abs/2304.03819) examine simulation statistics and [II](https://arxiv.org/abs/2307.13743) find a small fraction of Model 1 seeds improve the supernova fit, with difficulties for the CMB. [Moradi, Yazdi and Zilhão](https://arxiv.org/abs/2407.03395) study causal-action correlations, a reason to test independent marks explicitly. [DESI DR2](https://arxiv.org/abs/2503.14738) reports good flat ΛCDM BAO fits and 2.3σ parameter tension with the CMB. Such distances do not measure the positive variation of a specified scalar. The [November 2026 preprint on an apparent phantom crossing](https://arxiv.org/abs/2611.12792) reports potential-independent lower bounds on coupling from a reconstructed apparent equation of state. Here the bound concerns increments of actual scalar energy and a stipulated stochastic process. No historical priority or new observation is claimed.

The tested dynamics chooses neither the density field nor a dimensionless scalar charge. Operational times still require an event-rate calibration and lengths a separate spatial reconstruction. A fundamental metric producing identical records remains allowed. The enclosures cover arithmetic for fixed inputs only.

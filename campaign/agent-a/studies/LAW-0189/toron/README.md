# Flat holonomies can mimic a speed split

**A neutral shell and a dressed line disagree even with every plaquette equal to one.** In the two-flavor flat limit at L=8, T=16, axial 200, the [2,3] speed estimates are 1.01638 for the pair and .86706 for a constituent. They differ by 17.2% relative to the latter. The free low photon reference is .98739 at that constituent momentum. Under a deliberate spatial tilt the dressed estimate in the next window is .99005, within .3% of the photon reference despite the wrong input speed. A single window can therefore give false agreement as well.

These are deterministic finite-volume controls for the [main reader](../read.cpp). The local leading scalar and gauge gradients have the same normalization before tilting. At finite mass and momentum their exact dispersions have distinct cutoff corrections. At strictly infinite Wilson coupling the sampled gauge field is flat. The photon number in this test comes from the quadratic weak-field branch. There is no measured photon pole in the flat ensemble.

[Plan](protocol.md) · [Original scores](score.txt) · [T=16 extension](extension.md) · [Matched windows](windows.txt) · [Conditional prediction](predict.txt)

## The flat sector with two mobile charges

With compact U(1) and periodic lengths $N=(L,L,L,T)$, a flat connection is specified up to gauge by four angles $\alpha=(\theta,u)$ modulo $2\pi$. Choose the **principal** representative with each angle in $[-\pi,\pi)$. On each corresponding fine half-link the phase is $\alpha_i/(2N_i)$. Coarse scalar momentum is $(2\pi j_i+\alpha_i)/N_i$. The gauge measure on these modes is Haar before adding matter. Nonzero curvature and flux sectors are absent in this fixed-box limit.

For spatial k use $m=.1$, $K=6h=1.5$, $q=2/3$, and

$$
B(k)=\prod_{i=1}^3 [1-q\sin^2(k_i/2)],\qquad d=KqB/2,
\qquad a(k)=\operatorname{acosh}\left(1+\frac{m^2+K(1-B)}d\right).
$$

The [face-center](../../LAW-0186/cells/README.md) inverse is $H(k,w)=d(\cosh a-\cos w)$. Center normalization constants independent of holonomy cancel. For each spatial mode, factor the frequency polynomial over all T roots of $e^{iu}$ to obtain

$$
\prod_{l=0}^{T-1}H(k,(2\pi l+u)/T)
 = (d/2)^T e^{Ta}(1-2e^{-Ta}\cos u+e^{-2Ta}).
$$

Each complex Gaussian contributes an **inverse** determinant. The probability used here is $d^3\theta\,du\,(\det H)^{-2}/Z$ with normalized angular measures. Both sea flavors have unit charge. [twist.py](twist.py) checks the collapse against a direct sum of all four-dimensional eigenvalue logarithms. At T=12 the sea means of $\cos\theta_x$ are .7165, .3867 and .2197 at L=4,6,8. Fixing all holonomies to zero or discarding the determinant would change the result.

A projected dressed line with temporal residual removed by the phase of the sum of dressed slice links is, on this uniform representative,

$$
G_a(t,u)=\frac1{d\sinh a}
\left[\frac{e^{-at}}{1-e^{-Ta-iu}}+
\frac{e^{-a(T-t)+iu}}{1-e^{-Ta+iu}}\right].
$$

The residual cancels the factor $e^{-iut/T}$ in the uniform-link propagator. For pair label n set $p=\pi n/L$ and $k_\pm=\theta/L\pm p$. The two physical momenta are $k_+$ and $-k_-$, with total $2p$. At each toron use the real part of $G_{a(k_+)}G_{a(k_-)}^*$. This is the exact connected flavor-exchange Wick contraction between distinct flavors. The measured single is the real average over the two leg labels. Inversion of the spatial toron makes their ensemble means equal. Calculate the correlator mean **before** taking energies. Even at rest $\langle|G|^2\rangle-|\langle G\rangle|^2$ is a variance. A connected signal can arise from averaging a common fluctuating background without any binding force.

## Ratios at production lags

For [windows.py](windows.py) let $e_C(t)=\log[C(t)/C(t+1)]$ for t=2,3. Use a separate periodic-sector rest correlator, on the same sea and with the same mass, temporal filter and tilt as the moving signal. The pair estimate is $v_2=\sqrt{e_2(P)^2-e_2(0)^2}/(2|p|)$, the dressed estimate uses its own slopes and denominator $|p|$, and the low photon reference is $v_\gamma=4\operatorname{asinh}\sqrt{\sum_i\sin^2(p_i/4)}/|p|$. All velocities are dimensionless. No fit or error interval is attached to these model predictions.

| L,T | pair label | $v_2$ at 2,3 | dressed at 2,3 | $v_\gamma$ | $v_2/v_\gamma$ at 2,3 |
|---|---|---|---|---:|---|
| 4,16 | 200 | 1.0007, 1.0012 | .9543, .9365 | .9522 | 1.0510, 1.0515 |
| 6,16 | 200 | 1.0134, 1.0142 | .8974, .8675 | .9779 | 1.0363, 1.0371 |
| 8,16 | 200 | 1.0164, 1.0195 | .8671, .8374 | .9874 | 1.0294, 1.0325 |
| 8,16 | 220 | 1.0099, 1.0118 | .9022, .8741 | .9814 | 1.0291, 1.0310 |
| 8,16 | 100 | 1.0455, 1.0529 | .7630, .7237 | .9968 | 1.0489, 1.0563 |
| 8,16 | 110 | 1.0272, 1.0324 | .7888, .7443 | .9952 | 1.0321, 1.0374 |

No simultaneous 1% agreement follows. At L=8 for 200 the pair energy minus twice the dressed energy is +.19043, +.23544 across the two windows. At rest it is −.07309, −.08407. These drifts would contaminate a binding estimate. The periodic/antiperiodic **line** average removes odd windings of each valence separately, replacing $(T,u)$ by $(2T,2u)$ in G while holding the sea fixed. At L=8 it still gives 1.01476 versus .86648 for 200 at the first window. The tilt $H\mapsto H+.125\sum_i4\sin^2(k_i/2)$ applied to both valences increases the leading gradient ratio from one to $\sqrt{1.5}$. It gives pair estimates 1.23083, 1.23338 and dressed values 1.03043, .99005. The near-agreement of the latter with light in one window does not survive the pair check.

The [original test](score.py) uses adjacent cosh energies at centers 2 and 3 instead. It reports the pair speed, its ratio to the same low photon reference, and the scalar dispersion inversion $\sqrt{q_{fit}/q}$. For r equal nonzero components of p of magnitude k, $q_{fit}=[1-((\cosh(e_0/2)+2)/(\cosh(e_P/2)+2))^{1/r}]/\sin^2(k/2)$. This last inversion assumes no spatial toron. At L=8 T=12 center 2 on 200, the inferred value is 1.00174 with spatial angles fixed to zero, 1.01212 under the sea average, and 1.10683 when the same phases are represented in $[0,2\pi)$ without compensating the mode labels. The last operation changes the shell being measured. At L=4 T=32 all eight inversion tests are within 1%, yet none of the eight direct ratios to the photon are. Distinguish the supplied dispersion model from the light comparison.

## Which twist changes the experiment?

* Changing the spatial gauge representative by $2\pi w$ shifts canonical mode indices by $-w$ for fixed physical waves. Principal mode selection is a dressing convention. Resetting it without relabeling changes the observable. A common arbitrary change of connection around a noncontractible cycle is a holonomy shift. It is only a gauge equivalence at a whole turn. Translating the entire angular integral and the co-moving principal observable leaves the answer unchanged by Haar invariance. A half-turn check in [twist.txt](twist.txt) agrees within $10^{-9}$.
* For an odd mode on an active axis take canonical labels 0 and −1 and shift **both** valences by $\pi$. This changes the relative partition while keeping total momentum $2\pi/L$. The sea and Coulomb frame stay as sampled. At L=8 T=16 the 100 slope at t=2 is .99102 with this rule, 1.08276 for an untwisted endpoint partition, and 1.02467 if one first wraps the shifted holonomy to the principal branch and selects its closest pair of labels. These last two experiments use different partitions.
* Opposite flavor shifts $+\pi/2,-\pi/2$ in x with zero integer labels change total momentum to $\pi/L$. No common toron shift removes their difference. Including those twists in the two determinants also changes the sea. The change of log Z at T=16 is −1.65831 at L=4 and −.10772 at L=8. At L=8 the center-2 pair energy changes from .72383 with valence-only twist to .76805 on the corresponding twisted sea. All charges retain magnitude one.

## A conditional discriminator

An independent uniform temporal shift of both valences **in the pair product**, at fixed sea, removes image pairs with unequal winding numbers. By Fourier orthogonality the conditional correlator then has just the periodic sum-energy cosh, as in [LAW-0187](../../LAW-0187/pairs/README.md). This differs from averaging each line separately. At fixed spatial angle, write $x=\theta/L$ and let M be the rest-pair energy measured that way. Eliminate the unknown common mass through the exact identity $(\cosh a(k)+2)B(k)=3(1+m^2/K)$. The prediction uses only M, the holonomy and the hypothesized gradient weights,

$$
E_{pred}(P,x)=\sum_{s=\pm1}\operatorname{acosh}
\left[(\cosh(M/2)+2)\frac{B(x)}{B(x+s p)}-2\right].
$$

[predict.py](predict.py) evaluates this at each spatial quadrature node before averaging squared relative errors over the sea. The equal-axes prediction agrees within $10^{-10}$ absolute for all tested energies. In a separate anisotropy control multiplying spatial q by 1.44 in the valence product, the equal-axes prediction misses by 9.12%, 11.77%, 14.62% and 16.26% RMS at L=8 on 100,110,200,220. Using the actual tilted symbol restores agreement. This demonstrates sensitivity to the gradient under the stated factorized hypothesis. With nonzero curvature, Wilson cycles depend on the path, there may be no unique spatial angle, and scattering can invalidate the two-pole rule. Those effects require independent tests before applying the prediction to interacting measurements.

## Replay, accuracy and record layout

Run `bash toron/replay.sh` from LAW-0189 with the study requirements, C++17 and Lean 4.19. [flat.py](flat.py) evaluates exact mode formulas with deterministic quadrature. Use Gauss–Legendre separately on the two spatial half-ranges per axis, and equally spaced temporal phases. Main grids refine from (8,12) and (12,16) to (16,24), where the first number is nodes per half-axis. The last refinement moves the original sea speed estimates by at most .000003 and the T=16 matched correlators by less than .000018 relative. These changes are convergence diagnostics, without rigorous quadrature enclosures. Relative-flavor costs use the first two grids. [match.cpp](match.cpp) and [match.py](match.py) compare the actual production reader with an independent finite frequency sum on three flat fields on the 4³×16 box. Every measured matter entry agrees within $3\times10^{-11}$ absolute, including temporal seam crossings and the tilt. [Toron.lean](Toron.lean) proves integer momentum and winding identities. [guard.py](guard.py) checks the denominator, temporal averaging, pair product, rest relation and mixture algebra with Z3. They do not certify the quadrature.

In [windows.txt](windows.txt) the leading fields are L, added Laplacian coefficient, temporal multiplier and total label. Slope rows give two single slopes, two pair slopes and their pair-minus-double differences. Speed rows give the photon, dressed, pair, pair/dressed and pair/photon results. Odd rows compare prescribed, endpoint and rewrapped partitions. In [score.txt](score.txt) each nonzero label gives both energies followed by the three diagnostics per center. The markers sea, project, identity, Haar, lift, tilt, space and time select the full sea, equal winding, trivial connection, uniform angles without determinant, shifted lift, tilted spatial q, temporal angle fixed zero, and spatial angles fixed zero respectively.

**Time.** Lags and periodicity use the input Euclidean transfer coordinate. **Distance.** The toron cycles and momentum scale use the given box and spacing. Neither duration nor length is derived, and a fundamental metric with identical records remains possible.

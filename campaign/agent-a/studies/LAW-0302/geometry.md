# Does the same inverse measure curvature?

[Model](spectrum.md) · [Constant test](curved.py) · [Numerical log](curved.log) · [Diamond results](finite.log)

## Dynamics and limits

Propose $\mathcal R=6K1/\ell_k^2$ and $S_g=\ell^4\sum_i\mathcal R_i/(16\pi G_N)$ in natural units. K is the inverse of the retarded response. The normalization uses the conformal scalar operator $-\Box+R/6$. It differs from the curvature coefficient in the Benincasa–Dowker test. The overall gravitational coupling is independent. A constraint action $\lambda^T(K\phi-J)$ enforces the matter rule, with an adjoint equation for λ. Its variation contains $\delta K=-K\,\delta G\,K$. An ordinary real quadratic action for φ alone would give the symmetric part, losing strict retardation. A law for the order, its variation, boundary terms and stress exchange is missing. For instance $K$ is triangular with diagonal $1/D$ on either rule, so the log determinant is simply $-N\log D$. That determinant alone cannot distinguish curvature at fixed count. The proposed row sum is an additional identification.

Use the flat patch $ds^2=-dt^2+e^{2ht}d\mathbf x^2$ in ℓk units. The tip is at time zero, h positive, $R\ell_k^2=12h^2$. No forced past tip. In its past cone let $u=e^{-hT}$ with T lookback, s physical radius times h, $w=((1-u)^2-s^2)/(4u)$. Then $w=\sinh^2(h\tau/2)$ for proper interval τ. The interval volume times density is $v=b[\log(1+w)-w/(1+w)]$, $b=4\pi r^4/(3h^4)$. For example integrate the two cones at equal comoving centers. Their limiting physical radii are $1-e^{-hT}$ and $e^{h(\tau-T)}-1$ in horizon units. Changing the integration variable to radius gives $\int_0^{\tanh(h\tau/2)}2s^3/(1-s^2)\,ds$ times b.

Integrating the angular coordinates and then u yields the full constant row of the **linear** X,

$$\kappa=\frac{2r^2}{\sqrt6 h^4}\int_0^\infty\!\!
[1+2w-2w(1+w)\log(1+1/w)]\,e^{-v}P(v)\,dw.$$

The bracket is twice the integral of $\sqrt{(1-u)^2-4uw}$ from zero to the smaller quadratic root. The benchmark ratio $1/[2h^2F(\kappa)]$ compares constant-mode curvature with the prescribed geometry. Integrate in $w/\delta$ where $\delta=\sqrt{2/b}$, varying the numerical cutoff from 2048 to 4096. This is a numerical check, not an interval enclosure.

| r | h | Link ratio | Signed ratio |
|---|---|---:|---:|
| 1 | .02 | .99975 | .99613 |
| 1 | .25 | .96465 | .85852 |
| 1.5 | .1 | .98103 | .95817 |
| 4 | .02 | .99781 | .99748 |
| 4 | .1 | .96924 | .96430 |
| 4 | .25 | .88766 | .87010 |
| 4 | 1 | .44717 | .42121 |

The weak limit is analytic. For bare links expand the bracket as $1+2w(1+\log w)+O(w^2|\log w|)$ and $v=(w/\delta)^2(1-4w/3+\cdots)$. Integrating each Gaussian moment gives

$$\kappa=\frac1{2h^2}\left[1+\frac{2\delta}{\sqrt\pi}(\log\delta+5/3-\gamma/2)+O(\delta^2|\log\delta|)\right].$$

The signed combination replaces the leading moment by the same value and flips the leading log correction. On links the coefficient of $\log h^2$ in $F(\kappa)$ is $c(r^{-2}-1)$, the same cancellation found at small spacelike momentum. Matching both logs at r=1 leaves the [growing modes](spectrum.md) intact.

**Why the constant-mode test is insufficient.** For elapsed T and radial fraction y the time convolution kernel is

$$k_h(T)=\frac{2r^2}{\sqrt6}\left(\frac{1-e^{-hT}}h\right)^3
\int_0^1y^2e^{-v}P(v)\,dy,\quad w=(1-y^2)\sinh^2(hT/2).$$

It is bounded in absolute value by $2r^2T^3/\sqrt6$. The finite-time chain argument works, but summing a Taylor expansion of the inverse directly at κ outside its radius fails. At fixed finite r, the Laplace transform converges uniformly on compact subsets of Re p>0 to the flat transform as h→0 by dominated convergence. Both the exponent and the hyperbolic sine factor after extracting $e^{-3hT/2}$ are even in h. On $T\le1/h$ remainders are $O(h^2)$ times a polynomial in T at fixed r, while the tail is exponentially small after Laplace weighting. Hence a simple flat singularity's defining root persists with $p_h=p_0-3h/2+O(h^2)$. This gives no finite stability threshold in h. For bare links even arbitrarily weak curvature cannot justify a settled inverse reading. The signed r=4 case still needs its own curved stability analysis.

Taking r to infinity first at fixed h gives $k_h(T)=(e^{-hT}-e^{-2hT})/h$, from the near-cone gamma moment. The constant row to time T is $(1-e^{-hT})^2/(2h^2)$. Its transform $1/[(p+h)(p+2h)]$ avoids negative real values for Re p ≥ 0. At fixed T then h→0 the row tends to $T^2/2$. Taking an infinite past silently changes this experiment.

## A flat calibration cannot select the curved law

Replacing the continuum conformal term by ξR leaves every flat wave unchanged. Choosing ξ=1/3 doubles the leading inferred curvature at fixed factor six. A second rival even preserves the **finite-density flat mean** using the order alone. Add λ times the weight
$$1_{n=2}(1_{\rm comparable}-1/10).$$
Two uniform interior points have comparability probability 1/10 in a flat four-diamond. Disjointness of chain intervals preserves every flat mean above. Fluctuations can change.

For a de Sitter diamond in conformal coordinates scaled to tips ±1, use density proportional to $(1-y t)^{-4}$, $y=\tanh(h\tau/2)$. Under flat sampling $\langle t^2\rangle=1/15$. Conditional on a time-ordered comparable pair the three time gaps are exchangeable by convolution of the three identical future-cone indicators. The [rational integral](curved.py) gives first-gap second moment 52/105. Thus $\langle t_1^2\rangle=17/105$ and $\langle t_1t_2\rangle=-3/35$. Expanding both densities and the normalization gives comparability $.1[1+8y^2/15+O(y^4)]$. Inserting $e^{-v}v^2/2$ times this excess in the row integral changes κ by $\lambda\sqrt6/(75\pi r^2)+o(r^{-2})$ at fixed h and large r. This correction can discriminate models which give identical flat calibration. It does not change the leading weak-curvature normalization.

## Finite flat diamonds

[Generation](paths.py) uses sorted Poisson samples with causal comparisons in [C++](links.cpp). The two matrices use identical records. Integer paths are computed by repeated matrix-vector multiplication with overflow guards. For fewer than 200 events compare dense order products and a direct inverse. Rows of pathsM.txt give central, left and right counts before and after thinning, retained total, then sums of powers of the unscaled adjacency starting at N. Rows of signedM.txt contain corresponding signed power sums. The [evaluation](finite.py) recursively inverts the Taylor coefficients. The statistic is $3\sum_i(K1)_i/r^2$ in units of $\ell^2/(8\pi G_N)$ for the action.

![Joint comparison](comparison.svg)

The benchmark $\sqrt{24\pi M}$ is inherited from [LAW-0301](../LAW-0301/gravity.md). A different boundary functional may be required here. Even zero bulk curvature permits a boundary signal. At M=2048 and r=4 the signed mean is 460.90 with SD 9.67 versus 392.96, ratio 1.173, standard error of the ratio .00154. Of 256 realizations 226 fell within 20%. All eighteen sample SDs were below their means, but only this signed setting passed both mean and noise gates. No sampled ratio passed across all sizes. This is a synthetic consistency test. It supplies neither an observational likelihood for r nor an absolute length.

# What fixes the curvature response?

[Analytical inverse](inversion.md) · [Registered approximation](finite-plan.md) · [All finite means and variances](histories.log) · [Weak de Sitter computation](curved.log)

The flat symbol alone does **not** fix the scalar curvature coefficient. This is true even if it is known at every momentum. Consider a de Sitter flat patch with Hubble h in units of inverse ℓk and $R=12h^2$ in these units. The metric, dimension, Poisson density and boundary prescription are imposed. The first two prescriptions below use the same distributional inverse B in flat spacetime.

## Two completions and a check

**Volume rule.** Use actual diamond four-volume x in the ordinary interior f and retain the direct term with invariant δ of proper interval squared. Use the [de Sitter radial Jacobian](../LAW-0302/geometry.md). Put $w=\sinh^2(h\tau/2)$ and
$$q=\sqrt{2(\log(1+w)-w/(1+w))}=\delta\sqrt{x},\qquad \delta=h^2/(4\sqrt a).$$
Then $A(q)=[1+2w-2w(1+w)\log(1+1/w)]\,dw/dq$. The interior row is $2\pi\delta h^{-4}\int x^{-1/2}f(x) A(\delta\sqrt{x})dx$. For the singular inverse, each mass s contributes to the direct plus interior row
$$\frac{1-\int_0^\infty J_1(y)A(h^2 y^2/(4s))\,dy}{2h^2}.$$

There is a genuine boundary issue. With $t=1/(1+w)$ one has $te^{-t}=e^{-1-q^2/2}$ and $A(q)=q\sum_{n\ge0}(n+1)t^n/(n+3)$. Hence $A(q)-q/3$ decays rapidly. A sharp infinite-past limit fails already for the isolated atom, since the polynomial piece gives a growing oscillatory endpoint. Use a specified smooth regulator $e^{-\epsilon x}$, removing it after integration. The polynomial part then contributes zero. In fact $\int y^2J_1(y)e^{-\eta y^4}dy$ is bounded and tends rapidly to zero as η decreases to zero, by the four-dimensional radial Fourier transform of a Schwartz function. The mass integral is dominated by a multiple of $P_{-1}$.

For clarity the remaining weak-field argument uses Mellin inversion. At small q, reversing the power series gives
$$A(q)=1+q(10/3+2\log q)+q^2(53/12+6\log q)+O(q^3|\log q|).$$
Let L be the Mellin transform of $A(q)-q/3$. The interior Bessel integral summed against μ after subtraction is the inverse Mellin transform at $h^2/4$ of
$$L(p)\,2^{-2p}\frac{\Gamma(1-p)}{\Gamma(1+p)}P_p.$$
Start on $1/4<\Re p<1$ by absolute Bessel integration. Move to $-2-\eta$ for $0<\eta<1$. The local power-log series after smooth cutoff subtraction and rapid decay at infinity permit repeated integration by parts in log q away from the poles. The mass integral converges for $\Re p>-3$ since the continuum density is asymptotic to $cs^2$. The three residues give $P_0-8(h^2/4)P_{-1}+192(h^2/4)^2P_{-2}$ plus $O(h^{4+2\eta})$. Including contact and sheet yields
$$B1=-6h^2+O(h^{2+2\eta}).$$
This is a regulated constant-mode statement on this background. It is consistent with $\Box-R/2$. It does not establish a general local limit on every curved manifold.

**Covariant spectral rule.** Apply the same spectral function to the conformal operator $-\Box+R/6$ on its constant mode. Then $B1=-1/G(2h^2)=-2h^2+O(h^4|\log h|)$. This factor-three rival uses identical flat physics.

**Chordal check.** Substitute $x=a[2\sinh(h\tau/2)/h]^4$ instead. Now the Jacobian is $2\int_0^1 t(1-t)/(q+t)\,dt$, without $dw/dq$ from the volume substitution. Integrating $J_1$ by parts against the rational function gives $1-L\sqrt t K_1(L\sqrt t)$ for the transform of $t/(q+t)$, $L=2\sqrt s/h$. The t integration gives $B1=-2h^2+\int L K_3(L)\,d\mu(s)/s$. The constant limit is ordinary here. Numerical results at h=.02 give .999528 for the chordal ratio to −2h² and .997624 for the covariant ratio. They even differ at fixed leading curvature.

## Finite layers on the same geometry

With the normalization $B=(-I+\epsilon\sum F)/[D\ell_k^2]$ in physical units, $r=\ell_k/\ell$ and $\epsilon=r^{-4}$, thin the fitted coefficients by the binomial law in [LAW-0301](../LAW-0301/gravity.md). The normalized Mellin transform of the interior in ℓk units is $\Gamma(p)h(p)/D$ with h here the layer polynomial. Its zeros at 1/2, 1 and 3/2 and its two required derivatives give the volume-rule leading −6h² by the same Jacobian expansion, now with convergent moments. Direct [numerical quadrature](curved.py) at 52 and 68 digits gives the following ratios to −6h².

| Hubble in ℓk units | Original | Six layers | Eleven layers |
|---:|---:|---:|---:|
| .01 | .99719 | .99496 | .99721 |
| .02 | .99091 | .98412 | .99102 |
| .05 | .96061 | .93504 | .96201 |

If $B1\to-\xi R$ and $\beta$ multiplies $N-\epsilon\sum F$, Einstein normalization requires $G_N=\ell^4/(16\pi\xi D\beta\ell_k^2)$ in natural units. For ξ=1/2 this gives $G_N=\ell^4/(2\pi\sqrt6\beta\ell_k^2)$. The conformal identification at ξ=1/6 triples that value for fixed normalization. The sign corresponds to $S=-\ell^4\sum B1/(16\pi \xi G_N)$. No derivation of β, metric variation, matter backreaction or spin-two dynamics follows.

## Histories and inference

[The script](histories.py) applies both approximations to the original three archives of 1024 orders each, copied with [hashes](inputs.sha256). Histograms list event count then pair counts by strict interval size. The direct surrogate uses $f(n/r^4)$ and adds $P_0 r^2/(2\pi\sqrt6)$ at n=0 inside the pair kernel, with overall pair weight $r^{-4}$. The fitted rule uses the thinned eleven coefficients divided by D. The statistic in the logs is $-\sum B1/r^2$ in dimensionless operator units. The direct surrogate's infinite past and curvature are unestablished. Poisson sampling does not preserve the distributional sheet or every Mellin cancellation.

| M | Direct r passing both gates | Mean | Variance | Joint target |
|---:|---:|---:|---:|---:|
| 128 | 1.375 | 104.39 | 85.55 | 98.24 |
| 128 | 1.5 | 86.30 | 56.54 | 98.24 |
| 512 | 2 | 175.07 | 53.00 | 196.48 |
| 2048 | none | — | — | 392.96 |

The eleven-layer rule passes neither combined test across the grid nor a single paired setting. At M=2048, r=1, sample variance reaches $4.41\times10^{22}$. Parameter cancellation in the mean can be swamped by counting noise. These are synthetic sample means and unbiased sample variances, with repeated r values correlated. They are not an observational posterior. The old largest-diamond BD filter assigned equal masses or weights 12/23 and 11/23 to r=1.375 and 1.5. At M=128 the direct filter gives that same prior dependence, at M=512 only r=2 survives, and at M=2048 neither new prescription leaves any support. Conditioning on all sizes has zero denominator. No estimate of ℓk follows.

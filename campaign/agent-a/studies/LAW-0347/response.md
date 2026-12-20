# Which response can carry positive fluctuations?

[Protocol](protocol.md) · [Arb coefficients](past.py) · [Output](past.log) · [Spectral evaluator](spectrum.py) · [Results](spectrum.log) · [Lean](Spectrum.lean) · [Z3](gates.py)

## One causal rule with a physical price

Take a local birth x and update only from y in its strict past. In nonlocality units $k=1$, set $\mu=\sqrt6/4,\ \alpha=\pi/24,\ W(v)=e^{-v}(1-9v+8v^2-4v^3/3)$. The candidate equation is
$$
 (D_R h)_x=\mu^{-1}\big[h_x-\int_{y\prec x}W(V_{yx})h_y\,dw_y\big]=J_x .
$$
Here $dw=dV/k^4$, open interval V is in the same units and the finite version replaces integrals by weighted sums. The diagonal is invertible, so each finite retarded solution is fixed by the earlier sources. At the same birth the increment of the mean count action is $1-\int_{y\prec x}W(V_{yx})dw_y$. Inserting h=1 tests this increment. We **postulate** the scalar D on the trace-reversed metric in harmonic gauge, and conserved sources on a flat background with signature −+++. This is an alternative dynamics built from the same layers. LAW-0346's global functional does not uniquely generate it. A sampled discrete matrix need not have the continuum mean inverse.

Use the two histories of a candidate influence functional, average h and difference d, with phase
$$
 \Gamma[d,h]=d^T(D_R h-J)+\tfrac i2 d^T N d.
$$
The history weight is $\exp(i\Gamma)$ in units ℏ=1. Equal histories give 1. Vary d before setting it to zero to obtain the equation. For a positive Gaussian N the damping term is a classical characteristic function. Hermiticity and normalization alone do not make this a positive quantum decoherence functional. An initial density matrix, commutators and a compatible vacuum covariance must also exist. We test necessity below. The branch structure follows [closed-time-path reasoning](https://arxiv.org/abs/1112.4340). A symmetric one-history variation of $h^TRh$ gives $(R+R^T)h$. Any twice differentiable single-history boundary subtraction still has symmetric Hessian. A symmetric and strictly off-diagonally retarded response has to vanish off diagonal. No choice of such subtraction gives this directed kernel on independently variable interior fields. A nonlocal variational equation is distinct from its retarded inverse with imposed initial data.

**Future test.** Hold the preparation and all past marks fixed. No future endpoint occurs in this equation. For the same 30 past e-folds as [LAW-0346](../LAW-0346/variation.md), set $b=4\pi/[3(\sqrt6 H/m)^4]$ and $P=b\int_0^{30}(1-e^{-x})^3dx$. Every interval volume is ≤30b. Since W decreases there, the birth increment is in $[1-P,1-PW(30b)]$. [Numerical enclosures](past.log) at m/H=.1 give .99967226–.99967342 for both future windows, versus +.974724 and −11.2577 for the global derivative. At .3 the bounds are .97345–.98060. Both are far from the tiny inherited source after applying the previous normalization. Retardation alone does not solve the background equation.

Two compact spacelike-separated variations at the difference and average ports now give exactly zero for every slab depth. The retarded finite inverse also has this support by transitivity. Thus the [earlier divergent response](../LAW-0346/trace.md) is absent in this channel. That divergence remains a property of the earlier action. Noise between spacelike points and two average-source insertions into a common future are different questions.

## Time and space derivatives separately

For a temporal Laplace perturbation with parameter p and spatial wave number q the past integral contains $e^{-pu}\operatorname{sinc}(qr)$, $0<r<u<L$. At fixed L expand D as $D_0+pD_1+p^2D_t+q^2D_s+\cdots$. Let $M_f=2\pi\int_0^{L^2}W(\alpha y^2)\int_{\sqrt y}^L\sqrt{u^2-y}\,f(u,y)\,du\,dy$ by $y=u^2-r^2$. Then
$$
 \mu(D_0,D_1,D_t,D_s)=(1-M_1,M_u,-M_{u^2}/2,M_{u^2-y}/6).
$$
At L=128 we obtain **1.000285614 temporal, 1.000095194 spatial**. The earlier moving-cone action gave 1.00023 for its single temporal term. These are different observables. The response calculation holds the background cone fixed. It checks the adopted tensor equation in its linear channels and does not rederive the metric variation of an interacting theory. At 8 the coefficients are 1.07877 and 1.02548. The code integrates the exact primitives in u. For the omitted $y<10^{-30}$ and $y>24$ at tested L it bounds the inner integrals by $L^4$, using $|W|\le2$ near zero and $10v^3 e^{-v}$ in the tail.

For large L expand the primitives at $y/L^2=0$. The moments of $W(\alpha y^2)$ against $1,y,y^2$ vanish by three integrations by parts. The remaining $y^2\log y$ term gives $M_{u^2}\to-2\mu$ and $M_{u^2-y}\to6\mu$ (the log coefficients are $1/16,-3/16$ and $\int y^2\log y\,W\,dy=-\sqrt\pi/(12\alpha^{3/2})$). The remainder is $O(L^{-2})$ by splitting at $L^2/2$ and bounding the second half exponentially. Taking infinite depth first at positive Laplace parameter also gives a unit slope in z below. **Nonuniformity survives** in the uncorrected inverse. At finite L with $D_0\ne0$, $p^2/D_L(p,0)$ tends to zero as p tends to zero, whereas the reverse order gives one. At depth 128 the residual constant is about $1.74\times10^{-8}$. A low derivative coefficient cannot license arbitrary static extrapolation. The ordinary massless pole already makes $q^2/(p^2+q^2)$ path dependent at the origin. No finite-frequency speed measurement follows.

## From a signed layer to a positive random variable

In flat space at positive Laplace momentum $z=p^2$ integrate over hyperbolic angles, equivalently integrate $\sinh^2\eta\,e^{-p r\cosh\eta}$ over positive rapidity. The transform uses proper radius r. Under a stable Lorentz-invariant completion its continuation to positive Euclidean z also controls static spacelike exchange. See the [original causal-set operator analysis](https://arxiv.org/abs/1403.1622) and [scalar quantization](https://arxiv.org/abs/1411.6513) for prior stability issues. We use this as a necessary test, without assuming that the formal inverse gives a stable real-time vacuum.
$$
 G(z)=\frac{\mu}{1-I(z)},\qquad I(z)=\frac{4\pi}{\sqrt z}\int_0^\infty r^2 K_1(\sqrt z r)W(\alpha r^4)\,dr .
$$
Write $y=r^2$. Since $6W(\alpha y^2)=\partial_y^3(y^3 e^{-\alpha y^2})$, integrate three times by parts. Boundary terms vanish at zero by the factors of y and the small-argument Bessel expansion, and at infinity exponentially. This gives
$$
 I(z)=\alpha z\int_0^\infty y^2 e^{-\alpha y^2}K_2(\sqrt{zy})\,dy
      =E\, e^{-zY/(4T)} .
$$
Independent Y,T have densities $2\alpha y e^{-\alpha y^2}$ and $t e^{-t}$ on the positive half line. The last equality follows from the integral of $t e^{-t-zy/(4t)}$. The mean of $Y/(4T)$ is μ. Hence G is positive on the positive axis with unit massless residue. Yet a positive Laplace mixture is weaker than a positive physical pole mixture.

With $u=\sqrt{zy}$, $I\le 2\alpha z^{-2}\int_0^\infty u^5 K_2(u)du=8\pi/z^2$, asymptotically sharp. The [Arb evaluation](spectrum.py) integrates between $2^{-20}$ and $8\sqrt z$ on the analytic right half plane. The lower tail uses $u^2 K_2(u)\le2$, the upper tail uses the same integral 96 times the cutoff exponential. All displayed output errors are below $2\times10^{-10}$. An independent reviewer used SciPy quadrature and a confluent hypergeometric integral, recovering the four original contrasts. Only the Arb calculations are enclosed here.

## A rejection insensitive to local contacts

A positive transverse-traceless (TT) physical spectrum with unit massless residue has
$G=1/z+\int d\rho(s)/(z+s)+P(z)$ up to finitely many local subtractions, $\rho\ge0$. If a subtracted dispersion integral is needed the following test uses sufficiently high order for convergence. At nodes $x_j=2^j a$, define $Y_n=(-1)^n(\prod x_j)[x_0,\ldots,x_n]G$ and $X_n=Y_n-1$. Above the polynomial degree each massive pole contributes $\prod x_j/(x_j+s)$ per unit weight to X. Thus X is nonnegative and nondecreasing in a. At a=64 the observed $X_1,X_2,X_3$ are −.66005, −.60587, −.57909. The fall from a=1 to 16 also rules out a free massless residue for a constant contact.

In fact at 64 every n≥1 gives $Y_n<.925$. Subtract μ and drop negative odd-index terms. For x≥64 use $0<G(x)-\mu\le \mu\,8\pi/[x^2(1-8\pi/64^2)]$. The magnitude of the coefficient at j is
$$
 \frac{a\,2^j}{\prod_{h=1}^j(2^h-1)\prod_{h=1}^{n-j}(1-2^{-h})}.
$$
The second inverse product is below 3.5 by keeping four factors and bounding the remaining product below by 15/16. The sum over even j of $2^{-j}/\prod_{h=1}^j(2^h-1)$ is below 1.09 by the ratio test after j=2. Their combined upper bound is .92441. This rules out every fixed finite polynomial, conditional on the full momentum domain. A polynomial of unrestricted degree can interpolate a finite data set. A UV cutoff below these nodes changes the question.

An independent position-space consequence is softening. Write $U(r)=(2/\pi)\int_0^\infty p^2(G(p^2)-\mu)\operatorname{sinc}(pr)\,dp$, normalized so a bare pole yields $1/r$. Since $1-e^{-x}\ge x/(1+x)$, Jensen gives $1-I\ge p^2/(p^2+E[4T/Y])$ with $E[4T/Y]=8\sqrt{\pi\alpha}$. Split at p=3 and use the UV bound above the split. Then $|U|\le10.736$, so at r=1/32 the absolute potential ratio is below .336. A unit positive pole plus positive Yukawa terms requires at least 1 for r>0. This is a dimensionless compatibility test for the formal continuation, without a calibrated laboratory range.

## A low-momentum test even before the ultraviolet

For conserved sources a physical massive spin two has numerator $T:T'-TT'/3$ by the traceless projector in its three-dimensional rest space. A massless graviton uses 1/2 in place of 1/3. A positive scalar adds only to the trace channel. See [Niedermann and Padilla](https://arxiv.org/abs/1706.04778). With unit massless gravity and no independent massless scalar, TT A and twice the static density exchange B are
$$
 A=1/z+F_2,\qquad B=1/z+4F_2/3+2F_0 .
$$
Here each F has a nonnegative spectral measure, with polynomial contacts understood. For unit-normalized contrasts the bound is $X_B\ge4 X_A/3$. At a=1/16 the common multiplier predicts .025007658 for both. B must reach at least .033343544. A common reading v can meet both within ε only if $v\le7\epsilon$ under constant contacts. At $10^{-6}$ the gap is decisive within the model. A scalar of negative weight −1/6 per massive tensor weight could cancel it at the price of positivity.

**Compact probes.** For a compact smooth spacetime function f, $S_{\mu\nu}=(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)f$ is conserved. On a massive shell the two contractions are $3s^2|\tilde f|^2$ and $9s^2|\tilde f|^2$. The common numerator gives negative variance weight $-3s^2/2$ for every massive TT contribution overlapping the probe. The genuine massive projector gives zero. This assumes the vacuum spectral relation. The test excludes a common GR numerator with positive massive TT weight independently of the high-z samples.

For disjoint, nonnegative, smooth spatial windows f,g one can also cancel arbitrary local contacts. Use slow compact stress $(T^{00},T^{0i},T^{ij})=(\Delta h,-\partial_t\partial_i h,\delta_{ij}\partial_t^2 h)$ with h the spatial Laplacian of the shaped drive f times a time envelope. Its divergence vanishes. At zero frequency it gives $\Delta^2 f$. For TT use $(P_{ik}P_{jl}-P_{ij}P_{kl}/2)e_{kl}f$ with $P_{ij}=\delta_{ij}\Delta-\partial_i\partial_j$ and zero time components. Sum over five orthonormal spatial symmetric traceless e and divide by two, the transverse projector rank. Both response windows now carry $z^4$. Dividing by $z+s$ leaves a polynomial plus $s^4/(z+s)$. Polynomial terms and the massless contribution vanish between disjoint supports. Every massive residue gives a strictly positive Yukawa integral. The same 4/3 bound holds for these excesses without fitting contacts. This assumes signed modulations around a supported reference, five drives, background subtraction and a static limit or full wake. No compact positive isolated mass or free measurement is implied.

## What survives the first readings?

Set $X=X_1$. For one massive pole the ratio $r=X(2a)/X(a)=4(a+s)/(4a+s)$ lies between 1 and 4. Then $X(4a)/X(a)=H(r)=2r(r+2)/(7-r)$. For a positive mixture weight each component by its contribution at a. Convexity and the chord imply
$$
 H(E r)\le X(4a)/X(a)\le5E r-4.
$$
[Lean](Spectrum.lean) verifies the tangent identity, finite-mixture lower bound and pointwise chord. Integrating the bounded pointwise inequalities gives the continuum version. The first three readings fix the single pole at $s=.08550169,w=.09972528,c=.75414116$ in $1/z+w/(z+s)+c$. Its fourth contrast prediction .06345888 misses .07477421 by .01131533. The full mixture interval [.06346,.12061] after rounding is much wider (use [exact output](spectrum.log) at the endpoints).

An exploratory fit fixes one ratio to 1.1 and solves for the second by the chord slope through the observed point. Two positive poles now fit all four TT readings. The next contrast is .11135589 versus .12018310. Neither fit restores the common numerator. They show why observing only the first few TT records cannot fix the state.

|Conditional prediction in units k, massive sector only|One pole|Two poles|
|---|---:|---:|
|Slow static potential excess at r=1|.09926|.16536|
|TT vacuum variance at zero spatial momentum|.17052|.26625|
|Thermal variance at temperature 1|1.17465|2.59742|
|Disjoint differentiated kernel at r=1, omitting common 1/(4πr)|.000003978|.000458812|

The repaired spin projectors predict $\frac43\sum w e^{-\sqrt s r}$ and $\sum w\coth(\sqrt s/(2T))/(2\sqrt s)$ with canonical oscillators. Frequencies are $\sqrt s$ radians per k, not measured particle masses. Supplying a state, ℏ, k, a detector mode and couplings is essential. Equal-energy hidden phases or extra trace states can evade TT measurements. The earlier 101-fold noise rival has not been removed by fitting these responses.

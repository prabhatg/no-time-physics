# Count precision, memory and phase

Let $K_N=\sum_{j=0}^{N-1}H_j$, $S_N=\sum_j d_j$. For any allowed word with uninterrupted storage,

$$8K_N=S_N+r_0-r_N,\qquad K_N=\left\lfloor(r_0+S_N)/8\right\rfloor.$$

With uniform $r_0$ independent of the whole word and $E S_N=5N$, conditional rounding adds a Bernoulli variable of parameter $u=(S_N\bmod8)/8$ to the integer part of $S_N/8$. Therefore

$$E K_N=5N/8,\qquad \operatorname{Var} K_N=\operatorname{Var}(S_N)/64+E[u(1-u)].$$

The last term is between 0 and 1/4. For a block following an observed low use the posterior stock weights from [the return analysis](theory.md), not the uniform rounding formula. The [integer distributions](support64.csv) retain the tiny tails hidden by rounded display values. The [evaluator](counts.py) propagates stock and count jointly, independently multiplies the digit polynomials and checks the boundary via the eight-point Fourier transform of $u(1-u)$,

$$E[u(1-u)]=21/128-\sum_{k=1}^7\frac{\Re E[\exp(i\pi k S_N/4)]}{128\sin^2(\pi k/8)}.$$

These coefficients follow by summing $j(8-j)/64$ against each character and dividing by eight. The exact rational variance check is primary.

## What the mean ergodic argument misses

For independent digits, the stock transition acts on mode k by

$$\lambda_k=e^{5i\theta_k}[1-\epsilon(1-\cos\theta_k)],\qquad\theta_k=\pi k/4.$$

Interior ε damps all nonconstant modes. ε=0 retains a rigid eight-cycle, ε=1 conserves parity. The stock process mixes for interior ε. In the two-sided strip representation, correlations of finite cylinder observables including the stock decay by the same intervening random walk. Approximate square-integrable observables by these cylinders to get mixing at returns. This is decay of correlations under a fixed invariant measure. The deterministic invertible map still acts isometrically on $L^2$. The mean ergodic theorem used in [LAW-0132](../LAW-0132/README.md) concerns convergence of averages to an invariant projection. It neither supplies a one-step policy nor certifies a rate.

For independent centered integer deviations $Y=d-5$ of finite second moment, loss of the expected first phase relative to fixed advance satisfies
$$1-\Re E e^{i\pi Y/4}\ \le\ (1-\cos(\pi/4))E Y^2.$$
Use $|\sin(n x)|\le |n\sin x|$ by induction. For digits 4–6 equality holds and the variance rate of K is ε/64. Phase decorrelation and count diffusion are thus tied **under independence**. This inequality for the first moment of a phase is not a universal mixing bound.

## Two matching families defeat extrapolation

Fix any m, and let $B_j$ be two-sided independent fair bits, $E_j$ independent Bernoulli(δ) bits independent of B. Set

$$d_j=5+B_j-(B_{j-m}\mathbin{\rm XOR} E_j).$$

A consecutive m-window uses disjoint bit pairs and has exactly the independent ε=1/2 law. Thus all its stock, sign, path and deterministic field observations agree as well, with independent uniform starting stock. At lag m the covariance of digits is $(2\delta-1)/4$. For $N\ge m$, pair the shared bits in the centered sum. Each interior contribution is $E_{j}(2B_{j-m}-1)$, and the two exposed ends each have m fair bits of opposite sign. The resulting Laurent polynomial is

$$E z^{S_N-5N}=\left(\frac{2+z+z^{-1}}4\right)^m
 \left(1-\delta+\delta\frac{z+z^{-1}}2\right)^{N-m}.$$

Thus $\operatorname{Var} S_N=m/2+(N-m)\delta$. In the shifted stock $q_j=r_j-\sum_{k=j-m}^{j-1} B_k\bmod 8$ the effective steps are $5+E_j(2B_{j-m}-1)$. These are independent across j. In a gap between finite cylinder observations, discard the bounded ends touching the observations. The remaining independent steps mix the shifted stock for $0<\delta<1$. At zero the hidden eight-cycle returns. An autonomous realization is the same invertible two-sided shift construction on a larger alphabet with a finite delay register. A finite tape can match it for a finite horizon with enough nonreused cells.

For arbitrarily large variance, interleave m stationary digit chains. Copy the digit m places ago with probability $p<1$, otherwise refresh from the baseline. All m-windows again agree. Every next digit has positive probability. In m+4 transitions any prescribed suffix and stock are reachable, since four free digits span sums 16 through 24. This proves mixing of the augmented finite chain. The covariance at lag km is $\epsilon p^k$ and zero off these lags. Hence

$$\lim_{N\to\infty}\operatorname{Var}(K_N)/N=\frac{\epsilon}{64}\frac{1+p}{1-p}.$$

Together the two families realize **every strictly positive variance rate** at the same finite calibration length. The rate here is variance per event. A time rate would require an extra measurement. Matching concerns consecutive contact windows with fresh stationary starts, not all possible interventions or repeated observation of widely separated events. For example, measuring $d=J+8H$ across the suspected memory lag breaks the first match. Hidden branch storage cannot be declared absent from short agreement.

## Extension after design lock • a positive floor when the microscopic graph is known

Suppose a stationary finite irreducible Markov source has directed edges e with positive stationary flux $w_e=\pi_i p(e|i)$, integer reward $H_e$ and stationary mean 5/8. Parallel edges are allowed. Write $b_i=E[H-5/8|i]$. Solve $(I-P)g=b$ with $\pi g=0$. The kernel of $I-P$ consists of constants by the maximum principle, and $\pi b=0$ ensures solvability. Then

$$\xi_e=H_e-5/8+g_j-g_i,\qquad
\sigma^2=\lim_N\operatorname{Var}(K_N)/N=\sum_e w_e\xi_e^2.$$

Indeed the residuals are martingale differences, so cross terms vanish. Removing the bounded endpoint term changes the variance by at most order $\sqrt N+1$. On any simple directed cycle C the potential telescopes. Weighted Cauchy gives

$$\boxed{\sigma^2\ \ge\
\frac{(\sum_{e\in C} H_e-5|C|/8)^2}{\sum_{e\in C}1/w_e}.}$$

An aperiodic irreducible graph must contain a simple cycle of length indivisible by eight, since every closed walk decomposes into simple cycles. Its numerator is at least 1/64. For n states and known minimum positive flux w the rate is at least $w/(64n)$. If the rate vanishes every cycle length is divisible by eight, allowing a phase given by path length from a fixed vertex modulo eight. The converse needs the correct reward on every cycle too. An eight-periodic graph can still carry excess noise.

For the baseline $g_i=(2i-7)/16$ makes $\xi=(d-5)/8$. At ε=1/2 the two-edge cycle 0→4→0 alone certifies a lower bound 1/1024. The full rate is 1/128. For the matched swap model a self-loop certifies 25/1024, already larger than the entire baseline rate. Its full rate is 16097/6528. See [exact solutions](poisson.csv) and [the linear solver](cycles.py). This is an analytical bound with finite rational checks. Lean proves the integer obstruction, not the martingale limit. The result explains the apparent tension with the two matching families. A fixed calibration window puts no uniform lower bound on the unobserved edge fluxes or upper bound on graph size.

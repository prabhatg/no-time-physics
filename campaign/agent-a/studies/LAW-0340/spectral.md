# From a count kernel to a causal inverse and a quantum state

Use the [frozen normalization](plan.md) and [proof of the mean and fluctuations](proof.md). Use $M=m^2$ in the null-coordinate equation. With $u=t+x,v=t-x$, its standard coordinate mass squared would be $4M$. The two masses here are dimensionless test inputs. This section supplies the missing uniform bound in the probabilistic proof.

## An exact spectral resolution in two dimensions

For $s=pq$, $p,q>0$, $z=s/r$, the double Laplace transform of $2r e^{-ruv}(1-2ruv+(ruv)^2/2)$ on the forward quadrant is
$$
H(z)=2\int_0^\infty\frac{e^{-zy}}{(1+y)^3}\,dy,\qquad
\phi(z)=1-H(z)=z\int_0^\infty\frac{t e^{-t}}{z+t}\,dt=z(1-ze^z E_1(z)).
$$
Integrating in v first gives $2r q^2/(q+ru)^3$. Representing $(1+y)^{-3}$ by its gamma integral gives the second equality. Expanding the triangular inverse by ordered chains and using independence on successive disjoint intervals gives the exact two-insertion Poisson mean, including its diagonal contact,
$$
F_r(s)=\frac1{r\phi(s/r)+M}=\frac1{r+M}+\int_{[0,\infty)}\frac{d\nu_r(t)}{s+t}.
$$
The equality to the mean first holds in the absolute convergence region of the geometric resolvent. The bounded inverse transform below solves the same convolution equation by Laplace uniqueness, so Volterra uniqueness extends the identification on every finite rectangle.

To see positivity, $\phi$ is positive on the positive axis and its imaginary part on the upper half-plane is $\mathrm{Im}(z)\int t^2 e^{-t}/|z+t|^2\,dt>0$. Thus the reciprocal is Stieltjes by the half-plane characterization (equivalently apply the Herglotz representation to its negative, using reality on the positive axis and the finite limit at positive infinity). Put $a=M/r$, $x=t/r$. The continuous part, written in x, is
$$
d\nu_r=\frac{x^2 e^{-x}\,dx}{(a-x+x^2 e^{-x}\operatorname{Ei}(x))^2+\pi^2 x^4 e^{-2x}} .
$$
Indeed the upper boundary value of $E_1(-x)$ is $-\operatorname{Ei}(x)-i\pi$. The continuous boundary values of the reciprocal are locally bounded on every compact subinterval of the open cut, excluding any other singular measure there by Stieltjes inversion. At zero the residue is one if M=0 and zero otherwise. From $\phi(z)=1-2/z+O(z^{-2})$ on the positive axis, monotone convergence gives total mass $2/(1+a)^2$ including the atom.

At fixed s and growing r the strict transform tends to $1/(s+M)$. Compactify the nonnegative t axis by one point. Every subsequential measure limit has mass two, with its finite restriction fixed uniquely by these transforms. Thus it is $\delta_M+\delta_\infty$. The impulse on strictly comparable pairs of area A is
$$
k_r(A)=\int J_0(2\sqrt{tA})\,d\nu_r(t),\qquad |k_r(A)|\le2 .
$$
This follows by transforming the Bessel kernel, whose absolute value is at most one by angular averaging. It vanishes at infinite t for each fixed A>0. Hence the limit is $J_0(2\sqrt{MA})$. At A approaching zero for a fixed r the limit is instead the total mass. In particular at M=0 and $A=1/(4r)$ the answer stays 1.6077625. One unit of escaping weight leaves an observable layer near the cone. It is a property of the averaged response. Inferring an additional stable particle would require a separate pole and state measurement.

[Quadrature](spectrum.py) compares positive-axis transforms, total mass and two tolerances, including two exploratory higher r values. [Independent interval arithmetic](audit.md) uses a different representation at the four planned r values and proves an asymptotic sign reversal for the unit-mass unit-area error. [Permutation sums](proof.log) validate the conditioning distinction.

## Consequences for a single order

Insert the bound 2 in [the concentration proof](proof.md). With $r\to\infty$, $r\sqrt{\epsilon}\log r\to0$, the maximum error of $(G-I)/b$ from its finite-r Poisson comparator on all sampled pairs vanishes in probability, also on iid fixed-count samples. No statement quantifies all orders. For instance with fixed ε=1/2, M=0, a complete two-level order of width h per level has off-diagonal all-ones block, $G=I+C$, and gain growing at least as h despite unit determinant.

Let $T$ denote the limiting retarded kernel. Divide the antisymmetric matrix $\Delta=(G^T-G)/(2b)$ by sample size n to use it as an integral operator. Couple points to equal-area cells approaching them in measure, by matching within a finite grid before slowly refining as in [LAW-0339](../LAW-0339/continuum.md). The normalized Frobenius estimate in proof.md and bounded convergence away from the zero-measure null pairs give Hilbert–Schmidt convergence in probability to $(T^*-T)/2$. Poisson normalization by intensity instead changes the ratio by a factor tending to one. For compact self-adjoint operators A,B, with orthonormal eigenbases including kernels,
$$
\|f(A)-f(B)\|_{HS}^2=\sum_{ij}|f(a_i)-f(b_j)|^2 |\langle i|j\rangle|^2 .
$$
Take $f(x)=\max(x,0)$. Its scalar contraction proves the same convergence for the Sorkin–Johnston (SJ) state $(i\Delta)_+/n$. Transposing the orientation conjugates the state and leaves the real noise invariant, but reverses the impulse commutator. This closes the sampling premise for the running kernel in [clock.md](clock.md) at fixed exterior and finite detector rank under the stated sampling law. Conditioning on the specified inner count at its expectation costs only a polynomial in n. Small eigenvalue inverses, growing ranks, unregulated clocks and a gravity-weighted ensemble require new estimates.

[All response trials](response.dat) use 12 independent draws per n with paired comparisons. The five prop columns after sample index are relative Frobenius error, largest singular value divided by n, inserted endpoint amplitude, relative error on the uv solution and RMS triangular residual. Half widths in [response.log](response.log) use Student 95% intervals, descriptive for these small samples. At 1024, relative error is .58524 ± .00544 at M=0 and .29198 ± .00571 at M=1. The 64-event values were .71572 and .23852. The second trend prediction fails. The source errors .92218 and .58766 also fail. The fixed ε=.5 massless control already reaches 203.95 ± 45.96 relative error at n=256. Every incomparable and reverse entry is exactly silent in these solves. Passing an asymptotic theorem does not excuse the finite error.

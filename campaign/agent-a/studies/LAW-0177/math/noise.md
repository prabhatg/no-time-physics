# A remote pulse and a pointwise obstruction

**REFUTED in general.** For a fixed smooth switch and fixed smooth Abelian potential there need be no tight family of raw detector densities as $h\to0$. Even convergence in probability to a finite random variable would imply tightness. This concerns the density $S_h=8Q_h/(3h^4)$, with $Q_h$ the unscaled triangle sum. It concerns neither exponentiated phases nor integration over many detectors.

## Construction and insertion estimates

Use past endpoint z switching, unity through elapsed time 2 and smoothly zero by $2+\epsilon$ with $0\leq\chi\leq1$. Extend compactly outside the relevant past. Fix x at zero. Choose a smooth time-component one-form supported in a small Euclidean ball about the midpoint of the second leg of the limiting triangle with $a=x-y=(1,e_1)$ and $b=y-z=(1,e_2)$, for orthogonal spatial unit vectors. The ball misses the other two segments and a whole detector neighborhood. Normalize its integral along that second leg to one radian. It matches the vacuum to every order at x.

For added ordered points y,z restrict a,b to small fixed neighborhoods of these legs, $2-\epsilon<t_a+t_b<2$, and
$$
h^2/20<\tau^2(a),\tau^2(b)<h^2/10,\qquad
\tau^2(t,r)=t^2-|r|^2.
$$
The Lebesgue pair volume is $\Theta_\epsilon(h^4)$ by radial integration on each shell. Shrink the neighborhoods once so that $H\leq -d<0$ uniformly by continuity. Take $\epsilon$ small but fixed below. Both added intervals are empty with probability bounded below by a constant $p_0>0$ independent of h and ε, since their mean counts are bounded.

Write $D_y$ for insertion minus the original value. In $D_yD_z Q_h$ the term with both new endpoints is $H w(N_{xy})w(N_{yz})$. We show the expected absolute sum of all other contributions is
$$
 O(\epsilon^2+h^4)
$$
uniformly in this pair sector and small ε. All constants below can be chosen independently of ε since only the window supremum enters.

For a triangle with original or inserted vertices, the expectation of the absolute layer product or any of the needed first or second count differences is bounded by
$$
 C\exp[-c_0(\tau^4(leg_1)+\tau^4(leg_2))/h^4]
$$
for a fixed positive $c_0$. A nonzero term requires at most three original points in each open interval. Absorb the polynomial Poisson tail into the exponential. Each free old vertex integrated by Poisson insertion costs $h^{-4}$. Use two geometric bounds with positive Lorentz product $B(p,q)=t_pt_q-r_p\cdot r_q$.

1. If a deepest vertex w lies below z then $\xi=z-w$ is future causal with $t_\xi\leq2\epsilon$. For any future causal p with time uniformly bounded below, $\tau^2(p+\xi)\geq c_1(t_\xi-n\cdot r_\xi)$ for the unit direction n of p. This follows by expanding the square and using $|r_p|\leq t_p$. The spatial slice at $s=t_\xi-n\cdot r_\xi$ has area at most $2\pi t_\xi s$. Integrating $h^{-4}\exp(-c_2s^2/h^4)$ over ξ gives $O(\epsilon^2)$.
2. If $0\preceq\eta\preceq a$, then $2B(a,\eta)\leq\tau^2(a)+\tau^2(\eta)\leq2\tau^2(a)$ by causal monotonicity. As $a+b$ stays uniformly timelike, $B(b,\eta)\geq c_3t_\eta-O(h^2)$. Consequently $h^{-4}\int_{[0,a]}\exp[-c_0\tau^4(b+\eta)/h^4]d\eta=O(h^4)$ by integrating $O(t_\eta^3)$ spatial volume against a Gaussian on the scale $h^2$. The same holds with a,b swapped. At fixed positive $t_\eta$ the suppression is exponential.

These bounds exhaust the insertions, up to measure-zero boundaries.

| New vertices used as endpoints | Where the other insertions act | Bound |
|---|---|---|
| y only | z is interior below y, adding ξ to b | Bound 1 |
| z only | Middle vertex u above or below y, so $\eta=\pm(u-y)$ lies in one diamond and extends the opposite leg | Bound 2 |
| Neither, $u\prec z$ | Both affect the upper interval which contains the uniformly timelike x,z separation | Exponential beats the two volume factors |
| Neither, $z\prec u\prec y$ | $\eta=y-u\in[0,b]$, upper leg $a+\eta$, lower leg $b-\eta+\xi$ | Bound 2 then 1 for $t_\eta<t_b/2$. Larger times are exponentially suppressed |
| Neither, $y\prec u$ | Both in lower leg $b+\eta+\xi$, $\eta=u-y\in[0,a]$ | Split the exponential in half and use causal monotonicity to apply 2 and 1 |

In the last three rows both old vertices are integrated. An insertion must lie inside the chain to affect a count, ruling out incomparable placements. Choose ε and then h small enough that the bound on the remainder is below $dp_0/4$ and below $dp_0^2/4$. Markov's inequality gives $|D_yD_z Q_h|\ge d/2$ with probability at least $p_0/2$. Also $|\mathbb E D_yD_z Q_h|$ is bounded below by a positive constant. For this last assertion the main expectation equals H times the product of two factors $e^{-q}(1-9q+8q^2-4q^3/3)$, each above 0.97 since $q\leq\pi/2400$. Decrease ε further if necessary.

## Tightness and second moments

Choose y,z independently of the process with joint density f uniform over the pair sector. It has $\|f\|_\infty=O_\epsilon(h^{-4})$, and the same upper bound holds for its two marginal densities on the bounded domain. Under insertion of both points the likelihood relative to the original process of intensity $\rho=h^{-4}$ is $\rho^{-2}\sum_{y\ne z} f(y,z)$ by the Poisson series. Its second moment is bounded uniformly in h. In the squared sum, distinct points give 1, one overlap costs at most four marginal suprema divided by ρ, and two overlaps at most $2\|f\|_\infty/\rho^2$. The analogous one-point likelihoods also have bounded second moments. Thus any original tail probability tending uniformly to zero does so under all three insertions by Cauchy–Schwarz. Tightness would pass to the four-term difference. Instead that difference for the physical density exceeds $4d/(3h^4)$ in absolute value with uniformly positive probability (allow equality). This proves the claim. A single independent thinning has the same obstruction at its effective density.

For completeness the Poisson variance expansion used below is
$$
\operatorname{Var}(S)=\sum_{k\ge1}\frac{\rho^k}{k!}\int |\mathbb E D_{r_1}\cdots D_{r_k}S|^2\,d^{4k}r.
$$
On a bounded domain this follows by first checking the polarized identity on $Z_g=e^{-\rho\int g}\prod_i(1+g(r_i))$ for bounded simple g. The covariance is $e^{\rho\int gf}-1$ and the expected insertion derivatives are tensor powers of g. The span is dense by uniqueness of the generating series for counts on every finite partition. The isometry extends by completion. For each fixed k, integrating insertion differences against bounded test functions is continuous in $L^2$ by the insertion identity and finite Poisson count moments, identifying the extended coefficients. Here all functionals have polynomial count bounds. Restrict the k=2 term to the above sector to obtain **$\operatorname{Var} S_h\ge c h^{-12}$**.

## Exact averaging over thinning

**CONDITIONAL sufficient repair.** In a parent of intensity R, retain the detector and independently keep other points with probability $p=h^{-4}/R\leq1$. Let $\bar S$ be the exact conditional expectation over retention given the parent. The unconditional mean is unchanged. Each k-fold expected insertion derivative acquires $p^k$ since all k must survive. Replacing ρ by R in the variance formula therefore multiplies its kth contribution by $p^k$. In particular the variance is at most $p\operatorname{Var}(S_h)$ and at least $cp^2h^{-12}$ for the example.

For fixed bounded smooth data $\mathbb E S_h^2=O(h^{-16})$. Expand the squared triangle sum according to $j=2,3,4$ distinct vertices besides x. Simultaneous count support is bounded by the product of four fourth roots of single-leg Poisson tail probabilities by Hölder, even with overlaps. Retain exponential bounds just along a spanning tree rooted at x. Each new vertex integrates to $O(h^2)$ on bounded support since the radial measure at fixed time is at most a constant times $d\tau^2$. Thus the unscaled moment costs $O(\sum_j h^{-4j}h^{2j})=O(h^{-8})$ before squaring the physical prefactor.

For h tending to zero in fixed evaluator units, $Rh^{20}\to\infty$ suffices for mean-square convergence. The pulse requires $Rh^{10}\to\infty$ for that mode of convergence. The gap is open. These bounds presume exact subset averaging and smooth externally generated transports on **all** retained pairs. They entail no efficient implementation, quantum-state preparation or lower bound on detector averages over a macroscopic region.

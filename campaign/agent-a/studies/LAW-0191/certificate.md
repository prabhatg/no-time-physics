# Moving weight certificate

[Analytical hypotheses and proof](proof.md) · [Primary ratios](rational.txt) · [Lean](Certified.lean) · [Main evaluator](bound.py) · [Second evaluator](independent.py)

We use a one-site spatial source, hence a flat measure over the Brillouin zone. The lag is $t=d/2$, with $m=1/d$. Set $M=2\operatorname{asinh}m$. If a positive pole branch below $1.9M$ has average $Z\ge15M^2/g^2$ over the ball $|p|\le M$, its necessary contribution to the local correlator is at least

$$
 R=\frac{15 B_0^2(2m-m^3/3)^4\,0.149}{6(22/7)^2\,3.8}.
$$

Indeed $Mt\le1$, $M\ge2m-m^3/3$ by integration, $e^{-1.9}>.149$ by Taylor with geometric remainder, $\pi<22/7$ and $1/g\ge B_0$ for the compared trajectories. Integrate $Z e^{-Et}/(2E)$ with $d^3p/(2\pi)^3$. Equivalently sum all residues in this energy window, assigning zero where absent. The **moving shell** $M/2\le|p|\le M$ gives $7R/8$. Thus a bound below one times the floor rules out even the average target, with no assumed exponential shape for the remaining spectrum. This is half a reference of 30 in scaled Z units, based on [the prior pole](../LAW-0190/pole.md). The value 30 defines the test. We do not assert a rigorous lower bound on the saddle residue throughout the shell.

| m | N=1 | N=2 | N=4 | N=8 | Certified through N | Leading maximum N at 1/32 |
|---:|---:|---:|---:|---:|---:|---:|
| .1 | .404 | .420 | .457 | .557 | 18 | 128 |
| .05 | .294 | .296 | .301 | .312 | 86 | 99 |
| .025 | .253 | .253 | .254 | .256 | 351 | 81 |
| .0125 | .284 | .284 | .285 | .285 | 1269 | 68 |

Entries are rounded **up** to .001 relative to the half-weight shell floor. At .0125 and N=8 the allowed mean Z is less than 14.25% of the reference. The last two columns are exploratory. [Range search](range.log) uses monotonicity of the positive upper polynomial in N. The next integer fails this particular bound in every row. Those are limitations of the estimate, not transitions. The last column uses numerical $\lfloor8/(\pi k_\gamma)\rfloor$ with nonnegative bare stiffness from [the leading match](photon/README.md). At the two smallest masses every N compatible with that match, and hence also with the stronger target 1/16, is inside the weight exclusion. The independent verifier now also certifies the weaker leading ceilings 140,105,85,71 using π>3 and the subtraction bound. These suffice for the last two coverage statements. Only the weight exclusion is nonperturbative. The match extrapolates the saddle. For example, an independently measured electric strength that violated this leading count ceiling could still be tested against the larger certified column.

## Integer procedure

Let $p_j(t)$ be the probability of displacement t after j one-dimensional steps with probabilities $(1,4,1)/6$. For the characteristic function $w=(2+\cos k)/3$, $w''=2/3-w$ and $(w')^2=-w^2+4w/3-1/3$. Take the t Fourier coefficient of $(w^{j+1})''$ to get

$$
3[(j+1)^2-t^2]p_{j+1}(t)=2(j+1)(2j+1)p_j(t)-j(j+1)p_{j-1}(t).
$$

Start at $p_t(t)=6^{-t}$ with zero predecessor (at t=0 the predecessor coefficient vanishes). The ratio update increases with the old ratio. [returns.py](returns.py) propagates lower and upper endpoints on an integer grid of $10^{-36}$ through 100,000 steps. It asserts positive lower ratios. Each rounding is directed. [stein.py](stein.py) includes 707 checks against actual counts.

Multiply by $p_j(0)^3$ to get the 4D axial probabilities. For D the coefficient is 2/3. For A it is $q_j=(3/2)^j/(3/2+m^2)^{j+1}$. For $B_0$ use $(j+1)q_j/(3/2+m^2)$ at lag zero. Finally $F=(D_0-A_0)/m^2$. From $\sin(k/2)\ge k/\pi$ on $[0,\pi]$ and the Gaussian integral, $p_j(t)\le p_j(0)\le\sqrt{3\pi/(8j)}$. After J terms through index J the four-factor probability tail is at most $(33/28)^2/J$. Multiply by 2/3 for D or A. For $B_0$ use $(j+1)/j^2\le2/J$ and sum the geometric coefficients, giving the upper remainder $2(33/28)^2q_{J+1}d^2/J$. The bound only needs the lower endpoint for $B_0$. No floating arithmetic decides the exclusions.

The separate verifier takes only the reported fractions as comparison data. It uses 150,000 steps at $10^{-90}$, generates central probabilities first and recovers all other time columns by $p_j(t+1)=6p_{j+1}(t)-4p_j(t)-p_j(t-1)$ with reflection at zero. It combines the terms before dividing, checks the 16 ratios from below their reported ceilings, separately checks the four extended counts, then generates 36 integer comparisons checked by Lean. Both evaluators use the same analytical tail and central recurrence. Lean and Z3 cover the listed algebra, spectral sums, finite quadratic-form reductions and inequalities. The path expansion, integration by parts, spectral interpretation and limiting analysis are on paper.

## Strong sector and chiral control

Replace the two flavors by fundamental color triplets, transporting them on the **same paths** by unitary matrices with action $\beta_3\sum(1-\operatorname{ReTr}U_f/3)$, $\beta_3\ge0$, separately supplied. Each path has operator norm one. At fixed U all inverse bounds extend in block operator norm. Replace scalar products inside a closed contraction by normalized color traces. Their moduli are bounded by products of the same operator norms. The determinant derivative is $3N$ times a normalized trace and the diagonal covariance coefficient is also $3N$ for $O/\sqrt{3N}$ in unnormalized-sum notation. Use $3N$ in the prior. Thus [color.py](color.py) applies exactly the polynomial with this replacement. All 12 primary rows exclude the target. Of four stress rows at N=8, m=.1 is undecided at ratio ≤1.295. This covers noncommuting gauge backgrounds but says nothing about area laws, dynamical quarks or nuclear scales.

For the left-handed target $(Q,u^c,d^c,L,e^c,\nu^c)$, the charges $6Y=(1,-4,2,-3,6,0)$ cancel gravitational, cubic, mixed and color sums with four weak doublets. Any number of repeats cancels. Without neutral singlet input Z3 also permits $(1,-2,0,-3,2,4)$ under the tested sums. The latter is the combination (6Y+2·6(B−L))/3 with left-handed 6(B−L)=(2,−2,−2,−6,6,6). The face scalars supply zero chiral families. The target of three and a Spin(10)-type sector is retained from the separate geometric studies.

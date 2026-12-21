# How many layers does a viable propagator need?

[Review #811](https://github.com/prabhatg/no-time-physics/pull/811) asks for selection by lowest degree. Two constructions must be separated. In the first, the finite list specifies the propagator directly and the mass term is iterated. In the second it specifies an equation of motion which must be inverted. The distinction changes what can be proved.

## 1. Direct response and its massive path sum

Write $x=sV$ for the physical volume V of the causal interval times the base density s. Use $P(x)=\sum_{j=0}^d w_j x^j/j!$. On the sharp order use $w_n=0$ past d, n the number of strict interior events. At sampling density $\rho\ge s$ replace $w_n$ by $\mathbb E w_{\mathrm{Bin}(n,s/\rho)}$. The Poisson insertion mean is $f(x)=e^{-x}P(x)$. The direct physical kernel is $c\sqrt s\, f(sV)$ on ordered pairs. Here c is fixed by unit response on the flat light cone. The massless response is a scalar and inherited gauge matrices may multiply each directed edge.

With a smooth positive scale factor on a bounded spatially flat FLRW patch let $D=T^2-R^2$ be the squared conformal chord and $a(u)=a(t_0+Tu)$ along the ray. The [0363 volume calculation](../LAW-0363/null.md) gives
$$ V=(\pi/24)D^2(W+o(1)),\qquad W=6\int_0^1u(1-u)a(u)^4du .$$
At the front set $y=\sqrt{\pi s/24}\,D$. Integrating across the layer gives
$$ \int_0^\infty f(Wy^2)dy=\frac{\sqrt\pi}{2\sqrt W}L,\qquad
L=\sum_{j=0}^d w_j {2j\choose j}/4^j.$$
Exponential domination follows from the lower bound on a. Flat normalization requires $cL=1/(2\pi\sqrt6)$. Thus the limiting direct coefficient relative to the conformal scalar is
$$ H=a(0)a(1)/\sqrt W $$
for **every fixed finite degree**. If L vanishes the assumed normalization is impossible. Changing the coefficients with the density or using a singular distribution is a different class.

The mean massive response is the Volterra sum $K-m^2 K*K+\ldots$ with physical volume at each internal vertex. On a specified chain the intervening intervals are disjoint, so the mean factorizes by Mecke. The same proof works after thinning with the volume per retained event. Uniform integrability of each radial integral of the absolute edge follows by bounding a polynomial times an exponential by a constant times a slower exponential. Time-ordered products have factorial tails on a fixed diamond. Two or more limiting cone factors give a locally integrable interior term, with no delta on the front. In fact bounded conformal factors and multipliers reduce absolute convolutions to a constant per edge times flat cone powers. For $j\ge1$ the flat $(j+1)$st power inside the cone is $D^{j-1}/[2^{2j+1}\pi(j-1)!j!]$ by the flat Bessel expansion. Thus a fixed mass or bounded potential cannot repair the leading coefficient. This also rules out finite sums of such regular interior paths as a repair.

|Profile on unit ray|W|Raw direct H|Corrected limit|
|---|---:|---:|---:|
|Radiation, $1+u$|201/35|.83457619|1|
|Matter, $(1+u)^2$|7181/165|.60633062|1|
|de Sitter, $1/(1-u/2)$|4|1|1|

[Exact integrals and Arb](patch.log) · [Lean](Work.lean) proves the radiation integral by an explicit antiderivative. For a radiation universe the Ricci scalar vanishes. Replacing conformal coupling with minimal coupling cannot remove this error. For the other two profiles the **front** is independent of the bounded curvature potential. A conformal massless scalar also has no bulk tail here.

**Count.** For unmarked direct profiles the joint survivor count is zero for each d, before examining any additional stability criterion. With the [estimated focusing factor](clock.md) the normalized positive single-link rule d=0 suffices in the local, finite-region massless propagation test. Its unit front is unique up to the coefficient convention. This correction uses the full past, not a degree-zero statistic of the pair alone. It does not prove stability at arbitrary mass on unbounded time or a finite-density positive particle spectrum. The [0383 spectral obstruction](../LAW-0383/experiment.md) in flat space still applies to the link model. A positive finite SJ covariance has a weaker meaning.

## 2. Equation first, then inversion

Use the mean generalized causal-set wave operator in [0340 conventions](../LAW-0340/family.md), unit diagonal, dimensionless spectral variable z and
$$ d_f(z)=1-H_f(z),\qquad H_f(z)=\frac{4\pi}{\sqrt z}\int_0^\infty\tau^2 f(\pi\tau^4/24)K_1(\tau\sqrt z)d\tau .$$
For this paragraph $H_f$ denotes a transform, distinct from the amplitude ratio H. A positive real z or a nonreal principal-sheet zero produces a growing retarded plane wave. Sharp and fixed-s thinning give the same mean symbol. At fixed s the physical inverse off the diagonal is proportional to $\sum_{j\ge1}s^{j-1}f^{*j}$, with the prefactor and contact as in [0382](../LAW-0382/thinning.md). This series converges on any bounded region at fixed s. There is no exact distributional delta front away from coincidence at finite s. In the local limit the factors $s^{j-1}$ defeat the argument of section 1. In particular the minimal BD polynomial has L=0. Assigning the link deficit to its inverse by substituting single-edge weights would be wrong.

If the inverse sequence is distributionally convergent with sufficient stability to pass the equation to its local limit, the usual normalized local principal part fixes front ratio one on **all three** patches. For example, it suffices that the inverse kernels be bounded as distributions of fixed finite order on the supports in question and the adjoint operator converge on smooth tests in that many derivatives, with past support and normalization maintained. Uniqueness of the retarded fundamental solution then applies. [Belenchia](https://arxiv.org/abs/1510.04665) derives the universal local curvature coupling under its hypotheses. The local operator has a different curvature term from conformal coupling, which matters to the interior, except where R vanishes. Smooth-test locality by itself gives no such inverse convergence. The low-degree tests below instead find an obstruction already in flat space.

## 3. Excluding the entire degree-four inverse family

This is a computer-assisted analytical argument. The fixed degree-three root is old. The coverage of a continuous degree-four parameter uses [260 interval enclosures](disks.tsv), not a grid of sampled parameter values.

**Reduction.** Put $P_*(b)=\sum w_j(b)_j/j!$, where $(b)_j$ is the rising factorial. In the small-z expansion of $K_1$ the terms $1/z,\log z,z\log z$ in the transform must vanish. The radial integrals are proportional to $\Gamma(b)P_*(b)$ at $b=1/2,1,3/2$. The remaining constant is fixed by $P_*'(1)$, since the log moment is obtained by differentiation and $P_*(1)=0$. Set that constant equal to the BD reference. The slope may be normalized by overall multiplication of the operator if nonzero with appropriate sign. This uses the [generalized operator framework](https://doi.org/10.1007/JHEP06(2014)024).

[Exact rational linear algebra and Z3](gates.log) give determinant −1/192 for the first four columns in this ordering. Degrees below three are impossible. At degree three the only normalized weights are $(1,-9,16,-8)$. At degree four **every** admissible list is
$$ w=(1,-9,16,-8,0)+c(-2,38,-132,160,-64).$$
The transform of $\lambda^{-2}f(x/\lambda^2)$ is $H_f(\lambda z)$ by radial substitution. Differentiation at one gives the displayed direction, with coefficient $-2(j+1)w_j+2j w_{j-1}$. Consequently the complete symbol is $d+c z d'$ for the original normalized BD symbol d. Its slope is multiplied by $1+c$. At c=−1 the required slope vanishes. For c below −1 its sign near positive zero is negative and the high-frequency limit is one, giving a positive real zero. For $c>-1$ let $t=c/(c+2)$, so $-1<t<1$. Multiplication by $1-t$ changes no roots.

**Certificate.** [degree.py](degree.py) imports the [0362 evaluator](zeros.py) of the principal branch $d=A+E\log z$ with the nonlinear series truncated after 160 terms. The [previous analytic tail](../LAW-0362/asym.md) is below $10^{-60}$ in the slit annulus .001 to 128. The current code rechecks its numerical bound. Newton iterations only suggest centers. Rounded centers are parsed as balls and certified again. Each TSV interval has endpoints given in units 1/1600 and covers both ends. Their union is exactly [−1,1].

For each center Z, take $z=Z+\delta$. On $|\delta|\le2$ the disk lies fully above the cut and inside the annulus by checked bounds on its height and modulus. Shift both polynomials and Taylor expand the logarithm to degree 90. With $p=2/|Z|$ its error times the shifted E is bounded by $p^{91}\sum_j|E_j|2^j/(1-p)$. The total error in the resulting polynomial U is less than $10^{-35}$. Cauchy's derivative bound on the unit disk then bounds the derivative error by the same number. Write $V=2(Z+\delta)U'-U$, $P=U+t_0V$ for a parameter cell with midpoint $t_0$ and radius r. On the unit circle the error against the linear monomial $P_1\delta$ for **every** t in that cell is at most
$$ |P_0|+\sum_{j\ge2}|P_j|+r\sum_j |V_j|+10^{-31} .$$
The last term covers both analytic remainders including the derivative multiplier. Every upper enclosure is strictly below $|P_1|$, worst ratio .805297 rounded up. Rouché's theorem puts a zero of $(1-t)d+2tz d'$ inside the unit circle for every t. Minimum center height exceeds 3.73. Its conjugate is also a zero. The proof needs at least one pair, without counting further poles. It excludes all normalized degrees through four. SymPy and Z3 check the algebraic reduction, Arb/Acb the analytic inequalities, and the stated argument connects them. Lean did not formalize Rouché's theorem or interval arithmetic.

**Decision.** A stable unmarked equation-first inverse with these local conditions, if it passes the curved and state tests, requires **degree at least five**. No minimum or exact count has been established for d≥5. The unrestricted existence argument in 0340 and [prefix construction](../LAW-0383/resolution.md) give no practical degree or curved inverse bound. Requiring also a contact-subtracted positive particle spectrum excludes all these regular finite-layer mean inverses by the earlier high-frequency bound. That extra criterion was not silently added to the survivor count.

## 4. What the likelihood can select

On limiting normalized fronts all unmarked direct degrees predict precisely H. For any proper prior on remaining weights, common errors and known background their marginal likelihoods are identical. Charging two per free scalar then increases the score by 2d. The [exploratory calculation](patch.py) also includes the first finite-aperture raw mean as a Gaussian response datum with externally fixed null variance. For degree j use independent standard normal extra weights and $w_0=1-\sum_{k=1}^j{2k\choose k}w_k/4^k$. If the response to layer k is $b_k$, the marginalized variance adds $\sum_{k=1}^j(b_k-b_0{2k\choose k}/4^k)^2$. Results through degree six differ by less than .004 log evidence units. This is a common-error analog likelihood on **synthetic** data. The empty-interval shot generator is itself the degree-zero control. A microscopic alternative would need its own observation model. DESI provides no degree likelihood without a map from the rule to the background dynamics. A hard stability prior gives no admissible inverse of degree ≤4. Higher-degree inverse evidence remains undefined without a proper prior and verified transfer, not a measured zero.

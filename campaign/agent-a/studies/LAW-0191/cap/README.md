# What survives removing the auxiliary cap?

**For the full logarithmic disk at m=.0125 and N=1,000,000, the local spectral weight of the normalized physical bilinear below 1.52 constituent rest units is less than $10^{-40}$.** This holds in the vacuum limit with spatial Dirichlet walls described below, for every nonnegative Wilson coupling. The energy unit here is the **bare** $E_0=2\,\mathrm{asinh}(m)$, not the measured charged mass. The result excludes a conspicuous low branch in this observable at this finite N. It cannot exclude an arbitrarily weak pole, locate a threshold in measured mass units or fix a speed.

[Initial challenge](plan.md) · [Parameter scan](scales.log) · [Lean reductions](Cap.lean) · [Z3 checks](checks.py) · [Matrix controls](test.py)

This internal adversarial review independently derives the hard-cap bound suggested by the lead and extends it to the primary [LAW-0190 disk](../../LAW-0190/stability.md) with barrier coefficient one. The full-disk extension uses average disagreement of two heat baths. It does not assume that **every** site in an infinite sample obeys the cap. That event can have zero probability. All bounds concern the face theory, with no assumption of a causal-order realization.

## Ensemble and comparison

Use the earlier positive transfer action with N replicas, unnormalized local $O=\sum_a\phi_{1a}^*\phi_{2a}$ and σ coupling as in LAW-0190. Measure $O/\sqrt N$ with no arbitrary overlap rescaling. Write $m=1/k$, $k=10,20,40,80$. Work on a spatial box of arbitrary finite side with zero exterior corner fields, keeping full centers and gauge links on a larger lattice. This imposes a principal spatial restriction on the charged kernel. Take periodic time $T\to\infty$ first, then optionally a spatial exhaustion. These boundary conditions keep slab positivity and remove the massless constant mode from the intermediate comparison kernels. Do not apply the proof directly to a finite periodic spatial torus. Any limiting state on this exhaustion obeys the local bound.

Condition on the entire gauge field U. For fixed σ write R for the conditional two-flavor inverse, and $G_b$ for the positive zero-connection scalar Green kernel of mass squared $m^2(1-b)$. The argument only uses $g>0$. With site cap $|\sigma|\le b m^2$, the Neumann path expansion gives
$$
 \|R_{ij}\|_2\le G_b(i,j),\qquad |R_{12}(i,i)|\le (G_b-G_0)(i,i).
$$
Indeed the diagonal flavor transports have norm at most the free step weight, and a flavor switch has norm at most $bm^2$. An off-diagonal entry requires at least one switch. At $b=1$ convergence follows from spatial killing in a finite box. Conditional Wick contraction F for $O_x O_y^*/N$ contains the product of two diagonal-flavor lines between x and y, plus N times a product of local off-diagonal entries at x and y. Relative flavor rotation makes the latter single means zero after integrating σ, **even at fixed U**. This symmetry is necessary.

For sufficiently large T, uniformly in spatial size and U,
$$
 G_1(i,j)\le C=3,\qquad (G_1-G_0)(i,i)\le .1 .
$$
To verify this, restore the infinite spatial lattice for the positive path sums. With $r=\max_\mu |p_\mu|/\pi$, the massless symbol $H\ge r^2$ by the product form and $\sin(|p|/2)\ge |p|/\pi$. In infinite time the diagonal Green integral is at most $\int_0^1 4r^3/r^2\,dr=2$. The difference is bounded by $2m^2\log(1+1/m^2)<.094$. The periodic-time sums converge since after integrating three spatial components the massless singularity is integrable and continuous in temporal momentum by dominance. This explains the strict slack in C and .1.

## Smaller disk

Set $q=1/4$, $K_{ij}=G_q(i,j)^2$, $\gamma=3.3m$. Use the weighted row norm $\max_i\sum_j |K_{ij}|e^{\gamma d_T(i,j)}$ with shortest temporal distance. This norm is submultiplicative. It is at most 49 for sufficiently large T. To see this, majorize by the spatially unrestricted kernel. In infinite time the signed weight $e^{\gamma t}$ gives the integral of $|H_q(p+i\gamma\hat t/2)|^{-2}$ by Parseval, where $H_q=H+(1-q)m^2$. The shifted real part is at least
$$
 r^2+(1-q)m^2-\sinh^2(\gamma/4)\ge r^2+.06m^2 .
$$
The signed integral is at most $2\log(1+1/(.06m^2))<24$. Both signs bound the absolute weight by 48. The free line at each spatial momentum decays as $e^{-E|t|}$ with $E\ge2\,\mathrm{asinh}(m\sqrt{1-q})>\gamma/2$. Summing its periodic images gives convergence in the weighted square norm and justifies 49 on long cylinders.

After integrating matter the conditional log density has mixed directional derivative at distinct sites bounded by $2N K_{ij}$ for unit complex displacements in σ. This follows from the trace of two R blocks and two local off-diagonal insertions. A change in site j gives an oscillation in the conditional log likelihood at site i bounded by $2N K_{ij}(2qm^2)^2$. Total variation is bounded by a quarter of the oscillation. Interpolate the log densities and bound the derivative of any event probability by its Bernoulli variance times that oscillation. Thus the matrix of conditional influences is bounded by $D=2Nq^2m^4 K$, allowing even a superfluous diagonal. Its weighted norm is at most
$$
 c=49Nm^4/8 .
$$

For completeness, coupled random-scan updates of two laws preserve each marginal. At the chosen site use a maximal coupling. The expected mismatch is at most the direct conditional discrepancy averaged over the first law plus D times the vector of previous mismatch probabilities, by telescoping sites. Starting with the correct marginals, iterating the affine majorant for the random scan bounds the limiting upper mismatch by $(I-D)^{-1}$ times the direct discrepancies if $c<1$. No stationarity assumption on a *joint* coupling is needed. For real functions f,h, tilt by $\exp(\epsilon h)$ and divide the comparison by $|\epsilon|$ before taking ε to zero. This gives the covariance bound $\delta f^t(I-D)^{-1}\delta h/4$ with single-site oscillations δ. For complex functions four real terms suffice.

A local off-diagonal R entry at x has oscillation at i at most $2qm^2 K_{xi}$ by the resolvent identity. Thus the two Wick terms are bounded jointly by the entries of
$$
 K+4Nq^2m^4 K(I-D)^{-1}K .
$$
In particular the capped conditional correlator is bounded by $A e^{-\gamma d_T(x,y)}$, $A=49(1+c)/(1-c)$. For this smaller disk the vacuum bilinear has **no** spectral support below γ when $c<1$. This conclusion requires positivity of the transfer after averaging gauge fields. A fixed arbitrary time-dependent U need not possess such a spectral representation.

## Return to the original full disk

At each site put $s=|\sigma|/m^2$. Holding all other sites fixed, the radial derivative of the log determinant weight divided by N is bounded in absolute value by $2m^2(.1)\le .002$, using the off-diagonal bound. The local barrier is $f(s^2)=-\log(1-s^2)-s^2$. For $s\ge1/4$ and $z\le1/\sqrt{128}$,
$$
 f(s^2)-f(z^2)-.002s
 \ge s^4/2+s^6/3-1/(2\cdot128\cdot127)-.002s
 \ge .0014 .
$$
The $\sigma^2$ cost in modulus only improves this comparison. Integrating on each radial ray bounds the conditional probability of exceeding q by $p=128 e^{-.0014N}$, or one if smaller. This bound is independent of the exterior.

Compare the full and capped laws at fixed U. The direct discrepancy at i between its full conditional and the capped conditional on the **clipped** full exterior is bounded in mean as follows.

1. Restrict site i alone to the cap, at TV cost at most p.
2. Clip every exterior site radially to q. For fixed i on the smaller disk, the local inverse block changes by at most $C m^2\sum_j G_q(i,j)1_{\{s_j>q\}}$. This uses the resolvent identity with one capped and one full inverse. Differentiate the conditional log weights in site i to compare the two exteriors. The flavor trace contributes $2N$ times this bound. Multiply by the diameter $2qm^2$, divide by four and average. Since $\sum_j G_q(i,j)\le 1/[(1-q)m^2]$, the resulting TV cost is at most $N m^2 p$.
3. Couple the capped conditional on the clipped exterior to that on the second chain's actual exterior using D. Clipping does not change an already matching coordinate. The previous iteration therefore bounds every mismatch probability by $d=p(1+Nm^2)/(1-c)$.

Compare F on the two coupled configurations. At a mismatch the field difference is at most $2m^2$. The expected change of each inverse block is bounded by $2C d/(1-q)$ by the resolvent identity again. Each product has two factors of norm at most C. With slack, uniformly in U,
$$
 |\langle F\rangle_{\rm full}|
 \le A e^{-\gamma d_T(x,y)} + B e^{-.0014N},\qquad
 B=\frac{8 C^2\cdot128(1+N)(1+Nm^2)}{(1-q)(1-c)} .
$$
We only average this inequality with the full law of U. The corresponding capped theory would generally have a different U marginal.

## Spectral consequence and failed regimes

For the same spatial site at positive lag t, positivity gives $W(\Omega)\le e^{\Omega t}\langle O(t)O(0)^\dagger/N\rangle$ in the vacuum, where W is total spectral weight up to Ω. Take $\Omega=1.52 E_0\le3.04m$, $n=\lfloor N/2600\rfloor$, $t=kn$. Then
$$
 W(\Omega)\le A(31/40)^n+B\,2^{-\lfloor N/3100\rfloor}.
$$
The same proof applies to a normalized spatial sum with a factor at most the number of spatial sites, by Cauchy–Schwarz or the entrywise bound. If a finite cube with Dirichlet walls is used, the constant profile is a **zero-wave spatial smear**, not an exact momentum eigenstate. Translation-invariant thermodynamic limits bound the local, momentum-integrated weight. A bound at one exact point of a continuous momentum spectrum would require extra regularity.

At m=1/80 and N=$10^6$, c=.14953613, A<67 and B<$3\times10^{12}$. The rational expression is below $10^{-40}$ (direct evaluation $2.06\times10^{-41}$). In a $128^3$ spatial box the normalized constant profile gives at most $4.32\times10^{-35}$. In contrast the earlier leading pole **scale estimate** for $\lvert p\rvert<.1E_0$ is $1.73\times10^{-10}$ per site, obtained with the rest value $31.473 E_0/(2\cdot1.495585\,g^2)$ times the momentum-ball fraction. This comparison uses approximate continuum residues, not a rigorous lower bound on a finite-N spectrum. It falls well inside the 1% target as a scale comparison. For N≤1024 the full-disk discrepancy bound is useless. At $10^7$ even the capped contraction test fails at this mass. There is no contradiction with the fixed-mass N→∞ result. The proof excludes neither a tiny residue nor a higher energy branch. A shallowly bound Coulomb state near twice the constituent mass can escape the window.

[Exact arithmetic](scales.py) checks the conservative rational margins. [Finite controls](test.py) independently perturb phases on a restricted coarse transition matrix and compare inverses and mixed derivatives with their bounds. [Lean](Cap.lean) checks eight algebraic reductions, including the final integer exclusion, and [Z3](checks.log) has six unsatisfiable and three satisfiable cases. The coupling, path domination and spectral arguments above are analytical. Run `bash replay.sh` with the study environment.

Duration is read in prescribed transfer steps. Length and spatial boundary are supplied. A fundamental metric producing the same records remains possible.

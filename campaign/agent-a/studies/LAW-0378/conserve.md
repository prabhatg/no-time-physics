# When a vacuum transfer can pay its energy bill

[Design](conserveplan.md) · [Code](conserve.py) · [Every path and two refinement levels](conserve.log)

**The expansion can remember the order of events even when the vacuum forgets.** In a finite homogeneous exchange model, the same three increments with the same final vacuum density give opposite shifts of the held-out expansion rate. A positive reservoir can support all six permutations. A smaller one can select which permutations survive, changing the fourth moment test.

## A closed background calculation

Use a spatially flat expanding FLRW cell of unit comoving volume, signature $(-,+,+,+)$, with dust and vacuum only. Take $c=1$, reduced Planck mass M, fixed $H_*>0$, and density unit $3M^2H_*^2$. Set $u=(a/a_0)^3$, initial $u=1$, vacuum density V, dust density $m/u$ and $h=H/H_*$. Use the dimensionless four-volume per initial physical volume $s=H_*\int u\,dt$. Between transfers,

$$
h^2=V+m/u,\qquad du/ds=3h,\qquad dV=dm=0.
$$

At $s_i=i/5$, a mark $X_i$ transfers **density** to the vacuum,

$$
(V,m)\longmapsto(V+X_i,m-u_i X_i),\qquad u_i=u(s_i).
$$

V starts at 4. Reject a proposal at its first negative V or m. There is no clipping, bailout or redraw. Rejecting a path is a feasibility diagnostic. A theory evolving after an unaffordable proposal needs its own update law. All three blocks have exactly the same four-volume. Their scale-factor ratios and proper durations depend on the prior marks. The time variable s and the three triggers use the supplied metric, comoving foliation, initial volume and $H_*$. No clock or absolute distance is derived. Here the proposed marks are impulses of physical density, **not** increments of a stochastic action whose density is computed by dividing by accumulated volume.

The comoving energy obeys $d(uV+m)=V\,du=-p\,du$ even through a jump. Each transfer keeps $h^2$ continuous and changes p by $-X_i$. The total pressure, density and conservation law imply $\dot H/H_*^2=-3m/(2u)$ between jumps. Its right-minus-left change is $3X_i/2$. This gives a way to read the three marks from calibrated slopes, provided the assumed dust and vacuum exhaust the stress. A perfect cosmological constant alone would have no jumps.

At any later $U>u_3$, comparison with the no-transfer evolution at the same U gives
$$
\delta h^2(U)=\sum_i(1-u_i/U)X_i .
$$

One transfer has a delayed effect of its own sign. At zero net transfer the later term reduces to $-\sum_i u_iX_i/U$. For $X=(1,0,-1)$ it is strictly positive. For the reversed order it is strictly negative, even though $u_i$ is recomputed on each history. A positive excursion raises the comoving energy by the extra pressure work during intervening expansion. This explains why the terminal sum is insufficient.

**Held-out reading.** Use the first two slope changes and the constraint of zero terminal sum to determine the third transfer. Use the measured trigger volumes or evolve from the initial data. Reserve $h^2(12)$ for comparison. With $m_0=20$, the shifts for the two sequences above are $+.291\pm.000107$ and $-.2798\pm.0000993$, respectively. These are numerical enclosures in units of $H_*^2$, without instrument errors. A null sequence gives zero. This conditional prediction requires acceleration and volume data independent of the final expansion reading. Recovering the acceleration by differentiating the same fitted expansion curve would confound that test. No survey precision or observational detection follows.

## Conditioning and redshift

For $Q(x,y,z)=(x-y)^4-(x-y)^2(x+y-2z)^2$ the cyclic sum is identically zero. Uniform permutations of $(1,0,-1)$ therefore give zero mean. Conditioning iid uniform proposals from $\{-1,0,1\}$ on sum zero instead adds the all-zero triple with equal weight. This symmetric conditioning still gives zero. Dust nonnegativity is an ordered sequence of inequalities $m_0\ge\sum_{i\le j}u_iX_i$ for every prefix j. These are generally asymmetric.

|Initial dust|Survive out of six permutations|Mean Q on surviving permutations|Survive out of seven zero-sum triples|Mean Q on surviving triples|
|---:|---:|---:|---:|---:|
|20|6|0|7|0|
|7/2|5|8/5|6|4/3|
|1|0|undefined|1|0|

For $m_0=20$, monotone h bounds $u_3\le1+(9/5)\sqrt{24}<10$. A single positive unit is always affordable. For $m_0=7/2$, the proposal $(0,1,-1)$ alone fails at the second transfer. Its Q is −8. Conditioning on survival therefore gives the positive entries in the table. At $m_0=1$ a null average among survivors can hide loss of all nonzero proposals.

The quantities that contribute to final dust density carry factors $u_i/U$. With $m_0=20$ and all six permutations surviving, $\mathbb E Q(u_1X_1,u_2X_2,u_3X_3)$ falls in $-2060\pm3.79$. For final dust contributions divide by $12^4$. Redshift alone can spoil the raw statistic. Reconstruct $X_i$ by dividing each comoving transfer by its own $u_i$, or use the slope jump above. This corrects redshift but cannot restore missing histories. Changes in the total expansion rate in three bins are not directly the X marks either.

**Enclosures.** The code bounds u, m in integer units of $10^{-14}$. Across a substep of width b in s, h decreases. An upper bound on the next u is $u_{hi}+3b\sqrt{V+m_{hi}/u_{lo}}$. A lower bound is $u_{lo}+3b\sqrt{V+m_{lo}/u_{next,hi}}$. Square roots and products are rounded outward by integer arithmetic. Transfer updates use interval endpoints. The code repeats with 128 and 2048 substeps per block, checks overlaps, positivity classifications, jump continuity, and both formulas for the held-out shift. Arb evaluates the derived interval quantities. Dependence between intervals can widen bounds.

## Scope of the conservation test

[Wands, De-Santiago and Wang](https://arxiv.org/abs/1203.6776) give the covariant interacting-vacuum framework. With $T_V^{\mu\nu}=-Vg^{\mu\nu}$ the matter equation must include $\nabla_\mu T_m^{\mu\nu}=\nabla^\nu V$ in matching units. The homogeneous construction supplies its temporal projection with no spatial gradients. Different neighboring histories would also require momentum exchange, possible walls and a causal mechanism. The prescribed global trigger is not a derivation of that mechanism. Spatial homogeneity does not entail temporal exchangeability. The latter is a law for proposed marks.

[LAW-0168](../LAW-0168/README.md) tested membranes and radiation, including the pressure left after compensation. [LAW-0375](../LAW-0375/ever.md) bounded rises of a canonical mass-coupled scalar. This discrete dust interaction assumes another transfer channel. It does not generate an arbitrary vacuum walk from that scalar. The zero-sum conditional histories here are a test ensemble, not evidence that a causal source knows a future endpoint. The one-component plus dust split is supplied. An additional unknown fluid could move pressure and weaken the inference of $X_i$ from slopes. A perturbation calculation, a microscopic rate, stable matter production and measurable local clocks remain open.

# Vary the whole causal action before assigning a force

[Action quadrature](insert.md) · [Bounds](bounds.py) · [Enclosures](bounds.log) · [Finite test](finite.py) · [Output](finite.log) · [Raw mixed pairs](finite.dat) · [Flat trace](trace.md)

## Trial and assumptions

Start from the order action tested on constant curvature in [LAW-0345](../LAW-0345/patch.md). Let $dw=dV/k^4$, $v_{yx}=\int_{y\prec z\prec x} dw(z)$ and
$$
 S=\int dw(x)-\int_{y\prec x}dw(x)dw(y)\, W(v_{yx}),\qquad
 W(v)=e^{-v}(1-9v+8v^2-4v^3/3).
$$
On cells use sums of weights, keeping order fixed. In the continuum this is the ensemble **mean**, for a sprinkling with a binomially thinned four-layer list. The shape, dimension, physical event density, k and action prefactor are independent inputs. Under a conformal intervention the causal support stays fixed, but the distribution of sampled counts changes. This distinction is necessary for interpreting the derivative. Traceless tests instead require movement of the light cones.

Let $D_z$ be the coefficient of a unit change of dw at z. The exact first variation is
$$
D_z=1-\int_{y\prec z}W(v_{yz})dw(y)
-\int_{z\prec x}W(v_{zx})dw(x)
-\int_{y\prec z\prec x}W'(v_{yx})dw(y)dw(x).
$$
Each of the last three terms has a different physical origin. The first is the added event's own past. The second reweights future events that use the new point as a source. The last changes their interval counts even when neither source nor receiver is at z. For a prescribed matter pair coupling, multiply the entire contribution of each pair by its fixed transported bilinear, including in the interior term. If the state changes, its derivative must also be included or supplied by its own equations of motion. A cosmological term adds only a constant to D.

With reduced gravitational mass M, the gravitational action for the stated normalization is $M^2(4/\sqrt6) k^2 S$. In a region with vacuum stress $T_{ab}=-\rho g_{ab}$, a conformal variation changes the matter action by $-\rho\,\delta V$. Therefore the necessary interior trace test is
$$
 \frac{\rho}{3 M^2 H^2}=\frac{4 D_z}{3\sqrt6 (Hk)^2}.
$$
This uses the **same** incoming renormalized scalar as the previous calculation. It is conditional on that local field completion. A finite patch boundary prescription for matter could change its stress. The test uses zero additional vacuum constant, and a pass would still leave the traceless equation.

## A bound before quadrature

Take an expanding flat de Sitter patch, H units, P=30 e-folds before z and F after. Put $\alpha=4\pi/[3(Hk)^4]$. Define
$$
 A=\alpha\int_0^P(1-e^{-u})^3du,\quad B=\alpha\int_0^F(e^u-1)^3du .
$$
These are the unweighted past and future cone volumes in k units. Any interval in the slab obeys $v\le \alpha(P+F)$ by the physical past-radius bound $H^{-1}$ at each time. At both inherited mass ratios μ=.1,.3 and every F through 30 this upper bound is below .057. On this interval $W''>0$, $-10\le W'\le0$ and $W\le1$, by the polynomial or [Lean](Variation.lean) strictLoss for the second-derivative sign. Thus
$$
 1-A-B\ \le D_z\ \le 1-A W(\alpha P)-B[W(\alpha F)-10 A].
$$
In particular the last bracket exceeds .45 by Arb in every case. An exploratory .47 lower estimate failed at μ=.3 and F=30. The sign test uses the enclosures themselves. At F=0 the derivative is positive. For F≥5 through 30 the upper bound is negative in both cases. A finite smearing around z retains strict signs by continuity. The independent [five-dimensional quadrature](insert.md) also estimates the interior cancellation.

|μ|F=0|F=3|F=5|F=10|F=30|
|---|---:|---:|---:|---:|---:|
|.1|.999673|.974724|−11.2577|−4.12745e7|−4.70355e33|
|.3|.976457|−.533652|−732.466|−2.34012e9|−2.05034e35|

All 20 comparisons with the two ξ values miss a 1% relative match to the signed scalar fractions. F=0 is a one-sided endpoint diagnostic. The interior comparison F=3 versus F=5 at μ=.1 already reverses the sign. At F=30 the interior correction cancels only .328% and 30.12% of the future endpoint. At much greater depth the small-volume bound no longer applies. [Asymptotic analysis](insert.md) actually reverses the sign once more. No single constant can remove dependence on F at fixed local geometry.

This excludes the direct interpretation of this global gradient as an already recorded causal force. Ordinary variational equations can have symmetric kernels and causal initial-value solutions. This experiment alone gives no signal from the future. The [matter oscillator](ward.md) and [gauge network](loop.md) make the distinction experimentally meaningful in finite models.

## Flat-space extension to an entire family

At fixed k consider the mixed derivative for disjoint, strictly spacelike-separated perturbations. Both can enter only as interior points of the same diamond. In units k=1 the pair kernel is
$$
 -\int_{y\prec z,w\prec x} W''(V_{yx})\,dV_y dV_x .
$$
For the four-layer model all terms have positive sign if the separation exceeds 3.1. The [transverse-boost computation](trace.md) finds a linearly growing term even for compact probes, giving no infinite-volume Hessian on all tests under this exhaustion.

**Generalization.** A nonzero polynomial P times a decaying exponential $W(s)=P(s)e^{-\beta s}$, $\beta>0$, has a second derivative of eventually fixed nonzero sign. The leading coefficient of the polynomial in that derivative is multiplied by $\beta^2$. The same holds for finite sums with distinct positive decay constants after combining equal rates, by the slowest nonzero term. Choose all cross separations large enough that $\pi L^4/24$ exceeds the last sign change. Restrict the proper duration and the longitudinal displacement of enclosing diamonds to a compact region with positive translation volume, strictly away from all tangencies. The transverse boost factor then supplies a term of at least constant magnitude times slab depth. Contributions elsewhere have the same sign. This argument covers every nonzero finite layer polynomial at fixed scale, including lists that cancel any finite number of flat moments. Adding a local contact, Einstein term or local higher-curvature counterterm gives zero mixed derivative on these separated supports.

There is a stronger distinction between absolute convergence and signed prescriptions. A continuous W with any nonzero second derivative on an accessible interval allows an absolute divergence by choosing L just smaller than the corresponding proper duration and restricting durations to the same-sign interval. The latter argument alone cannot rule out conditional cancellations for oscillatory tails. A different exhaustion, additional variables, a boundary action, varying k during the limit or a physical finite age changes the problem. Neither a negative-norm pole nor a breakdown of local general relativity follows from this off-shell obstruction.

## The smallest finite witness and a causal replacement

A finite partial order shows why symmetrizing a past-only rule is insufficient. In a diamond $a\prec i,j\prec b$ with incomparable i,j the mixed derivative is $-w_aw_bW''(w_i+w_j)$. It vanishes if either outer endpoint is absent. No sum of a strictly order-retarded matrix and its transpose can have this entry. The first nonzero example occurs on four elements. [Exhaustion](finite.log) of all upper-triangular transitive relations gives 1 of 40 labelled orders at four events and 31 of 357 at five events with at least one such witness. Labels are constrained to be topological, so these fractions have no physical probability interpretation. The central difference at step 10⁻⁴ agrees to relative error below $2.1\times10^{-8}$ at both cell weights .01 and .1. The finest step loses precision and misses the prescribed tolerance in both cases.

A concrete alternative is the action increment when a whole causal layer is appended:
$$
 R_z=1-\int_{y\prec z} W(v_{yz})dw(y),\qquad S=\int R_z dw(z).
$$
Each interval is complete at its own top, so the increment can be stored immediately and is invariant under every compatible sweep. Postulating its role as a field residual is **new dynamics**. An auxiliary difference field can impose it by varying $\int h_z(R_z-J_z)dw(z)$ in h at zero. This supplies causality, without proving the gravitational conservation laws. One must still derive a physical stress tensor, a consistent noise state and initial data. The independent reversible oscillator keeps a noise commutator that the deterministic reduced equation loses.

At finite density use the same past for fluctuations. Two incomparable detectors planted above a single isolated precursor cell see $R_i=R_j=1-N_a$ for a Poisson multiplicity $N_a$ of mean w. Their covariance is exactly w. Deleting their shared future leaves it unchanged. Deleting their shared past removes it. This positively correlated record is physically different from the negative mixed action Hessian on the same diamond. The [finite calculation](finite.dat) and [log](finite.log) check both interventions.

## How noisy is the alternative?

Write $\epsilon=(\ell/k)^4$ for thinning. For an order with physical intensity $\ell^{-4}$, the actual increment is $1-\epsilon\sum_y c(N_{yz})$, where c is the binomial average of $(1,-9,16,-8,0,\ldots)$ with retention ε. Thus $|c|\le16$ and $|\Delta c|\le25\epsilon$ by coupling the extra Bernoulli trial. The past count N has mean $A/\epsilon$. Adding one point changes the increment by at most $\epsilon(16+25\epsilon N)$. Its expected add-one cost has magnitude at least $\epsilon[W(\alpha P)-10A]$ by differentiating the endpoint and interior terms. The Poisson first projection and Poincaré upper bound, as in the [earlier chaos analysis](../LAW-0341/chaos.md), give
$$
 \sqrt{\epsilon A}\,[W(\alpha P)-10A]\le {\rm SD}(R_z)
 \le\sqrt{\epsilon A}\sqrt{(16+25A)^2+625\epsilon A}.
$$
Equivalently the lower bound follows by covariance with the total count. For the upper bound one can partition the Poisson law into n independent subprocesses and apply variance tensorization to replacement of one subprocess. Only single births or removals survive as n tends to infinity, with the polynomial count bound dominating all higher events.

[Arb](bounds.log) transfers the nominal $\ell=1.616255\times10^{-35}/3$ m to both the action noise and $\kappa=\ell^{-2}$ counts. With $\ell=k$ the noise alone exceeds 1% of all four inherited sources. At the nominal ℓ the bound resolves three of four on this idealized criterion, leaving the conformal μ=.3 case undecided. This says nothing about the enormous mismatch of the **mean**, common-mode calibration, physical detector efficiency or availability of the required counts. The two nominal order counts are roughly $1.6\times10^{41}$ and $8.4\times10^{42}$. Those are mathematical expectations.

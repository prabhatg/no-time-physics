# Matter challenge · A sum can transport spin if the hops carry extra data

**VERIFIED in the ensemble sense.** The flat four-dimensional scalar retarded link sum has the correct Klein–Gordon limit. We give a second version with a differentiable mean in the sense needed for a spinor numerator. A local spin frame and Lorentz displacement are inputs to this version. **UNRESOLVED** are an order-only spinor construction without such data, the quantum state, scattering, and phase noise in individual histories.

**CONDITIONAL scope.** Agent A internal review, independently implemented. [Frozen design](protocol.md) · [code](test.py) · [results](check.log). Use signature (+−−−) for this calculation, $c=\hbar=1$, future-directed coordinates $x=(t,\mathbf r)$ and $s=t^2-|\mathbf r|^2$. In this convention $\Box=\partial_t^2-\nabla^2$. Compare [Johnston's scalar path sum](https://arxiv.org/abs/0806.3083) and [Noldus's extra-structure approach](https://arxiv.org/abs/1305.0443). The one-interior-point variant below is a test construction. No priority claim.

## Two scalar rules

**VERIFIED.** Insert endpoints in a Poisson sprinkling of intensity ρ. For timelike hops the open interval population N has mean $\lambda=\rho c_4 s^2$ with $c_4=\pi/24$. Take $a=\sqrt\rho/(2\pi\sqrt6)$. For each j separately in {0,1}, assign
$$
H_j(x,y)=(1+j)a\,\mathbf1_{y\prec x}\mathbf1_{N(y,x)=j},
\qquad K_j=\sum_{n\ge1}(-m^2/\rho)^{n-1}H_j^n .
$$
Here $H_j^n$ is the matrix power on events. Finite intervals give nilpotent matrices. At j=0 the hops are links. At j=1 the hop skips a single element. Matrix entries depend only on order with density, mass and dimension supplied.

**VERIFIED.** Put $B_j=E H_j=(1+j)a\,\theta(t)\theta(s)\lambda^j e^{-\lambda}$ for these two j. In a given chain each open interval is disjoint from the others and contains no other specified vertex. The Poisson factorial-moment formula therefore gives
$$
E K_j =\sum_{n\ge1}(-m^2)^{n-1} B_j^{*n},
$$
where * is spacetime convolution. Independence is needed along a single prescribed chain. It does not hold between overlapping alternative histories.

**VERIFIED distributional limit.** As a density in s on the positive half-line each radial weight integrates to $1/(2\pi)$ and concentrates at zero. In spatial polar coordinates the radial volume at fixed t after angular integration is $2\pi\sqrt{t^2-s}\,ds$. Thus $B_j\to D=\theta(t)\delta(s)/(2\pi)$, the retarded fundamental solution of $\Box$. For $p>0$ the Laplace weight gives $\int e^{-pt} B_j d^4x\le1/p^2$ uniformly by $\sqrt{t^2-s}\le t$. These weighted measures converge weakly, with exponential control at large t. Their finite convolution powers converge by the product-measure theorem. For p greater than m the series of total weighted variations is bounded by $\sum_{n\ge1}m^{2(n-1)}p^{-2n}$. This justifies the limit through all orders against compact tests. Its value G obeys $G=D-m^2D*G$ and $(\Box+m^2)G=\delta^4$. If there is an initial slice, the interval between two later endpoints must be wholly covered.

**VERIFIED scalar bound.** At zero spatial momentum define $A=\int e^{-pt}B_j d^4x$. Conditional on s, writing $w=\sqrt s$, the time integral is
$$
\int_w^\infty e^{-pt}\sqrt{t^2-w^2}\,dt=w K_1(p w)/p .
$$
Since $t-\sqrt{\max(t^2-w^2,0)}\le w$,
$$
0\le 1-p^2 A\le p E w
=\frac{p\,\Gamma(j+3/4)}{(\rho c_4)^{1/4}\Gamma(j+1/2)} .
$$
The massive transform is $A/(1+m^2 A)$. **CONDITIONAL numerical check.** At p=1 and m=.5, the target is .8. Two quadratures, one using the Bessel function and the other the time integral, agree within $10^{-8}$ absolute. Arb encloses the looser analytic lower bounds separately. The quoted quadrature errors against continuum are numerical.

| ρ | Link relative defect | One-interior relative defect |
|---:|---:|---:|
|100|.09354|.16080|
|10,000|.01606|.02913|
|100,000,000|.0003030|.0005749|
|1,000,000,000,000|.000004466|.000008620|

## Dirac numerator and its cost

**REFUTED for scalar-only endpoint weights.** A rotation that reverses a nonzero spatial momentum preserves an abstract unlabelled order and its interval counts under the corresponding motion of all points. Any scalar output times the identity stays unchanged in a fixed spin readout. The two continuum numerators $\gamma^0 E\mp\gamma^1 p+m$ differ. Equivalently the inverse of the Dirac symbol cannot be scalar at nonzero momentum. This excludes directly reusing the scalar chain weights. It leaves room for reconstructed relational axes, spin transport or a different algebra.

**VERIFIED decorated mean.** Add the oriented displacement x of each hop in a common Minkowski tetrad, a Clifford representation and its spin transformation rule. At j=1 the factor $\lambda e^{-\lambda}$ vanishes on the cone. Its derivative has no missing surface delta. Set
$$
L(x)=8a\rho c_4\,\gamma^\mu x_\mu s\,\mathbf1_{\rm future}
  (\mathbf1_{N=0}-\mathbf1_{N=1}).
$$
Then $E L=\gamma^\mu\partial_\mu B_1$ exactly including the weak boundary. For each chain replace its final hop adjacent to the observation point by $-iL-m H_1 I$. Keep all earlier hops scalar with unchanged stop factors. Poisson factorization now yields
$$
E S_\rho=-(i\gamma^\mu\partial_\mu+m)E K_1
\ \longrightarrow\ S_R=-(i\gamma^\mu\partial_\mu+m)G,
\qquad
(i\gamma^\mu\partial_\mu-m) S_R=\delta^4 I .
$$
The subscript 1 on $K_1$ here indexes the discrete scalar rule. For any fixed density one can differentiate convolutions in the distributional sense and use the same geometric domination on the differentiated **test**. Transformation under a change of spin frame follows by conjugating $\gamma\cdot x$. A raw derivative on the ordinary link mean without its cone delta would miss a term. No derivative of a random step function is identified with L in an individual sprinkling.

**UNRESOLVED single realization.** The derivative sampling can be noisy. At $t=1,\lambda=1$, the coefficient of $\gamma^0$ in L has zero mean but variance $16 c_4\rho^2/(3\pi^2 e)$. This point tracks the shrinking layer. It demonstrates cancellation in the mean, without deciding the variance of a physically smeared detector. No retarded-kernel calculation here proves a positive one-particle norm, a Feynman vacuum, fermionic exchange statistics or suppression of transverse atom noise.

## A maximal path and a phase

**VERIFIED discriminating example.** Use two endpoints with one two-link route and three disjoint three-link routes, no intervening comparabilities between routes. The link sum is $a^2b(1+3ab)$ for $b=-m^2/\rho$. At $ab=-1/3$ it cancels. Removing the short route leaves the height and every maximal-length route unchanged and destroys the cancellation. An independent spectator incomparable to both endpoints can restore a global vertex count. The tuning tests an algebraic reading rule, far outside the small-mass continuum approximation. At generic nonzero b the short route still changes the answer. This rejects recovering the whole kernel by retaining only longest routes at arbitrary finite order.

**CONDITIONAL experimental discriminator.** A positive-frequency continuum solution accumulates phase $-E t+\mathbf p\cdot\mathbf r$ with $E^2=|\mathbf p|^2+m^2$. Spin-resolved propagation under reversal of a prepared momentum tests the odd numerator. A coherent source and spin analyzer with externally referenced axes are necessary. Interference can falsify a single-trajectory rule with only positive independent alternatives. A hidden trajectory accompanied by a propagating wave is a different rival. Data do not select a unique ontology from the retarded mean.

**REFUTED automatic entropy transfer.** The retarded scalar weights are real and signed. The complex spinor representation alone gives no thermal occupation. The same free retarded response permits different populations. Even after adding a thermal state and a detailed-balance detector, the mark for exchange of a physical energy gap E at $T_H$ is $E/T_H$ in nats. Neither this gap, a microscopic occupancy degeneracy, nor a sequence of thermodynamic updates follows from path multiplicity. Near-continuous propagation phase does not imply near-continuous entropy change. The LAW-0171 retained phase remains an independent dynamical assumption.

**VERIFIED replay.** Run bash replay.sh with the parent Python requirements. SymPy tests normalizations, derivatives, the spin numerator, a rotation, the finite matrix sum and a point variance. Six Z3 exclusions cover the scalar rotation/inversion obstruction, omitted route, and transform inequalities. The all-orders convergence and continuum initial-value argument are analytical.

# Does the source affect the causal order?

[Before the order test](orderplan.md) · [Closed simulator](order.py) · [All samples](order.log) · [Independent continuum audit](gravcheck.md) · [Follow-up plan](rescueplan.md) · [Scalar calculation](scalar.py) · [Intervals](scalar.log)

**Result.** Yes for the probability of retaining events and the counts of induced intervals. No evidence here for a change of causal relation between surviving events. The proposed Benincasa–Dowker layer model fails the exterior test. A second local Hamiltonian gets a long-range attractive count response at the cost of supplying a massless scalar field and a spatial graph.

## One operator in three measurements

A binary event has projector P. Couple a source via $+mP$ and measure P independently. In a closed system with nondegenerate ground state |0⟩, a small static source at A changes a probe B by

$$
 \partial_m\langle P_B\rangle=-2\,{\rm Re}\sum_{u>0}
 \frac{\langle0|P_B|u\rangle\langle u|P_A|0\rangle}{E_u-E_0}.
$$

This is also the mixed derivative of ground energy under two sources. The same matrix elements determine the [measurement impulse and the early step response](quantum.md), which weight the gaps positively instead of inversely. At one site the static slope is nonpositive, but off site its sign is free. The formula extends by linearity to the count functions T below. Reading one sharp P on a fresh sample is a different test from reading all occupations in one measurement.

## First construction with actual layer counts

The finite host uses the strict Minkowski comparisons of [the frozen protocol](orderplan.md). Spatial centers are 0,3,6 in a line in three spatial dimensions. The clock regions are diamonds with coordinate time tips ±1. Each contains three unpinned candidates. There are six pinned tips and, in the main samples, 36 additional bulk events. Every basis string x supplies a distinct **labelled** retained subset, its induced partial order and the four open-interval counts. Pinned events are always present. We use counting measure over subsets, including multiplicities of isomorphic orders. The full source and clock addresses are supplied. The algorithm does not infer them from unlabeled geometry.

$$
 S(x)=N-N_0+9N_1-16N_2+8N_3,\qquad
 \pi_x\propto\exp(-.01S(x)).
$$

Each $N_j$ counts comparable pairs with j intervening active events. N is the total active count. The dimensionless coefficient absorbs the overall convention of the four-dimensional layer action. Fixing other bits, let x and y differ by one bit. In that two-dimensional block take the projection onto $(\sqrt{\pi_y},-\sqrt{\pi_x})/\sqrt{\pi_x+\pi_y}$. Sum these projectors over the hypercube edges to obtain $H_0$. Every term is positive, and all annihilate $\psi_x=\sqrt{\pi_x}$. Connectivity makes the zero unique. This uses [known detailed-balance Hamiltonians](https://arxiv.org/abs/cond-mat/0311345). It gives a finite positive spectrum with one ground state. A flip can depend on a large causal interval. There is no established spacetime locality of this Hamiltonian.

A conserved source bit Q selects the sector of $H=H_0+mQ T_A$ with $T_i=(1+K_i)^{1/4}$, K the number of interior points of an actual diamond in the retained order. The constant 1 regularizes empty clocks. The addition is positive for m≥0. Q commutes with H. Charge can be attached to this bit without exchange. It has neither a derived electromagnetic action nor a free trajectory. Pinned support precludes a closed momentum or free-fall test. The ground derivative compares preparations. A separate quench evolves the initial ground state with the source on. Energy is conserved after switching. Time in this Schrödinger equation is external, with ℏ=1. Event precedence does not generate it.

**What is being tested.** The Einstein–Hilbert bulk limit motivates the weak Einstein benchmark, but taking expectations of actions, varying a continuum metric and evolving retained subsets are three different operations. [Machet and Wang](https://arxiv.org/abs/2007.13192) and [Dowker, Liu and Lloyd-Jones](https://arxiv.org/abs/2501.00139) discuss important boundary contributions. There is no established finite field equation identifying our resolvent with the variation of a Lorentzian BDG path integral. The test targets one proposed dynamics, without claiming to have implemented a unique BDG field equation.

For clocks held fixed relative to an external static coordinate time, weak exterior gravity with $\mu=GM$ predicts a fractional lapse slope $-1/R$ with respect to μ, in c=1 units. We allow one common positive scale and require the near and far fractional slopes to be negative with ratio 1.8–2.2. This is a weak criterion. Fixed *local proper* separations would cancel that first-order signal. A gain that varies with occupancy can distort the ratio even if the continuum field is correct. The [other evaluator](gravcheck.md) quantified this issue and constructed a nonlocal Hamiltonian that passes by placing the answer in initial correlations.

### What failed

* Without exterior points the three blocks are causally disjoint. The four-layer action is additive. The state factorizes and changing A cannot move either probe. With identical interiors and common enclosing tips the probe swap alone forbids a nonzero 2:1 response. In this particular control the outermost interval also contains too many fixed points to contribute any of the four interaction layers.
* With the randomized bulk all 32 local slopes were negative. Only **3/32** samples had both exterior slopes below −10⁻⁸. **0/32** met the complete pattern. The individual 99% exact interval for the specified sampling experiment is [0,.1526]. It is not an uncertainty on G. In block 0 the derivatives were −.03207224, −.00070988 and −.00002773. A direct finite difference at ±.0001 reproduces them.
* The block 0 quench at m=.1 changed expected active counts by −.049298, −.000896 and −.0000139 at auxiliary time 4. The source-off control stayed unchanged. This is a source-dependent distribution on orders. No light cone can tilt between fixed surviving candidates by changing subset membership.
* On the synthetic gravity target (1,.5) at resolution .05 the common-amplitude GR template scores 2, the zero-response gas 500, and the order model averages 412.62, even optimizing its one nonnegative amplitude separately on each realization. This consistency score uses GR itself as the target, so it is no model selection on observations.

**Numerical certification.** The program solves the ground-state resolvent with ordinary symmetric eigenvectors, then reconstructs the sparse action with 224-bit Arb arithmetic. For a vector $u_x=\sqrt{\pi_x}f_x$, its quadratic form is $\sum_{x\sim y}\pi_x\pi_y(f_x-f_y)^2/(\pi_x+\pi_y)$ over unordered edges. Each coefficient is at least $\pi_{\min}/2$. The unweighted cube Laplacian has first nonzero eigenvalue 2 by the parity basis. Bounding the centered variance above by $\pi_{\max}$ times the unweighted centered sum of squares proves a gap of at least $\pi_{\min}/\pi_{\max}$. The residual divided by this bound controls solution error perpendicular to the ground state. The centered probe kills any parallel error. Twice the residual norm divided by the gap bound suffices since $1\le T_i\le\sqrt2$. All slope radii are below 10⁻⁹. The enclosures condition on the sampled comparisons. Coordinate comparisons and the real-time evolution used floating point. The minimum distance to a comparison boundary in each realization is logged. Independent direct layer counts cross-check four subsets per case.

## Second construction with an attractive response

This [separately frozen positive control](rescueplan.md) was designed after the first failure. On the interior of a cubic box with unit spacing and Dirichlet walls at ±R use

$$
 H_0=\tfrac12(\Pi^T\Pi+X^T KX)+D\sum_i (1-Z_i)/2,\qquad K=-\Delta_{\rm lattice}+\mu_s^2 I ,
$$
$$
 P_i=\tfrac12\left[I+Z_i\sin(\kappa X_i)+\sigma^x_i\cos(\kappa X_i)\right].
$$

Z and σ are Pauli matrices. The anticommutator makes P idempotent. D=24 and κ=.25. Interpret a projection outcome as retaining the sole interior event of a pinned clock interval. At distinct sites the P commute. Add $mP_0$ at the central site and an independent probe coupling at axial distance r. The massless choice $\mu_s=0$ has a finite box gap and a gapless infinite-volume limit. The dispersion is $\omega^2=\mu_s^2+4\sum_j\sin^2(k_j/2)$. The graph supplies a rest frame, spatial unit and propagation law. This is a one-cut model with quantum observables, not a covariant history or a derivation of that graph.

With $C_{ij}(s)=[e^{-s\sqrt K}/(2\sqrt K)]_{ij}$, $V_i=C_{ii}(0)$ and $G=K^{-1}$, the exact ground-state derivative for **distinct** sites is

$$
 -\partial_m \langle P_r\rangle =
 \tfrac12 e^{-\kappa^2(V_0+V_r)/2}
 \int_0^\infty \sinh(\kappa^2 C_{0r}(s))\,ds .
$$

To derive it, integrate each inverse gap in imaginary time. A spin flip at 0 cannot be undone at r. The two remaining sine factors have a Gaussian expectation obtained by subtracting the two exponentials for the sum and difference of the fields. The real and imaginary times here have the usual quantum spectral relation. The imaginary integration variable is not a clock reading.

A heat-kernel representation gives $C_{0r}(s)\ge0$. Cauchy–Schwarz gives $V_i\le\sqrt{G_{ii}}/2$ and the axial diagonal Green function is maximal at the center. Also $\int C_{0r}ds=G_{0r}/2$. Put $h=\kappa^2\sqrt{G_{00}}/2$. The magnitude lies between
$$
 \frac{\kappa^2 G_{0r}}4 e^{-h}
 \quad\text{and}\quad
 \frac{\kappa^2 G_{0r}}4\frac{\sinh h}{h}.
$$
The fractional clock slope adds a common factor $2(2^{1/4}-1)/(1+2^{1/4})$ because the zero-source retained mean is 1/2. These are bounded-source, linear-response predictions. A positive test coupling times the negative response gives a lower interaction energy at the nearer of the two positions, an attractive static comparison independent of the constant self-energy. No general geodesic or universal gravitational coupling follows.

[Interval evaluation](scalar.log) diagonalizes the two transverse directions. For each odd pair j,k from 1 through 2R−1 set $\cosh u=1+(\mu_s^2+4\sin^2(\pi j/4R)+4\sin^2(\pi k/4R))/2$. The one-dimensional Dirichlet inverse contributes $\sinh((R-r)u)/(2R^2\sinh u\cosh(Ru))$. Direct normal-mode quadrature checks R=16 and 32, including a doubled rule for 16.

|Wall radius|Scalar mass|Enclosed near/far ratio, rounded outward|Decision|
|---:|---:|---:|---|
|16|0|2.536–2.617|Fails|
|32|0|2.231–2.303|Fails|
|128|0|2.073–2.140|Passes|
|128|1|38.99–40.02|Fails|

At R=128 the massless near fractional slope is between −.00007294 and −.00007179, and far between −.00003464 and −.00003408. At κ=0 both vanish. At equal coupling the massless Green function accounts for the approximately inverse-distance shape. Varying probe coupling multiplies its energy response, giving an immediate composition rival. This one scalar does not supply the two helicities or universal tensor coupling of GR.

The same projector has an independent energy test. Its spin contribution to the unread excitation is $D E[\cos^2(\kappa X_i)]/2$, and the kinetic double commutator gives $(P'_i)^2=\kappa^2/4$. Thus
$$ W_i=\tfrac D4(1+e^{-2\kappa^2 V_i})+\kappa^2/4 . $$
In the large massless box the center lies in [11.8302,12.0157]. Even κ=0 costs 12 despite producing no attraction. This zero control sharply separates response from local readout work. The thermal stability bound elsewhere uses a **different**, positive-temperature conditional ensemble.

## Discriminator that must follow a successful static test

The [independent comparison](gravcheck.md) finds that even the precise static 1/r shape is reproduced by a conformal change of recording intensity with unchanged cones. A first-order vacuum diamond response for coordinate tips $(\pm1,R\pm v)$ is

$$
 S_{\rm GR}=-\frac{1+v^2}{1-v^2}\frac12\int_{-1}^1\frac{dz}{R+vz},
 \qquad
 S_{\rm conformal}=-\frac34\int_{-1}^1\frac{1-z^2}{R+vz}\,dz .
$$

Both give −1/R at rest. At R=3 and v=.5 they give −.560787 and −.335208, a 40.2% relative split. The split tests a velocity dependence, not just a radial profile. A second radar test separates the two at fixed areal radii but loses the distinction if proper separation is clamped. The scalar and finite subset constructions have yet to predict moving material clock tips from their microscopic dynamics. Treating them as the conformal rival without a derivation would prejudge the test.

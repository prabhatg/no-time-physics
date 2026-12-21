# Does a counted action fix a measured number?

[Public prediction](https://github.com/prabhatg/no-time-physics/commit/1d11d69ba8a361112b3f353f4d7aa089d2d4d418) · [Algebra and response](action.py) · [Integer examples and interval values](action.log) · [Finite Lean statements](Work.lean)

## Strongest version of the attempt

Grant an internal tree of equal b-way mergers, depth D, a common spring on every edge, and a port coupling coherently and reciprocally to the terminal layer. Use one kinetic measure for propagation, source normalization and transported excitations. The continuum test action in units $c=\hbar=1$ is
$$
S=\frac12\int d^4x\left[
\dot f^T K\dot f-\sum_{i=1}^3(\partial_i f)^TK(\partial_i f)
-\frac1{bL^2}\sum_{p\sim c}(f_p-f_c)^2\right]+\int d^4x\,gJv_0 .
$$
Here f assigns one scalar to each internal record, p and c denote parent and child. The same port reads $gv_0$. Take K equal to the record counting form. This is an explicit **conditional completion** using supplied spacetime kinematics and a length L. On a finite order the [0389 retarded implementation](../LAW-0389/source.md) uses one sharp-link kernel for all components and abandons fixed-base equality. The action here specifies the flat limit. It does not derive continuum derivatives, a state, the order-generating ensemble, or a scalar coupling to gravity. Counting by itself has no energy or velocity dimension.

For transport take free on-shell quanta of **one massive eigenmode of this very action** on a finite tree, or the corresponding collisionless kinetic limit. There is no separate dispersion choice. A normal mode of eigenvalue s has $\omega^2=|\mathbf p|^2+s/L^2$ and speed $|\mathbf p|/\omega$. A positive mode exists already at depth one. Its common mass cancels from the experiments below. Use a finite box or a prepared finite packet ensemble, with ballistic measurements before walls matter. For the continuous classical shell calculation allow continuous momenta. Exact finite box plane-wave quantization would require a compatible spectrum or approximations. The finite preparation below uses on-shell particles in open space. This test does not turn a point inside the limiting continuum into an isolated particle.

## Which premise buys count inertia?

On each finite order let μ be a scalar inertia on subsets. Empty weight zero, disjoint additivity and one common calibrated unit on singletons imply $\mu(S)=|S|$ by removing one element at a time. The [Lean induction](Work.lean) proves this for arbitrary finite sets. In fact an unmarked singleton always has the same order. If μ is insensitive to extension in the precise sense $\mu_P(S)=\mu_{P|S}(S)$, covariance on isomorphic singletons and the unit fix all singleton weights. The converse also holds for counting. Mere covariance under order isomorphisms of **whole** records only fixes weights on automorphism orbits. Giving maximal elements two units and others one is an invariant, additive rule within each fixed order. It fails the extension premise. Consistency of the kinetic measure under all restrictions is an extra principle, different from consistency of a propagator under thinning.

For a quadratic kinetic action one needs additivity of the energy of disjoint excitations. In real coordinates define $\mu(S)=\mathbf1_S^TK\mathbf1_S$. Counts on singletons and pairs give $K_{ii}=1$ and $2K_{ij}=2-1-1=0$. For complex fields test relative phase i as well. Conversely K=I realizes all counts. This proves uniqueness under *that* material postulate. Normalizing each isolated pulse without the pair experiment is insufficient.

### What the rule predicts if adopted

There are $N_j=b^{D-j}$ sites at level j from the leaves. For level-constant configurations set $v_j=\sqrt{N_j} f_j$. Then
$$
\sum_x |\dot f_x|^2=\sum_j|\dot v_j|^2,\qquad
\frac1b\sum_{p\sim c}(f_p-f_c)^2=\sum_{j=0}^{D-1}(v_{j+1}-av_j)^2,\quad a=b^{-1/2}.
$$
With Q the displayed difference, the null vector is $u_j=a^j$. Unit infrared residue sets $g^2=u^Tu$. Completeness gives total weight $g^2$. Thus
$$
W_D=\sum_{j=1}^D b^{-j}=\frac{1-b^{-D}}{b-1},\qquad W_\infty=\frac1{b-1}.
$$
These are sums of massive weights at finite D and band weight in the limit. For b=4, W=1/3. For b=2,3,9 one obtains 1,1/2,1/8. The common normalization neither picks a tree nor forces a terminal source. A universal source along the null vector has no massive weight.

A given regular merger order **does** reveal b by counting children. There is no unique map from an unmarked spacetime order to that internal order. A constant-valued algorithm, a dimension estimate followed by an imposed identification, or a marked interval followed by counting covers are all rules. They have different answers. On the unbounded one-event Palm law even finite summable routing is excluded under the [0390 assumptions](../LAW-0390/branching.md). No claim of impossibility for every algorithm is needed.

### Attack with the same singleton cost

[0392](../LAW-0392/stress.md) varied diagonal inertia at fixed pole and source, obtaining 19/45. Here vary only cross gradients. On the radial subspace let
$$K=I+t(E_{01}+E_{10}-4E_{12}-4E_{21}),\qquad t=1/128,\quad a=1/2.$$
The rule depends only on the first two sets of adjacent levels. It lifts to actual tree edges by assigning each incident parent-child cross coefficient its radial coefficient divided by $\sqrt b$ (there are $N_j$ such edges). Each normalized child-to-parent summation has norm one. The perturbation on the full three-layer sector has norm at most $\sqrt{17}\,t$ by grouping even and odd levels. Every singleton on the tree still has unit cost, and positivity and common wave speed survive. Level invariance preserves the radial port. For depth at least two, $u^TKu=u^Tu$ since $u_0u_1=4u_1u_2$. Thus source normalization and pole survive. In the limit
$$W=\frac43(K^{-1})_{00}-1=\frac43\frac{1-16t^2}{1-17t^2}-1=.3334147981\ldots.$$
At z=2 the response is .61287944 against .61410974. A direct paired kinetic reading already breaks this rival. The equal-and-opposite radial pulses $e_0\pm e_1$ cost $2\pm 2t$ in twice-energy units. Their normalized difference is t. Absolute error below 1/256 separates this witness from additivity. This tests a material property, not an inference from a relabelling.

**No hidden outer pole in this channel.** The partner $QK^{-1}Q^T$ differs from $QQ^T$ only on the first three rows and columns, by operator norm at most $(9/4)\sqrt{17}/(128-\sqrt{17})<1/12$. For the free partner the quadratic distance to the lower edge is half the sum of squared differences including the left zero endpoint. Change alternating signs for the upper edge. The sum of the first three squared entries is at most $(1+2+3)$ times that difference sum by Cauchy–Schwarz. Thus the perturbation is strictly inside the two form bounds. The exterior band edges remain 1/4 and 9/4. In the generalized recurrence $(Q^TQ-sK)v=0$ the off-diagonals stay nonzero across the band. A square-summable oscillatory or threshold tail must vanish, forcing every entry zero. The free tail resolvent and a finite Schur complement give an absolutely continuous interior as in 0392. This is an observation about the radial subspace, not all hidden tree modes.

## Even with exact counting the same action transports different populations

For a particle of fixed mass m put $\gamma=E/m$ and $q=v^2=1-\gamma^{-2}$. Count every particle once. For each entry below launch six equal copies in opposite pairs on three orthogonal axes. Total momentum cancels and the pressure tensor is isotropic on every preparation. In a common volume, $3p/\rho=\sum(\gamma-1/\gamma)/\sum\gamma$. The speed measure of an **energy** readout weights each count by its energy.

Preparation | Multiplicities before the six copies | Count | $\sum\gamma$ | $\sum 1/\gamma$ | Energy-weighted $\langle v^4\rangle$
---|---|---:|---:|---:|---:
A | 15 at 1, 6 at 2 | 21 | 27 | 18 | 1/4
B | 20 at 9/8, 1 at 9/2 | 21 | 27 | 18 | 1229/6561
C | 2 at 1, 2 at 3/2 | 4 | 5 | 10/3 | 5/27
D | 1 at 1, 2 at 8/7, 1 at 12/7 | 4 | 5 | 10/3 | 1205/6912

Both pairs agree internally on count, total four-momentum, mass and full stress including $p/\rho=1/9$. The **24-particle** C,D experiment suffices. At fixed count and even fixed total energy the pressure itself remains free. Replacing every C entry by 5/4 keeps the energy and gives $p/\rho=3/25$. The action allows all these finite-energy initial conditions. A fixed temperature, equilibrium distribution, source matrix elements and an emission schedule would impose additional state information. Conservation is not a probability distribution.

At a supplied free-flight time Δ put $\theta=|\mathbf k|\Delta$ and form the spherical average of the normalized spatial Fourier response to a common impulse,
$$R(\theta)=\frac{\sum\gamma\,\mathrm{sinc}(\theta\sqrt{1-\gamma^{-2}})}{\sum\gamma}.$$
Measure displacements and energies and average over probe directions, or average a launched sinusoidal ripple over random orientations. A single fixed-axis shot is **not** spherically isotropic. For a wavevector on one chosen axis replace sinc by $(2+\cos(\theta v))/3$. Compare equal fuel and detector budgets within each pair. At a homogeneous receiver remove whole particles with the same probability β, storing their full four-momentum including recoil. This matches mean heating. It need not match shot noise. A chosen rational fraction of replicated complete groups can match the transfer exactly. Scaling an individual massive four-momentum by a loss factor would violate its mass shell.

At $3\pi$ the spherical readings of A and B are **+.60744346 and −.17393057**. The midpoint tolerates absolute errors below .39068. At $2\pi$ the fixed-axis C and D readings are .79416500 and .62526795, tolerance .08444. [Arb](action.log) encloses them. These are post-forecast discriminators for specified preparations. They do not claim that a laboratory has observed a new particle. They show why even equal pressure and equal kinetic action leave the material history open.

### A finite amount of extra velocity information

Fix any integer $r\ge1$. Choose $r+3$ distinct rational energies in mass units including 1 and at least one above $\sqrt{3/2}$. On these columns form the count row 1 and the rows $\gamma(1-\gamma^{-2})^j$ for $0\le j\le r+1$. This square matrix is invertible. Triangular row reduction leaves distinct powers $1,\gamma,\gamma^{-1},\ldots,\gamma^{-2r-1}$ with descending odd negative exponents. A nonzero combination of n distinct powers has at most n−1 positive zeros by dividing by the lowest power and applying Rolle inductively.

Choose strictly positive rational baseline multiplicities satisfying $\sum\gamma(q-1/3)=0$ by balancing the opposite signs at the extremes. Perturb both ways a small rational distance along the null vector of all rows except the last, then clear common denominators. Counts, energies and moments through r coincide exactly. Moment r+1 differs, so the sinc expansions differ at order $2r+2$. This is an integer, equal-mass realization of a truncated moment ambiguity. [Checks](action.log) include r=1,2,3,5,8. It is not a proof about arbitrary finite sinc samples or a fixed maximum population.

**Outcome.** Adopting the counting axiom removes one continuous inertia choice within this class. The frame, branching, matter state and conversion to instrument readings remain independent. A fundamental metric permits the identical counting action.

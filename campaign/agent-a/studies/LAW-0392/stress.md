# Can the order fix the band and its reservoir?

[Precommitment](protocol.md) · [Jacobi and transport checks](stress.log) · [Finite proofs](Work.lean) · [Real algebra](gates.log)

## The number was W

The [four-way merger](../LAW-0389/README.md) reduces a coherent radial field to the half-line. A massless mode is visible to a terminal source. Could the relative massive spectral weight W follow just from this order, even granting the unselected branching integer? It is a particularly good test because it compares two parts of one response without a length conversion. The action normalization and the everpresent noise amplitude have no comparable integer candidate.

At site j measured in steps from the leaves take positive inertia $d_j$, unity outside a finite layer. Use the same nearest-neighbour differences $(Qx)_j=x_{j+1}-a x_j$, $a=1/\sqrt b=1/2$, and the same terminal coordinate for driving and sensing. The kinetic and gradient terms of the spacetime fields have the common internal matrix $K=\mathrm{diag}(d_j)$, and the mass form is $Q^*Q/L^2$. Thus no change of characteristic speed or negative kinetic term is hidden here. Put $D=\sum d_j a^{2j}$. The unnormalized response at Euclidean z is $g^2[(Q^*Q+zK)^{-1}]_{00}$. Its massless residue is $g^2/D$ from the geometric zero mode. Total spectral mass is $g^2/d_0$ by normalization in canonical coordinates. If the rest is purely a band,

$$W=D/d_0-1.$$

The order distinguishes terminal events, so counting a terminal kinetic record twice is as invariant under relabelling as counting it once. Neither law follows just from relabelling. For $d_0=c\ge1$ alone modified and $g^2=D$, one obtains $W=1/(3c)$. A decaying mode $x_j=r^j$ has eigenvalue $s=1+a^2-a(r+r^{-1})$ and $cs=a^2-ar$. The solutions are the zero mode $r=a$ and $(c-1)ar=c$, the latter impossible for $|r|<1$. At c=1,2,4 this leaves weights 1/3, 1/6, 1/12.

### Stronger attack after the freeze

Even **holding the bare source fixed** at $g^2=4/3$, choose $(d_0,d_1)=(15/16,5/4)$ instead of (1,1). The same D holds even at every matched finite truncation with at least one edge. Both changes are depth rules on the same tree. All springs are unchanged. The weight becomes **19/45**. The nonzero spectrum equals that of $QK^{-1}Q^*$ by polar decomposition. The partner has leading diagonal entries $16/15,6/5$, first off-diagonal $-2/5$, then the free tail with diagonal 5/4 and off-diagonal −1/2. At lower and upper edges the tail's first diagonal resolvent for $J-s$ tends to 2 and −2 respectively by solving the constant continued fraction. The resulting two-site Schur complements have diagonals $(49/60,9/20)$ and $(-71/60,-11/20)$ and unchanged first off-diagonal. Both determinants are positive. Below the band the complement increases as s decreases, above it decreases as s increases. There is no exterior eigenvalue. In the open band the tail solutions oscillate and at the endpoints are constant or linear up to alternating sign, never square summable. Nonzero couplings preclude a compact eigenvector. The boundary resolvent is a finite fractional-linear transform of the free square-root resolvent with nonzero determinant in the open band. Its smooth density there leaves no singular continuous support. The positive matter propagators remain retarded and stable in the linear, continuum limit.

At $z=2$ the two predictions are .61410974 and .64822413. The earlier [clockwork mechanism](https://arxiv.org/abs/1610.07962) supplies dynamics. A uniform kinetic measure would remove this rival by premise. No tree, action or boundary is selected by this example.

**Finite positive Euclidean readings do not suffice either.** At unit inertia let $G$ denote the bare resolvent with unit source. For k distinct $z_i>0$, its derivatives with respect to $d_j$ are $-z_i G(z_i)^2 r(z_i)^{2j}$, by resolvent differentiation and the decaying tail recurrence with eigenvalue $-z_i$. Each root is in $(0,a)$ and they are distinct. The D row is $a^{2j}$. Columns 1 to k+1 are a scaled Vandermonde with distinct nonzero nodes. By the implicit function theorem one may vary $d_0$ locally, adjusting just these k+1 other inertias to keep all readings and D exact. The free partner edge complements of any finite size are strictly definite (after alternating signs as needed, their positive quadratic form is half the sum of squared first differences including the left zero endpoint). This persists by continuity. Hence W still varies without another pole. This stronger attack spends extra inertia coefficients. A UV total-mass calibration would measure W directly.

## A finite compensating stress

[0378](../LAW-0378/current.md) and [0391](../LAW-0391/current.md) already give the sign and scalar path obstruction. [Josset, Perez and Sudarsky](https://arxiv.org/abs/1604.04183) give homogeneous bookkeeping. A pure vacuum term requires an exact divergence current, locally closed and globally of zero period. There is no universal additional wave equation from exactness alone.

Use a finite lab in Minkowski space, metric $(-+++)$ and light speed one. Fix a receiving material frame, compact positive initial energy and a finite set of local gates, or work in a periodic box. For each velocity vector $|\mathbf v|\le1$ let $u=(1,\mathbf v)$ and F be nonnegative energy per volume per velocity measure. Define
$$T_R^{\mu\nu}=\int F u^\mu u^\nu,\qquad
(\partial_t+\mathbf v\cdot\nabla)F=-A,\qquad
J^\nu=\int A u^\nu.$$
Allow delta-function gates with $0\le A\le F_{\rm in}$ in integrated packet units. Between gates stream freely. $T_R$ is symmetric and satisfies the dominant energy condition by convexity of the future cone. A local target of four-momentum P can take $P\mapsto P+\int A u$ if internal mass is available. It gains recoil as well as rest energy. Treat its subsequent motion, walls, radiation and emitted port as matter. Equal and opposite incident packets can instead excite two opposite target momenta. For a pair at rest gaining total energy 2q the two outgoing momenta have magnitude $\sqrt{q(q+2m)}$. No momentum is silently destroyed.

At a vertex with incoming/outgoing packets f,g, material M and port R, apply componentwise
$$M'=M+\sum(f-g)-q_{\rm port},\quad R'=R+q_{\rm port}.$$
Streams carry the remaining four-momentum onward. In distributions $\partial_\mu T_R^{\mu\nu}=-J^\nu$ and $\partial_\mu T_{\rm matter+port}^{\mu\nu}=J^\nu$. With an isotropic initial pulse absorbed only inside a patch, $J_\flat=-Q(\mathbf x)\delta(t)dt$ has nonzero exterior derivative at the rim. All of it is carried without choosing a nonlocal decomposition of J. No claim covers arbitrary prescribed currents with insufficient local funding.

For a **single fixed-mass** kick the desired transfer $(q,d\mathbf n)$ with $d^2=q(q+2m)$ is spacelike. Pure absorption fails. Send an incoming neutral photon $(d+q)(1,\mathbf n)/2$ and return $(d-q)(1,-\mathbf n)/2$. The returned stress must be tracked, and initial fuel must cover the larger incoming energy. In the station version, a resting pair and its recoiling receiver can use the bounded [0390 gate](../LAW-0390/README.md) only on funded transitions. Coherent port operations neither pay for nor imply a Brownian limit.

**Stability.** For fractional withdrawal β in [0,1], propagation of each Fourier component multiplies by $(1-\beta)\exp(-i\mathbf k\cdot\mathbf v\Delta)$. Streaming is an isometry in integrated absolute energy, absorption a contraction. The cumulative delivered energy is at most the initial energy, including exhaust and any port funding in the overall account. For nonuniform gates this bound follows by summing over finite causal cuts. It also bounds each positive packet on any finite acyclic routing with no duplication. Free streaming with fixed withdrawals is bounded in sup norm for bounded initial data. This gives neither bounded point densities under arbitrary focusing nor infinite-time constant heating, nonlinear gravitational stability or a quantum completion. An unaided exact positive-rate diffusion over arbitrary times is excluded by the energy budget. [Finite replay](stress.py) checks local and global balances in 128 periodic cells. Stored four-momenta there are a ledger of arrivals. Moving matter must be propagated for later dynamical use.

## A spatial prediction and three counterexamples

Prepare $F_0=\bar F(1+\epsilon\cos(\mathbf k\cdot\mathbf x))$ times an isotropic energy distribution. Given the initial fuel and contact interval Δ, calibrate β from the first homogeneous heat per volume $\beta\bar F$. Later homogeneous withdrawals are $\beta(1-\beta)^n\bar F$. Measure the fractional energy modulation relative to its launch value on the nth contact, using calibrated phase and position. Normalize out the depletion. For $\theta=|\mathbf k|n\Delta$ the response averages $\mathrm{sinc}(v\theta)=\sin(v\theta)/(v\theta)$, with value one at zero.

Energy distribution | Response | Value at $2\pi$
---|---|---:
A, all at $v=1/\sqrt3$ | $\mathrm{sinc}(\theta/\sqrt3)$ | −.128762
B, one third luminal, rest stationary | $(2+\mathrm{sinc}(\theta))/3$ | .666667
C, half at $v=\sqrt{2/3}$, rest stationary | $(1+\mathrm{sinc}(\theta\sqrt{2/3}))/2$ | .410922

All have pressure $\rho/9$, equal momentum zero in the homogeneous preparation and the same quadratic term $-\theta^2/18$. The fourth-order term is $\langle v^4\rangle\theta^4/120$. Even the quadratic coefficient needs pressure or speed information. A negative value denotes a reversed ripple, never negative total energy. The gap between A and either rival permits absolute ratio errors below .26 in this three-model test. With β=0 or exhausted fuel there is no normalized heat readout. Count such trials as silent.

**Stronger rival with identical speeds.** In A insert one local angular collision after step one. At each point map an angular density F to its mean plus its odd part, $\langle F\rangle+[F(\mathbf n)-F(-\mathbf n)]/2$. Skip the gate if it would create negative density. This conserves energy and all odd moments including momentum. It can redistribute the opposite-direction pairs left after subtracting the unmatched odd excess. It is an orthogonal projection in angular $L^2$ when active. For $|\epsilon|<1/2$ it is active everywhere since the mean is at least $1-|\epsilon|$ and the odd fluctuation is at most $|\epsilon|$ in homogeneous units. With $x=|\mathbf k|\Delta/\sqrt3$, multiplying the projected angular Fourier amplitude by the second free phase and averaging gives
$$\mathrm{sinc}^2 x+[\mathrm{sinc}(2x)-1]/2.$$
At $x=\pi$ this is **−1/2 versus zero** for ballistic A. Both fit every homogeneous isotropic contact. A variable collision fraction fills the gap. Homogeneous heating alone cannot determine a unique lag, even with the whole speed distribution supplied. The stress is material, has nonnegative pressure and cannot mimic $p=-\rho$ except at zero. A constant vacuum baseline can coexist. A dynamical vacuum exchange would require an additional law and a separate energy account.

### A sharp positive result if pressure is measured

For the freely streaming isotropic class with $0\le v\le1$, a separate pressure measurement gives $m_2=3p/\rho$. For $0\le\theta\le\pi$ the entire admissible interval is
$$\mathrm{sinc}(\theta\sqrt{m_2})\le R(\theta)\le 1-m_2+m_2\,\mathrm{sinc}(\theta).$$
Indeed $h(q)=\mathrm{sinc}(\theta\sqrt q)=\int_0^1\cos(t\theta\sqrt q)dt$ is convex on [0,1]. The second derivative of each integrand is $x(\sin x-x\cos x)/(4q^2)$ for $x=t\theta\sqrt q$. The bracket starts at zero and has derivative $x\sin x\ge0$ on this interval. Take the continuous limit at zero. Jensen gives the lower bound and the endpoint chord gives the upper. A and B attain the extrema at $m_2=1/3$. Convex mixtures realize the entire interval. At $\theta=\pi$ this predicts a response between $\mathrm{sinc}(\pi/\sqrt3)$ and 2/3. A measured sign reversal there rules out every such ballistic law. This exploratory test needs independent pressure, known propagation time and a single launch with no intervening collisions. It does not fix a number from homogeneous heating alone.

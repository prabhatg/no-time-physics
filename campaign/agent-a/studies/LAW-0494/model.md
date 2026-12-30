# From a record of available contacts to a gravitational test

## 1. Define order before seconds

Seed a connected graph with an initial record at each site. A site consumes its previous record and a boundary receipt from each neighbor at the same previous depth. It produces a new record, including a veto or success flag, and a receipt per incident edge. Label that record by the predecessor depth plus one. A rejected opportunity still writes a record. The local register cannot advance by waiting for an unspecified amount of time. Disjoint enabled writes commute given their input records and random labels. A single probe attempts one prescribed next edge per depth. A contact succeeds only if its endpoints both permit it. Calculate this from preassigned flags, or join both endpoint records before committing the tagged crossing. No observer can change another site's flag by choosing to read a detector. This is a dependency construction for a history, with no physical claim of instantaneous negotiation.

It costs a common initial slice, local memory, tagging, randomness and a causal implementation of receipts. Silent opportunities form a shared integer clock in disguise if universally synchronized. One cannot use instantaneous flags to communicate. Preannouncements, a pipeline of joint records or extra exchanges have to implement them. If these add uncompensated delays the predictions change. The graph defines proximity and the boundary fixes an arrow. Replacing the update schedule by ordinary time with the same records leaves the order data unchanged.

## 2. A static material source and two ways of reading the same flag

Use the dimensionless load u from a positive source on an asymptotically empty graph. For example, on a supplied 3D cubic graph with pitch $a=c\delta$ set

$$
\sum_{j\sim i}(u_i-u_j)=\frac{4\pi Gm_i}{a c^2},\qquad u_\infty=0 .
$$

This sign gives the leading continuum solution $u=GM/(rc^2)$ by the Green function of the negative Laplacian. Here r is a radial distance in supplied coordinates. A possible static preparation is to repeatedly replace $u_i$ by the neighbor mean plus the source divided by the degree on a finite grounded region. The killed random walk reaches the boundary with probability one, so the homogeneous iteration decays. This requires information to propagate across the graph. We specify only equilibrium. The source normalization, G, asymptotic conditions and a large-scale isotropic propagation rule are inputs. Bare cubic shortest paths would fail isotropy.

Each material clock advances its internal phase on an open site. Independent Poisson veto parents of total intensity u per opportunity give marginal openness $N=e^{-u}$. For neighboring equal loads let a fraction f of the **veto intensity** be common. One edge needs both endpoints open, hence $Q=e^{-(2-f)u}$. Every interaction within a site reads its same flag. The frozen choice is f=0 at distinct sites, with temporal independence. This distinction matters. A universal clock coupled to a single region-wide on/off switch has $Q=N$ and produces no additional local ruler factor.

A local clock ticks N times per opportunity on average. For independent layers waiting for a crossing takes $1/Q$ attempts on average. The sender sees $N/Q$ of its own ticks including the crossing, by summing $N(1-Q)^{k-1}$ over k starting at one. This counts blocked attempts, even when the sender also fails. With a vacuum calibration of δ seconds per tick a reciprocal short radar path has mean local length per edge

$$
a B,\qquad B=N/Q=e^{(1-f)u}.
$$

At a distant observer's lapse $N_o$, half the round-trip clock reading times c gives $N_o\int dl/Q$ in a reciprocal stationary path. Local lengths integrate as $\int B\,dl$. One cannot interchange these. A local light calibration gives c by construction. Weak, static, long-wavelength propagation on the supplied isotropic graph suggests the operational metric

$$
ds^2=-N^2 c^2dt^2+B^2 d\mathbf{x}^2,\qquad
\gamma=1-f,\quad \beta=1 .
$$

Here t labels depth in asymptotic units. The coefficients follow by expanding $N^2=1-2u+2u^2+\cdots$ and $B^2=1+2\gamma u+\cdots$ for this prescribed single-source potential. The weak excess delay is $(1+\gamma)\int u\,dl/c$. This identification uses the usual isotropic coordinates and the first-order unperturbed ray. It is not a full many-body PPN calculation. For f=0 this recovers the known [exponential metric](https://arxiv.org/abs/1805.03781). Its static exterior is not Ricci flat.

## 3. Free fall needs another assumption

Assume that the same rest gap and speed enter an averaged first-order relativistic wave equation. Its positive energy symbol obeys

$$
H^2=(Nmc^2)^2+(Qc|\mathbf p|)^2.
$$

At rest Hamilton's equations give $\dot{\mathbf p}=-mc^2\nabla N$ and $\ddot{\mathbf x}=c^2Q^2\nabla u$. This points inward and the mass cancels. At weak field it gives Newton's force, using the normalization put in above. The kinetic coefficient relative to vacuum must be $Q^2/N$. Simply opening a nonrelativistic hopping term with probability Q gets this wrong. An averaged Dirac symbol is a motivation, without a derivation from fluctuating unitary steps. Random waiting, fast fronts, backreaction, field momentum and spin still require dynamics. The [physical audit](metric-audit.md) derives one possible active source, explains its costs and tests a spin-blind extrapolation. A deflection, delay or redshift fit alone cannot supply those missing equations.

## 4. A closure relation connecting the ruler to matter coherence

The new, risky assumption is that the same flag gates a whole body's rest phase, once per opportunity. Put $\theta=mc^2\delta/\hbar$. An upper branch and a lower one read flags $O_1,O_2$ with marginals $N_1,N_2$ and joint probability $Q_{12}$. With a choice of interferometer sign the complex gain is

$$
\lambda=E[e^{i\theta(O_1-O_2)}]
=1-(N_1+N_2-2Q_{12})(1-\cos\theta)+i(N_1-N_2)\sin\theta.
$$

For unequal loads use shared intensity $f\min(u_1,u_2)$. The weak phase rate tends to $mgd/\hbar$ for vertical separation d. Reversing d reverses that phase to first order. Equal load on the tested link gives the exact relation

$$
\boxed{1-\lambda=2N(1-1/B)(1-\cos\theta)} .
$$

This removes the free noise amplitude **only** for the same flag, the same pair and this phase rule. With independent layers and small step, $D=-\log|\lambda|/\delta\simeq (1-f)u(mc^2/\hbar)^2\delta$. At zero source the channel is the identity. For perfectly common openings at equal load the noise also vanishes but the link loses its spatial factor. We test the small-step branch at one stipulated Planck time. Large phase recurrences lie outside the inverted interval. The Planck time already contains G.

Cassini constrains a path average on solar rays. Transferring that to separated terrestrial arms assumes a common source law, homogeneous local statistics at fixed load and a distant overlap no greater than the neighbor overlap. This can fail. Even without monotonicity, for three equal marginals the binary mismatch triangle implies

$$
N-Q_{12}\le (N-Q_{13})+(N-Q_{23}).
$$

Thus at least one baseline to a third reader must retain half the local mismatch. Both baselines must be measured, or a smoothness assumption must link them. The [joint audit](math-audit.md) gives three-reader feasibility, a five-reader counterexample and the two-layer echo bound. No such atom-scale triple has been measured here.

## 5. Can memory preserve the geometry?

Yes, for some histories. At each site use an independent uniform seed and record a veto when the counter $\lfloor U_i+n r_i\rfloor$ advances, $r_i=1-N_i$. A stationary path accumulates less than one veto of discrepancy per arm on any interval. The same-layer clock and coincidence means are unchanged. The time of first successful relay must be recalculated. For fresh sites with $r_i\le 1/5$, the [waiting-time proof](math-audit.md) gives $(1+r_i)(1+r_j)$ attempts instead of $1/[(1-r_i)(1-r_j)]$. The linear light delay survives. The difference at equal load is $2r^2+O(r^3)$. Repeated visits, immediate radar return and changes in u need an extension. A precise accumulator and its initial phase now carry the regularity.

At a fixed total depth compare three readers using sums and sign-reversed differences of two consecutive increments. The mean of the three normalized Ramsey variances is at least $1/2-r$ for independent two-layer blocks with the stated spatial marginals. At the minimum the complementary echo gives $3/2+r$. A three-layer permutation escapes. In a bench emulation measure simultaneous minus delayed covariance, monitor common jitter and randomly reset the **physical register** on designated cycles. Independent post-stop tag deletion with retention s and inverse weighting increases read variance by $N(1-s)/s$ without changing the cross covariance or the physical phase. No Planck-rate pulse control is claimed.

## 6. Motion and a reversal inequality · exploratory

The [sweep proof](sweep-audit.md) asks what happens when an object moves across fresh sites. For a prescribed dwell of L steps on each of two disjoint straight paths, whole histories independent between sites, let $x=\{Lr\}$. At $L|\theta|\le\pi/2$, the sharp visibility factor per complete two-site visit is at most $1-4x(1-x)\sin^2(\theta/2)$. A local accumulator attains it. A causal copy of a past record from the other path can evade this for one speed.

**Stronger two-direction test.** Consider a fixed homogeneous collection of independent Poisson streams split among translations. Each stream uses an independent label per space and depth on rail A. The corresponding label on B at $(i,n)$ is the A label at $(i-k,n-\ell)$, with fixed integer displacement k and delay $\ell\ge L$. Private streams may also contribute, with equal total load u on both rails. Any label occurs at most once on each rail. This applies to live retarded copies across a gap whose light travel exceeds the site residence time. It excludes prearranged short delays, fan-out, choice-dependent wiring and adaptive routing.

For direction $s=\pm1$ both paths sample site $s\lfloor n/L\rfloor$. A shared label can match within the sampled histories only if $k=s(\lfloor n/L\rfloor-\lfloor(n-\ell)/L\rfloor)$, which has sign s. Let $f_s$ be the fraction of intensity assigned that sign. Then $f_++f_-\le1$. Condition on all streams of matching sign. On each arm let K be the number of opportunities open under these conditioned streams. K has a binomial marginal with size n (total exposure) and probability $P=e^{-f_su}$. The remaining veto streams are independent on all sampled labels of the two paths. Their open probability is $p=e^{-(1-f_s)u}$. Conditional coherence has modulus $b^{K_A+K_B}$ where $b^2=1-4p(1-p)\sin^2(\theta/2)$. Applying the triangle inequality and Cauchy–Schwarz gives

$$
C_s\le \sqrt{E b^{2K_A} E b^{2K_B}}
=\big[1-4N(1-e^{-(1-f_s)u})\sin^2(\theta/2)\big]^n .
$$

At least one direction therefore has $C_s\le 1.7640\times10^{-6}$ for a 20 s Earth-only Cs exposure with this coupling. [Checks](transfer.log) cover 3,857 sign cases and 32 finite enumerations. This is a prediction for a pair of new runs under fixed stream weights. A hidden random choice of copy direction once per shot can mix two high-contrast subensembles and defeat the averaged test. Retain per-launch state information and simultaneous counterpropagating controls. A comoving record field, composite averaging, an unknown rest frame or coherent propagation across many sites changes the calculation.

Ordinary gravity with stable clocks has no such cap from the mean delay. A timed stochastic field reproducing precisely the same joint histories would pass every test passed by the interaction model. This is a way to discriminate specified physical couplings, with no identification of the ontology of time.

# What agreement on overlaps determines

**REFUTED as a sufficient condition.** Exact agreement of pair states on intersections need not admit a common state. Even when a common state exists, two orthogonal completions can give identical pair records and opposite causal responses to *the same* energy-preserving intervention. Requiring exact recovery on a middle qubit instead rules out every nonzero pair correlation of the tested form. This constrains any derivation from shared density matrices. It does not exclude additional dynamical conditions on the full network of interventions.

## A cover by actual causal diamonds

**VERIFIED construction.** Place three spacelike marks A, B, C at time zero at (0,0,0), (2,2,0), (2,0,2). Each pair defines a closed diamond with tips at its spatial midpoint at times ±2. In this nine-event suborder every diamond contains both tips and just its two marks. The pair midpoint distance is √2 to its own marks and √6 to the third. Every two diamonds intersect on exactly one qubit event. Tip records are fixed, the incoming marked qubits are shared degrees of freedom, and no copies are assumed. The [384 enumerated extensions](extensions.dat) place C before the AB pulse in 352 cases and after in 32. The pulse at the late AB tip commutes with the entire C algebra. All other tips are idle. Any deterministic local operation on C before the readout leaves AB marginals invariant by trace preservation. An independent operation on C can change a later joint readout.

**CONDITIONAL operational setting.** Prepare a fresh triplet from a common past for each trial. Tomograph one chosen pair on each of several ensembles, with the same preparation rule. On separate trials send A and B to their shared late tip for the pulse. Receive B and C jointly in their common future, for example at the spatial origin at time 10. This adds a receiving event outside the input cover. No future measurement outcome is used in the preparation. The Minkowski embedding certifies realizability. The observer needs only labels and contact relations once the events are selected. Transport, phase control, timing, qubit orientation and joint measurement are supplied.

## Exact extension and response interval

**VERIFIED algebra.** Let $X_{ij}=\sigma_i\cdot\sigma_j$ with Pauli normalization. On each pair supply
$$\rho_{ij}=(I-rX_{ij})/4,\qquad -1/3\le r\le1.$$
The singlet probability is $(1+3r)/4$, each marginal is $I/2$. Define $S=X_{AB}+X_{AC}+X_{BC}$ and $\chi=\sum_{abc}\epsilon_{abc}\sigma_A^a\sigma_B^b\sigma_C^c$. Direct multiplication gives
$$S^2=9I,\qquad S\chi=-3\chi,\qquad \chi^2=6I-2S.$$
The $(S,\chi)$ sectors are $(3,0),(-3,\pm2\sqrt3)$ with dimensions 4,2,2. A common state must have $\langle S\rangle=-9r$. Thus **a common extension exists exactly for $-1/3\le r\le1/3$**. Writing $t=1+3r$ the sector masses satisfy $p_0=1-t/2$, $p_++p_-=t/2$. Hence for $H=\langle\chi\rangle$,
$$|H|\le\sqrt3\,t,\qquad \rho(r,H)={I-rS+(H/6)\chi\over8}.$$
The displayed density operator attains every value in the interval. It has the required partial traces and is uniform within each sector with the indicated masses and $p_+-p_-=H/(2\sqrt3)$. The necessity argument did not restrict the global state to be invariant. Compare the wider Werner marginal problem in [Johnson and Viola](https://arxiv.org/abs/1305.1342).

**VERIFIED signed probe.** Take $P=(I+X_{AB})/2$, the AB swap, and $U=e^{-i\theta P}$. It commutes with S and all three components of total spin, preserving a static isotropic energy proportional to S. Its own pulse Hamiltonian has identical statistics on both rivals. The externally switched control and transport still require an apparatus. Since $i[P,X_{BC}]=\chi$,
$$
\langle U^\dagger X_{BC} U\rangle=-3r+\tfrac12 H\sin(2\theta).
$$
H is the linear susceptibility in pulse-angle units. For $r=1/3$ the two saturators occupy orthogonal sectors. Their BC singlet probabilities after a π/4 pulse are $(2\mp\sqrt3)/4$, about **.067 and .933**. Both give .5 at zero pulse or a full swap. The negative pulse interchanges the predictions. With equal prior weights the optimal one-shot classification from BC at π/4 succeeds with probability .933013 because the two output marginals are Werner and commute. Singlet and triplet exhaust every ideal trial. Real losses require a third outcome. No pair-only pre-pulse test separates the rivals. Any decoder taking the same input records must have worst-case trace distance ≥1/2 to the two orthogonal targets by triangle inequality, attained by their mixture.

## Adding recovery, or bounding its cost

**VERIFIED.** Exact recovery of ABC from AB by a channel acting on B alone must preserve AB after C is discarded. For $r\ne0$ all four independent Pauli coefficients of AB are present, so the induced B channel fixes an operator basis. Explicitly its normalized Pauli transfer coefficient E satisfies $rE=r$. It is the identity channel. Its Choi state is pure on the reference and B. Every extension factorizes with C. Hence the output on BC is product, contradicting nonzero r. The solver encodes only this final scalar implication, with $r=(1-E)D$ for a finite D expressing zero correlation when E=1. For $r=0$ appending an independent maximally mixed C works. See [Hayden et al.](https://arxiv.org/abs/quant-ph/0304007) for the recovery and strong subadditivity framework.

**VERIFIED entropy tradeoff.** For fixed pair data and H the sector masses are fixed. Pinching between sectors and averaging within sectors can only increase entropy. The displayed extension achieves that maximum while preserving every required pair. Let $S_2$ be the entropy of one pair and h binary entropy in nats. Thus
$$
I(A:C|B)\ \ge\ 2 S_2-\ln2-\ln4-h(t/2)
 +{t\over2}\left[\ln2-h\left({1+H/(\sqrt3 t)\over2}\right)\right].
$$
At $t=0$ omit the last term. Its increase over the H=0 bound is at least $H^2/(12t)$ for $t>0$ by binary entropy concavity with $-h''\ge4$. The exact endpoint minimum at $r=1/3$ is $\ln(3/2)$ and at maximal response it is $\ln3$. At r=0 all pair and overlap entropies stay fixed even for a perturbation away from H=0. The global entropy has zero first derivative there, while the causal susceptibility changes at first order. Even measuring the exact scalar entropy cost would leave the sign ambiguous.

## Bosonic control

**VERIFIED.** Take three canonical pairs with local covariance $vI_2$ and cross covariance $cI_2$ at each pair, vacuum variance 1/2. Pair compatibility requires $v-|c|\ge1/2$. Globally a passive collective change of basis gives variances $v+2c,v-c,v-c$. They must each exceed or equal 1/2, sufficient by independent thermal preparation and inverse rotation. The necessity holds for any state with those moments. At $v=3/2,c=-3/4$ the classical covariance is positive semidefinite and every quantum pair is admissible, but the common quantum mode would have variance zero in both quadratures. The classical benchmark was added after the original four cases.

**VERIFIED replay.** [Plan](protocol.md) · [exact matrix and solver checks](audit.py) · [log](audit.log) · [Lean](Glue.lean). Run bash replay.sh here using the parent environment. Seven Z3 exclusions and two witnesses check algebraic reductions. Eight Lean statements check the denominator-cleared spin, chirality, decoding and covariance inequalities. A redundant Lean premise was removed after a linter warning. The quantum channel and entropy arguments are analytic. **UNRESOLVED** whether a larger cover with additional observed conditional responses can determine a universal gravitational coupling. No spin-two propagator, energy scale or geometric backreaction is inferred from these triplets.

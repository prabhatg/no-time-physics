# What can three clocks share?

[Overview](README.md) · [Decision](gate.md) · [Independent adversary](theory-audit.md) · [Measurements](data.md) · [Lean](Work.lean)

## One interaction and two different ways to read it

A stationary junction either routes an excitation to an exit or continues it to another junction. In device i take a complex continuation amplitude $z_i$, with $q_i=|z_i|^2<1$. The exit amplitude is $\sqrt{1-q_i}$. The column has unit norm and can be completed with a spare input to a unitary two-port. A directed acyclic bank gives an unambiguous amplitude at every exit regardless of the order used to evaluate disjoint junctions. The labels n count continuations along a path. They do not count seconds. At D exits the probability of reaching the unresolved tail is $q_i^D$. For the infinite idealization the readable state is

$$
|i\rangle=\sqrt{1-q_i}\sum_{n\ge0} z_i^n|n\rangle.
$$

This is a scattering boundary condition. It supplies incoming carriers, direction, repeatability, complex amplitudes and a bank of distinct marks. It neither starts a stationary universe nor proves that a particular preparation has already arrived. No repeated sampling or external stop at n is allowed. Different exit paths must have the **same residual environment**. A leaked recoil or distinguishable arrival packet destroys the assumed coherence. Reading n on one trial consumes that sample. One cannot keep a classical copy of n and use the same pure state for interference.

For a finite bank an encoding is two resonant rails $|n,M_i-n\rangle$, $M_i\ge D-1$. For gaps $\epsilon_i$ each term has energy $M_i\epsilon_i$. No equality of totals across devices is needed. This permits a charge-preserving unitary in the degenerate block. Use internal modes of equal momentum or account for the support, including its distinguishability. Map the occupied alphabet locally into degenerate memory and leave fixed energy in a local reservoir. Swapping two such **logical labels** can preserve both energies. Different species require calibrated converters, unused ports, a fixed analyzer and relative basis conventions. Conservation permits these operations. It does not construct them or make them free.

Independent preparations mean a tensor product before analysis. A separate time translation at each source multiplies **all** its marks by one common phase. Every result below survives independent unknown phases. A phase ramp on n is a physical change of relative phase. Independent random ramps remove coherence even at perfect charge conservation. A source oscillating across nondegenerate energies with a randomized launch would usually suffer just this problem. No common local oscillator is needed for the ideal degenerate protocol. Common addressing and an analyzer that stores successive records until all are present are substantial resources.

### Forecast the next comparison

Randomly route identically prepared batches to occupancy, two-copy SWAP or three-copy cyclic permutation measurements. Use a degenerate control in a coherent superposition of applying and skipping the permutation. Choose the cycle taking $(1,2,3)$ to $(2,3,1)$. For normalized records set

$$
G_{ij}=\langle i|j\rangle
=\frac{\sqrt{(1-q_i)(1-q_j)}}{1-\bar z_i z_j},\quad
(a,b,c)=(|G_{12}|^2,|G_{23}|^2,|G_{31}|^2),\quad
T=G_{12}G_{23}G_{31}.
$$

A SWAP has mean a on 12. The control read along X has mean $\Re T$, along the oriented Y axis $\Im T$. Reversing the cycle conjugates T with no reversal of the source events. Freeze the estimate from pair trials before opening triple results. The conditional prediction is

$$
P(+\mid\text{three successful records, X})=\tfrac12+\tfrac14(ab+bc+ca-abc).
$$

Use the normalized **finite** overlaps with an additional factor $(1-(\bar z_i z_j)^D)/\sqrt{(1-q_i^D)(1-q_j^D)}$ when predicting from device parameters. For a prediction from pairs alone use the error bounds in the [audit](theory-audit.md). Per attempted triplet the ideal success fraction is $s=\prod_i(1-q_i^D)$. Multiply the conditional probabilities by s, place $1-s$ in the unresolved bin. At $D=16,q_i=1/2$ this is about 46 unresolved per million attempts. No wrong label or revocation in the ideal unitary followed by an absorbing record. Real data must log input heralds, missed and multiple detections, overwrites, late arrivals, conversion errors and changes of assignment. A missing response without a deadline remains unresolved. Loss dependent on the label invalidates the formula. This is an endpoint prediction. Durability of a pointer needs an additional physical mechanism.

## From three pairs to a loop, and from triangles to a network

For a normalized complex Gram matrix with all entries nonzero choose anchor 0 and form

$$
K_{ij}=1-\frac{G_{i0}G_{0j}}{G_{ij}}.
$$

The one-pole family realizes G up to individual rephasings **if and only if** K is positive semidefinite of rank at most one. Indeed the disk substitution $w_i=(z_i-z_0)/(1-\bar z_0 z_i)$ gives $K_{ij}=\bar w_i w_j$. Conversely factor K, taking $w_j=K_{mj}/\sqrt{K_{mm}}$ at any positive diagonal or all zeros if K vanishes. Then $|w_j|^2=1-|G_{0j}|^2<1$. Rephase the anchor row positive. Solving the defining equation recovers G exactly. This is an existence result up to isometry on the span. It does not recover a unique apparatus, and measured occupations add further restrictions.

For three records anchored at 1, rank at most one reduces to $|T-ac|^2=(1-a)(1-c)|T|^2$. Using $|T|^2=abc$ gives

$$
2\Re T=ab+bc+ca-abc,\qquad \det G=(1-a)(1-b)(1-c).
$$

The imaginary part admits either sign where nonzero. For three, nonnegative diagonals and this minor suffice. For any number the Cauchy determinant formula also gives $\det G=\prod_{i<j}(1-|G_{ij}|^2)$, extended to coincidences by continuity. These are consequences of the normalized Szegő kernel. The rank criterion is the disk case of familiar complete Pick geometry, see [Rochberg](https://arxiv.org/abs/1803.02459). The project contribution is to turn it into a calibration and failure test for this clock mechanism. No claim of priority for the geometry.

**Four stations can fool every triangle.** Take diagonal 1 and every upper entry $e^{i\theta}/4$, $\cos\theta=47/128$. Hermitian completion is strictly positive by diagonal dominance. Every pair score is 1/16. Every triangle passes the real-loop equation. Anchor at the first station. The remaining diagonal is 15/16 and all upper entries of K are $h=1-e^{-i\theta}/4$. Rank one requires $h^2=(15/16)h$, impossible. Thus even compatible separate triples can fail together. Test both quadratures on triangles through a common anchor on the **same** population. They reconstruct G in anchor gauge. Avoid division near zero by testing cross-multiplied minors, with errors propagated from shared data. [Numerical comparison](disk.log) includes this example and 140 generated controls in sizes 3–6.

A natural distance is $2\operatorname{arcosh}(1/\sqrt{a_{ij}})$, twice the inverse hyperbolic tangent of $|(z_i-z_j)/(1-\bar z_i z_j)|$. This is a dimensionless curvature −1 hyperbolic distance of **states**. Two identical clocks on different planets can have zero such distance. Complex dimension one is supplied. With a common calibrated q, pair scores give cosines of differences of return phases via $a=(1-q)^2/(1+q^2-2q\cos\Delta\phi)$. Relative angles survive only modulo a turn and reflection with these data. Neither a length in metres nor an elapsed time follows from a phase without a transport law, a phase increment and a branch rule.

## A timed realization and a discriminating intervention

Even a continuous family of ordinary packets $\psi_i(t)=\sqrt{\Gamma}\exp(-\Gamma t/2+i\nu_i t)$ on $t\ge0$ has $G_{ij}=1/[1-i(\nu_j-\nu_i)/\Gamma]$ with angular frequencies. Set $p_i=1-2i\nu_i/\Gamma$ and $z_i=(p_i-1)/(p_i+1)$ to obtain this kernel up to packet phases. It requires alignment of the packet edges. More generally a timed implementation of the exact same bank matches every endpoint reading, including occupancy. Vary independent arrival spacing, reverse the bank, and swap the comparator. Spacing invariance requires protected storage with no relative free evolution. Overlapping carriers require separate source registers and validated number resolution. Backward injection implements a different boundary condition and need not give geometric weights.

**Exploratory test with an independent spatial reader.** Route the two rails through known phase shifts $\beta_1,\beta_2$ before conversion. The joint phase is $M_i\beta_2+n(\beta_1-\beta_2)$. Calibrate q by local counts and use an identical reference register. Common propagation cancels, however long. A differential shift of $\pi/2$ gives overlap squared 1/5 for q=1/2 and $\pi$ gives 1/9. For fixed total energy a universal rule assigning a phase per mark to the *mean* delay fails this common-mode control. For example, in a dispersionless path with independently calibrated angular frequency ω, add delays $(d,d)$ or $(2d,0)$ with $\omega d=\pi/4$. Equal mean delays give 1 versus 1/5. A static phase plate can also imitate either reading. Vary ω and arm displacement independently and compare with a separate two-way range reader. Seconds, optical phase response, mechanical displacement and phase winding are supplied here. No evidence yet on matched devices.

The [independent phase-mask attack](theory-audit.md) holds all three histograms and all three pair scores fixed at $q=1/2$, $(a,b,c)=(1/9,1/5,1/5)$. The predicted positive fraction changes from .520000 to .503704. At size .01 two-sided and 90% power the normal approximation requires about 14,008 accepted triple trials if calibration is exact, or 15,017 trials **per setting** with equally sized independent pair samples using linear error propagation. Add losses and systematic margins. A resolved 0,4 pair interference term changes from +1/32 to −1/32, so a cheaper control can expose that particular plate. A general product source with matched full density matrices cannot change the loop without changing propagation or measurement. A common hidden preparation variable breaks factorization. Shuffle source batches and vary delays, and test product structure independently.

## From independent counts to a shared interval

Let $x_{ij}$ be the number of j quanta exchanged per i quantum in a closed resonant conversion, measured by ratios of integer counts over a batch. With fixed positive gaps $E_i$, $x_{ij}E_j=E_i$. Multiplication around a loop gives unity. Side work fractions $p_{ij}$ multiply this by $\prod(1+p_{ij})$. Integer resonance itself is a restriction. Identifying the conversion with a frequency ratio assumes $E_i=h f_i$ in cycles. The shared h cancels and is not derived. An edge-specific factor can break closure. Time-independent node-specific factors still telescope.

An operational alternative uses repeated tagged emissions. Divide a receiving count difference by the corresponding sending count difference at unchanged transit delay to obtain the relative slope. If delay drifts, that drift aliases into the slope. On a connected graph with inverse ratios on reverse edges, all loop products equal one iff there exist positive node scales with these ratios. Fix a root, multiply down a spanning tree and use each remaining edge's cycle to verify its ratio. The solution is unique up to one factor. Thus an interval at any node can be expressed in root counts without comparing origins. Disconnected components have independent factors. This requires linear stable counters over the window. The stationary quantum bank alone supplies no such stream or equality of its count rate with a resonant gap.

## What order survives arbitrary offsets?

In common count units let a station read $u_i=t+o_i$. Here t is an **auxiliary affine embedding**. For every matched send and receipt impose $o_j-o_i\le D_{ij}=u_j^{R}-u_i^{S}$ from nonnegative transit plus storage. Keep the tightest edge for repeated measurements. This requires neither reciprocity nor a known speed. In a finite strongly connected network feasibility is equivalent to absence of a negative directed cycle. Necessity follows by telescoping. For sufficiency let $d_{ij}$ be shortest path costs with diagonal zero. Any row of d is feasible by its triangle inequality.

For any two tags put $\Delta u=u_j-u_i$. The exact possible differences in the auxiliary coordinate are

$$
\boxed{\Delta t\in[\Delta u-d_{ij},\ \Delta u+d_{ji}]}.
$$

Every feasible offset difference lies between $-d_{ji}$ and $d_{ij}$. Every intermediate x occurs, since $o_k=\min(d_{ik},x+d_{jk})$ satisfies every edge and $o_j-o_i=x$. This is the content of Lean **allOffsets**, **forced** and **chronology** once costs are closed. The minimum construction also makes the bound sharp with unobserved one-way delays. With uncertain tags use conservative upper bounds on edge differences and include error on the queried tags. Correlated errors may shrink the attainable set. A negative cycle flags inconsistent assumptions or data. It does not diagnose time travel.

In [the example](route.log) the A→C cost 14 tightens to 3 via 5 and −2. The reverse cost is 8. Equal displayed tags allow differences from −3 through +8. A tag difference +4 forces +1 through +12. The same network supports both ambiguity and strict order. The midpoint convention cannot certify extra order. If all admissible values are positive the later tag is later **in this model**. Only local succession and actual matched messages and their transitive consequences establish operational dependencies. A joint tritter and a chronological inequality do not show causal influence between remote preparations. Without inputs fixing direction and positive delay, reversing the entire construction remains an option. No entropy arrow follows.

The quantity $(d_{ij}+d_{ji})/2$ is a nonnegative symmetric pseudometric by the two directed triangle inequalities. It is also half the uncertainty width above. Under local re-zeroing each d changes by an endpoint difference, so the width is invariant. This can combine different paths or epochs. It need not be a single physical round trip. For one stable pair the same half-sum includes storage. A reciprocal link fixes its offset by the half-difference. An asymmetric link adds half the directional imbalance to that estimate. Closed directional differences persist, as in [Minguzzi's discussion](https://arxiv.org/abs/1009.3005). Converting to metres needs speed, latency and path geometry. Shorten travel by h units and add h to internal dwell on both directions. All tags survive. A separate displacement or momentum-transfer probe is essential. The clock-state distance, delay pseudometric and material length have no proved universal relation.

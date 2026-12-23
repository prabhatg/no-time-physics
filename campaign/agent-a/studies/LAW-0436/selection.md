# Can an event select a partner without a distance?

## Selection and its failure

The [repeat check](prior.md) and [opening plan](gate.md) narrow the question to neutral marks, where there is no displacement of conserved charge to price. Supply N ≥ 2 addressable sources and N receivers, distinct roles, one internal two-state mark per port, binary possible contacts between **all** opposite roles, a many-body cost and event ordering. Supply neither coordinates nor a tick duration. The complete candidate set is itself a physical assumption about access. The two parts of a device can equally represent two consecutive layers.

For each endpoint with degree d add

$$H(d)=A\,d(d-1)/2-Bd,\qquad 0<B<A.$$

At zero temperature $H(0)-H(1)=B$ and $H(d)-H(1)=(d-1)(Ad/2-B)>0$ for d ≥ 2. The local minima can coexist. Every perfect matching and only those matchings minimize total energy, with gap at least $\min(B,A-B)$ to any non-minimizer. This is a static criterion. It does not by itself prepare the state. If desired a symmetric discrete dynamics starting empty adds one random edge between currently unused endpoints per event, strictly lowering the cost. It finishes after N additions with every matching equally probable. It assumes global vacancy access and an event sequence. The preferred coordination of one comes from the chosen penalty and is reproducible for the same parameter interval on a background metric. No scale was fixed.

Independent permutations of each role act transitively on candidate edges. From invariant data a unique equivariant classical graph would have identical indicators everywhere, hence be empty or complete. A symmetry-breaking sample, invariant mixture or superposition avoids that statement. Under uniform sampling a particular sender reaches each given receiver with probability 1/N. A quantum register with orthogonal matching branches and a controlled transfer gives the same marginal when the register is ignored.

**Dynamics after selection.** Freeze one realized matching long enough to test it. The proposed updating event draws two receivers uniformly without replacement and interchanges their partners, preserving energy. Then swap the internal marks along all matched pairs. These operations are explicit inputs. Even conditional on the old matching, any specified previously unpaired source reaches a receiver with probability $p=1/\binom N2$. On a fresh fair bit with every other source blank, reading that receiver gives success $(1+p)/2$. A constant nonzero advantage already violates strict zero influence beyond a finite prior neighborhood. The advantage decays with N. This calculation does not give reliable order-one communication between arbitrarily many ports in a single trial, nor does it concern a laboratory faster-than-light link.

* A single pair exchange uses $\exp(-i\pi\,\mathrm{SWAP}/2)$ on neutral internal states with no net charge transport. The rewiring event is a supplied nonlocal resource even if the transfer itself is cheap. Requiring only the fixed matching forever would leave disconnected pairs.
* Any permutation of output marks is supported. On a cycle labeled only for auditing, a desired translation can be chosen as the initial matching or reached by exchanges. Two distinguishable co-moving marks in a composite can be exchanged together as one internal register. Positive probability is enough for a strict support test. This does not imply deterministic control over the draws.
* A prepared register can carry a bit on successive selected partners. The vacuum, a single tagged particle and a typical thermal state cannot bound this channel. The prepared relay of 0432 need not be synthesized gate for gate since one allowed transfer already violates the necessary isolation premise.

The candidate fails the [gate](gate.md) here. Its absence of a restriction on eligible partners is precisely the problem. No fit to sky, particle or gravity data follows. A theory imposing a different dynamical restriction on which pairs can update remains open.

## Separate resource theorem for a previously selected relation

This diagnostic concerns a reusable spatial relation. Selection alone might be a single random encounter at negligible memory cost. Can the device answer a fresh question about **the same** encounter later?

Assume even N, a uniform bijection $\pi$ from receivers to sources sealed by a referee before a challenge, and a program state $\rho_\pi$ of dimension D. Count all matching-dependent internal states, control wires, correlations and any accessible reference system as part of that program. Independent fresh ancillas and fixed processing are free. Draw a uniformly balanced string $s\in\{-1,1\}^N$ independently, and a uniform receiver j. A fixed quantum processor given j, s and the program guesses $s_{\pi(j)}$. It can consume the state, see the entire pattern, and perform any measurement. The referee's matching record never enters the processor. Let mean accuracy be $1-e\ge1/2$ and $\beta=1-2e$. Labeled ports are essential. If permutations are unobservable gauge copies, or the matching is assigned retrospectively, this test has no force.

**Bound in bits.** Write $q=\beta+(1-\beta)/N$, $s_m=\beta/m+(1-\beta)/N$, and $d_2$ for binary relative entropy in bits. Then

$$
\log_2 D\ \ge\ \sum_{m=1}^N d_2(q\Vert s_m).
$$

In particular, perfect success requires $D\ge N!$. For fixed bias the leading cost is $\beta N\log_2 N+O(N)$ bits. These are information bounds on a specified device, with no energy, dissipation or metric inferred. The proof below is analytic. [Lean](Work.lean) checks arithmetic reductions and [enumeration](selection.py) checks examples. Neither verifies the quantum entropy proof.

### Proof

1. **A common observable.** For each j pull the binary decoder back to a Hermitian contraction $M_{j,s}$ on the program. Write $B_{ji}=\mathbb E_s s_i M_{j,s}$. These operators sum to zero over i. For every vector v apply the analysis operator of the sign functions to the vector-valued function $M_{j,s}v$. The sign Gram matrix has diagonal 1 and off-diagonal $-1/(N-1)$, hence norm $N/(N-1)$. Consequently $\sum_i B_{ji}^2\preceq N I/(N-1)$. No commutation is needed.

2. **Two reference experiments.** Measure $B_{ji}$ spectrally using classical j and i. Under P take $i=\pi(j)$ and the actual program. Under R keep the same j and program but draw i uniformly independently. For the outcome X, $|X|\le1$, $\mathbb E_P X=\beta$, $\mathbb E_R X=0$ and $\mathbb E_R X^2\le1/(N-1)$. This is a proof device. The decoder has no access to i.

3. **Reveal receivers in a random order.** Apply the chain rule to $I(\pi:Q)$ with Q the program. At a step with m unused sources, condition on order and the earlier assignments. The conditional mutual information compares the joint law with one that keeps the conditional program and independently samples a remaining source. Apply the same measurement and discard the earlier records. Averaged over orders and assignments the true law is P. In the product comparison, given the underlying program permutation and current j, the true source is drawn with probability 1/m and each other one with probability $(m-1)/(m(N-1))$. Thus the comparison law is $bP+(1-b)R$, $b=(N-m)/(m(N-1))$. By data processing this step contributes at least $D_{\rm KL}(P\Vert bP+(1-b)R)$ in consistent units. The decoder and the measured operators ignore the prefix. This independence matters.

4. **Scalar inequality.** Put $a=-1/(N-1)$ and $r=1/N$. The reference law supported at a and 1 with mass r at 1 has mean zero and second moment $1/(N-1)$. For any smooth function y with nonnegative second and third derivatives on [−1,1], its quadratic interpolant tangent at a and equal at 1 majorizes y. The error has sign $(x-a)^2(x-1)$ and the quadratic coefficient is nonnegative. Hence $\mathbb E_R y(X)\le(1-r)y(a)+r y(1)$.

   For $0<\beta<1$ and $0\le b<1$, put $s_*=bq+(1-b)r=s_m$. Choose $y(a)=(1-q)/(1-s_*)$ and $y(1)=q/s_*$. Interpolate **$\ln y-by$** affinely in x between those two points and extend the line down to −1. Use the increasing inverse branch $0<y<1/b$ (exponential at b=0). The line is increasing, the inverse has derivative $y/(1-by)$ and its next two derivatives are positive. The preceding majorization therefore applies. The variational lower bound in nats is

   $$D_{\rm KL}(P\Vert bP+(1-b)R)\ge 1+\mathbb E_P[\ln y-b y]-(1-b)\mathbb E_R y.$$

   This follows from $\ln u\le u-1$. The affine expectation is exactly the average at a and 1 with weights $1-q,q$ because that law has mean β. Insert the reference bound. The linear y terms cancel the 1, leaving binary divergence with q and $s_*$. Divide by $\ln 2$. For m=1 the bound is zero. Zero bias is trivial. Perfect bias follows by adding independent random guess noise and taking its probability to zero.

5. **Sum and attain the leading term.** Mutual information with a classical label is at most $\log_2 D$. Since $s_m\le1/m$, each binary divergence is at least $q\log_2 m-h_2(q)$. Sum, then use Stirling. For an upper construction store the images of the first $\lceil\beta N\rceil$ receivers and guess randomly elsewhere. This takes $\log_2[N!/(N-\lceil\beta N\rceil)!]$ bits up to rounding. Randomizing the stored subset to respect label covariance adds at most N bits. This matches mean accuracy only. For comparison, applying step 4 with b=0 to each receiver separately and using conditional entropy subadditivity gives the weaker $\log_2 N!-N[h_2(q)+(1-q)\log_2(N-1)]$.

### Limits, checks and an exploratory measurement

At zero error any distinct pair of permutations is separated by some j and a balanced pattern. Perfect decoding requires mutually orthogonal supports. If programs arise only by permuting N local d-level factors of a common seed, even with an inert auxiliary, purify the seed and apply the same permutations. Orthogonality forces their alternating sum to have norm $\sqrt{N!}$. The antisymmetrizer vanishes for d below N, so d ≥ N. With noise the common auxiliary Schmidt support has dimension at most $d^N$, giving only $2N\log_2 d$ as an upper bound on the orbit's log dimension. [Entangled color coding](https://arxiv.org/abs/quant-ph/0409173) illustrates why continuity of the exact local threshold would be unsafe.

The parameter q is **not** a guaranteed identification probability. Four tetrahedral pure qubit states encode one source. The optimal balanced binary cuts have bias $1/\sqrt3$ from the length of the mean of two Bloch vectors. The resulting q is .683, yet any four-outcome identification measurement succeeds with probability at most $2/4$ by its total trace.

[Enumeration](selection.log) includes all balanced patterns and permutations up to six ports and binary contact graphs up to four per role. At 90% accuracy and N=64 the chain bound is **201.199 bits**, with an explicit prefix scheme using 267.160 before rounding. At N=1024 the interval is 6407.023 to 7492.979 bits.

**Four-port witness, outside the ranked inventory.** Isolate a four-dimensional program bus. On each reset a custodian chooses one of 24 permutations uniformly, encodes it, then disconnects all controls and draws one of six balanced patterns and one of four receivers independently. Retain the target offline. Count missing guesses as wrong. A bus with no correlated references has accuracy at most .858102 by numerical inversion. Use the conservative .87 ceiling (the bound at .87 already exceeds two bits). With independent resets, 245 or more successes in 267 reject this ceiling at size .009915 or less and power .99154 at .95 accuracy. Compare a positive 24-label memory with a deliberately limited four-level bus. Use the same binary likelihood and rank-one information as in [the portfolio](portfolio.md). A rejection first challenges dimension, isolation, independent settings or readout assumptions. It would not by itself demonstrate emergent space.

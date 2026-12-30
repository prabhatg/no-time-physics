# Independent mathematical audit · Regularity consumes a phase register

I read the [decision record](gate.md) and derived these checks without the experimental scores or the main evaluator. The timing observable below is a binary string indexed by actual local contacts. A 0 records a contact without an output and a 1 a contact with one output. An observer seeing only the emitted labels has a weaker instrument.

## A sharp tradeoff for a finite device

Consider a finite strongly connected stationary Markov machine. Allow multiple edges and state-dependent probabilities. Every admitted edge has positive probability. Take a mean of one emission per two contacts and write $y_e=2b_e-1$, where $b_e$ is the emitted count on edge e.

The following are equivalent.

1. The variance of total emissions divided by contact count tends to zero.
2. The sum of y around every directed cycle is zero.
3. There is a bounded integer height H on states such that $y_e=H(j)-H(i)$ on every edge from i to j.

Indeed, for transition matrix P solve $(I-P)h=E[y\mid i]$. A solution exists since the stationary mean vanishes. Then $D_e=y_e+h(j)-h(i)$ has conditional mean zero, so the variance of the sum of D over n contacts is $nE[D^2]$ by martingale orthogonality. The end correction is bounded. Cauchy–Schwarz bounds its covariance with the sum by a constant times $\sqrt n$. Thus the limiting variance per contact for the emissions is $E[D^2]/4$. Zero forces every D to vanish and implies the cycle condition. Under the cycle condition define H by the path sum from one fixed state. Any two paths to a state can be closed by the same return path, proving independence of path. Conversely the telescoping height change is bounded. This argument includes periodic chains.

**Consequence for emergence.** Height parity flips on every contact. The internal two-phase register is compulsory even if the output stream looks random. More generally at a reduced rational mean $p/q$ use $y=qb-p$. The height modulo q advances by $-p$ each contact. Every directed cycle then has length divisible by q, requiring at least q active states. There is a local ordering phase, with no duration assigned to a contact.

Let $L=\max H-\min H$. Then the binary timing-word entropy rate in bits per contact obeys

$$
h_{\rm word}\le\log_2\!\left[2\cos\frac{\pi}{L+2}\right].
$$

After shifting the lowest height to zero, each length n word traces a walk on the path $0,1,\dots,L$. The adjacency matrix A of this path has positive eigenvector $v_i=\sin((i+1)\pi/(L+2))$ with eigenvalue $\lambda=2\cos(\pi/(L+2))$. The number of words is at most the sum of entries of $A^n$, bounded by a constant times $\lambda^n$ by comparison with v. The bound is attained by transition probabilities $A_{ij}v_j/(\lambda v_i)$ in stationarity, since the path probability telescopes to a bounded factor times $\lambda^{-n}$. Discarding the initial height can lose at most $\log_2(L+1)$ bits in the whole word.

At L=1 there is no fresh timing entropy. At **L=2**, at least three active states are required. Starting at the middle, each excursion must choose 10 or 01, then return. The ceiling is exactly **one bit per output**, attained by the proposed rule. Equality requires independent fair excursion choices in the stationary word, since conditioning a binary choice on its past can only lower its entropy below one unless it remains fair. A random phase origin restores contact stationarity. The cost equivalence is limited to information encoded by placement within the contact stream. Independent side labels or missing non-emitting contacts change the accounting.

This is a sharp bound for the stipulated class using elementary graph and entropy arguments. It does not imply physical clock precision against an independent reference. With an independent Poisson contact count of mean At and stationary initialization, the law of total variance gives $\operatorname{Var}(N_{\rm out})=At/4+O(1)$ when the height is bounded. The Fano factor tends to 1/2 even at zero relative diffusion. For a meter tied to the same contacts, the contact-count noise cancels.

## A rival matching every finite binary calibration

Randomize the starting phase and let p(w) be the resulting probability of an ordered contact word. For any m at least one, store the last m bits w and append b with probability $p(wb)/p(w)$ on positive histories. Initializing with p(w) is stationary by marginalization. This machine is irreducible because a valid prefix can be followed by a sequence of fresh excursions and either phase of the target word. It matches **every** word probability through length $m+1$. However, repeating an odd-length pattern consisting of 0 followed by sufficiently many 01 pairs makes only one adjacent 00 per period. Each local window through length $m+1$ is admissible, so this is an allowed cycle with sum −1. It has positive count diffusion. Thus no fixed finite set of short binary words certifies the absence of eventual slips without a memory bound.

[Exact calculation](mathcheck.py) verifies all words through the required lengths for m from 1 to 7 and solves the stationary Poisson equation by rational elimination. At m=5 the rival matches all 64 six-contact words and has output variance per contact tending to 1/96, against zero for the proposed clock.

**Prospective intervention.** Randomize the initial phase independently on each trial. Capture every contact without changing it. When the first six yield 001010, latch the prefix before allowing the next contact. The true pair rule has revealed its alignment through 00, forcing the next bit to be 1. The m=5 rival gives 3/4. Accept the first 16 such prefixes without access to the continuation. All 16 continuations equal to 1 have probability .0100226 under that specified rival and probability one under ideal pairing. Each prefix has probability 1/32, costing 512 launches on average. Record all misses and revocations. For independent symmetric continuation-read errors e and perfect prefix detection, power for this strict rule becomes $(1-e)^{16}$. Prefix errors, backaction, memory between launches or selective loss require new calibration. No elapsed-time bins are used.

The m=6 rival already defeats this discriminator. Also, observing the joint output tag and placement can expose parity earlier. Appending independent fair tags to the rival matches the unconditioned tag sequence only. The timed implementation of the original machine survives all the proposed order tests by applying its transitions at independent exponential contacts and honoring the same interventions. An observed stationary string alone cannot decide whether there was an underlying continuous clock.

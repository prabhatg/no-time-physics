# A return, a record and a prediction

## A closed exchange with an autonomous section

Take eight configuration sheets. Two reservoirs hold $r$ and $7-r$ tokens of energy 3. On the interior of a sheet let

$$0<q<\ell_r=64+\sqrt{2}r,\quad \omega=dq\wedge dp+\Lambda\,dx\wedge dy,\quad
\mathcal H=p^2/(2\mu)+3r+3(7-r).$$

The carrier is a relative coordinate with positive momentum p, reduced mass μ and free motion. The neutral internal variables lie in the half-open unit square. Use three strips in x, ordered by d=4,5,6 with widths $w_d=(\epsilon/2,1-\epsilon,\epsilon/2)$ and left ends $a_d$. Omit empty strips. At the far boundary of each sheet glue into a new sheet by

$$H=[r+d\ge8],\quad J=d-8H,\quad s=r+J,\quad
(x',y')=((x-a_d)/w_d,a_d+w_d y),\qquad (q',p')=(q-\ell_r,p).$$

J is the **actual signed transfer** to the first reservoir. There is no addition of d followed by a debit. A low moves 4–6 from the second store, a high moves 2–4 back. Both are affordable in the incident state. Energy and the two-form are preserved on each open chart. The output y strip recovers d, then $r=(s-d)\bmod8$. Inverted traversal uses this inverse, not the forward policy. For p positive the next contact follows after $\mu\ell_s/p$. When p vanishes in the interior it never follows. A disconnected circulation that misses the seam forever is another failed preparation. A permanent attractor fed by positive stationary flux would contradict invertibility on this finite invariant section. A lossy stop requires other degrees of freedom.

This is an autonomous **hybrid boundary condition**. The stocks and switching mechanism are co-located at the seam. A flying system merely closes the circuit. The jump, widths, guide, positive orientation and zero controller energy splittings are postulates. The seam does not derive a switching potential, a microscopic scattering cross section or a thermodynamic arrow. The reverse orientation can implement the inverse, but the forward preparation has no assumed detailed balance. Momentum p continues through the seam in the guide coordinate. An actual bent guide and the packet experiment require support impulses. The timed generator has a clock variable q. A monotone relabeling of a given trajectory preserves the sequence. Arbitrarily changing relative speeds between different apparatus components need not preserve the races.

### Preparation and return statistics

Uniform stock and uniform area are invariant at contacts. Cylinder lengths are products of strip widths, so the d sequence is independent with these weights. Uniform stock remains uniform conditional on any specified **whole** branch word because each branch acts by a translation. Neighboring stocks are dependent. A state held over the following flight instead gives

$$P_{\rm held}(H)=\frac{\sum_d w_d\sum_{s<d}\ell_s}{\sum_s\ell_s}.$$

At ε=1/2 this is .6064121 against .625 at contacts. Constant lengths agree, lengths $64+s$ give .6115741 and carry a perfect lattice phase. Under the half-open convention the d=4 cycles on {0,4} and {1,5} have an irrational period ratio for the chosen lengths. This excludes a common period unit for these orbits. It proves neither absence of clocks nor mixing of the continuous flow.

At ε=1/2 replace the continuum by M two-bit cells with independent uniform initial symbols encoding 4,5,5,6. A seam reads the front and rotates by one. On $8\cdot4^M$ states the update is a permutation. After M returns the tape is unchanged and the stock has advanced by the tape sum S modulo eight. Thus $8M/\gcd(8,S)$ is a period, potentially nonminimal. The first M branch choices reproduce the ideal statistics exactly. Conditioning on a previous sign and forecasting 64 more needs M≥65 for this argument. A finite closed permutation cannot supply infinite independent innovations. This tape costs 2M uniform bits. Any discrete deterministic preparation realizing the whole M-digit law needs entropy at least $3M/2$ bits by grouping initial probabilities by output word, and support of at least $3^M$ points. This bound applies to digits, not just signs. The continuum consumes precision in initial x and stores history in y. The stationary distribution is an ensemble assumption, not the prior of every observer on a particular periodic tape.

## What a finite observer can know

Write $F=1-H$ into a protected blank at the outgoing contact. Only the sign line goes to the predictor. In flight even the branch addressed next is inaccessible. At a distinct incoming port the stored bit can set a comparison latch before the next exchange. On the finite tape recover the previous high by $[s<d_{\rm last}]$ and XOR away the original bit before shifting again. A clean reversible operation uses the recovered sign as a control. Copying F to keep a record still needs a blank. For a reversible comparison with no retained report, compute the next sign into a temporary at the encounter, compare with F, undo that computation, unwrite F and execute the exchange. A comparator cannot clear all arbitrary inputs to the same joint state injectively. The three-bit version needs more storage, or reversible recovery of the earlier suffix from the tape and stock. A paid persistent observer must ultimately account for both heat and archived bits.

Capacity gives a distribution-free theorem. A store in $[0,C]$ cannot receive twice consecutively if every gain is at least $m>C/2$. Here a low ends with at least 4. A high consumes at least 2, so four consecutive highs are impossible. Under stationarity with mean d=5, $E[H]=5/8$ by zero net drift. The pair probabilities LL, LH, HL, HH are $0,3/8,3/8,1/4$. Thus the opposite-sign rule wins 3/4, including success 3/5 after high. On low-only trials an always-high guess also wins every time. For the stronger benchmark use all contacts and the best constant policy, 5/8.

For $0<\epsilon<1$ the feasible finite sign words are exactly those avoiding 00 and 1111. Concatenate blocks 01, 011, 0111 starting at zero using d words (4,4), (6,5,5), (6,6,6,6), each ending at zero. Take substrings to handle partial end blocks. A certain decision exists precisely after a low or three highs. Even knowing an infinite sign past almost surely cannot raise certain coverage in the independent model. In remaining cases the suffix is 01 or 011. For every possible pre-low stock 0–3 choose low digit 6 for stocks 0,1 and 4 otherwise. This leaves 6 or 7. Use high digit 4 for 01, or 6 twice for 011. Either leaves 2 or 3, allowing both next signs via 4 and 6. Each path has positive probability independent of the earlier history, with a uniform positive lower bound for fixed ε. At ε=1/2 the probability of 111 is $[2(1/4)^3+3(1/4)^2(1/2)]/8=1/64$. Maximal certain coverage is **25/64**. Direct stock access would allow 6/8.

An additional decision analysis of the [word weights](words.csv) finds that the best policy with two or three previous signs predicts low exactly on suffix 11. Its accuracy is 27/32. This uses the independent law, unlike the capacity exclusions. A real prediction before the first recorded contact requires other information.

## A closed counterexample to the observer

Insert an involution $s\mapsto7-s$ halfway through each return path. Keep the length selected at launch by routing the second half along the same physical path, with its index recoverable from the complemented stock. The two stocks exchange their contents locally at the stores through a hidden contact triggered by the carrier or a return signal. Any finite propagation delay has to fit the path budget. This is a second ideal seam. Total energy, branch probabilities and the entire stationary one-contact law $(r,d,s,H,\ell_s)$ are unchanged. Two contacts compose to a random translation by $d_i-d_{i+1}$, which mixes the stock for interior ε. After a low the emitted stock has weights (1,3,4,4)/12 on 4–7 at ε=1/2. Under the swap the next low probabilities are (1/4,3/4,1,1), hence the predicted high occurs only **1/8** of the time. Overall opposition wins just 3/32. Read the upper-half flag at launch and again before the next release. It must persist and the swap always flips it. The swap also breaks a reset using s without a continuity check. A single skipped contact, even with no swap, reduces high-after-low to 5/8. Dropped records must be flagged independently.

The stock continuity test detects this specific attack. A pair of extra transfers could restore the same flag or even the full stock. Neither an invariant total nor all single-contact fields suffice to identify the intervening dynamics.

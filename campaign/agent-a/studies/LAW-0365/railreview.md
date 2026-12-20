# Do the marked clock events block one another?

[Supplement](supplement.md) · [Independent calculation](railcheck.py) · [Numerical bounds](railcheck.log)

I received the supplementary design and the warning that the emitting chain could obstruct a direct leg. No primary implementation or scores were used. This analytic extension compares equal access to the two chain tags, local packet memory and covering edges of the **full** order. Prospective times in these calculations belong to the evaluator. They are absent from the relay logic.

## A rate-independent ceiling on direct links

Take 64 legs, $d=1/64$, $a(t)=(1+t)^p$ with p=0,1,2, Poisson marks on each comoving chain of rate r per proper duration, and a marked launch at conformal time zero. Ignore bulk points initially. From a departure at t let the first reachable opposite mark be at $t+d+w$. An additional emitting-chain mark between t and $t+w$ obstructs the original link. The opposite chain has no obstructing point by earliest reachability. Ignoring source marks outside the open interval is legitimate.

Compare the first source and destination excess waits in the same variable u starting at 0. Their hazards are $A(u)=r a(t+u)$ and $B(u)=r a(t+d+u)$. The conditional success probability is
$$
 \int_0^\infty B(w)\exp\left[-\int_0^w(A+B)\,du\right]dw
 \le \frac{q}{1+q}\le \frac{\sqrt q}{2},\qquad q=\left(\frac{1+t+d}{1+t}\right)^p .
$$
Indeed $B/A\le q$, and the integrand with $A+B$ replacing B is a normalized first-arrival law. The second inequality follows from $(1-\sqrt q)^2\ge0$. At each earliest arrival, previously checked mark constraints lie in its past. Future independent increments are fresh at that stopping time. Equivalently, the destination wait uses only increments after $t+d$ and the new source wait only those after t. The i-th departure has $t\ge i d$ counting from zero. Replacing t by $i d$ and telescoping gives
$$
 P(\text{64 direct links})\le 2^{-64}(1+64d)^{p/2}\le2^{-63}.
$$

The bound includes every preparation in the denominator. Flat space without bulk attains $2^{-64}$. Adding independent bulk can only reduce the direct-link probability. Thus a dense pair of rails does not approach a sequence of strictly direct marked covers. Declaring marks ineligible as obstructions would change the order used to define a link.

## Causal alternative using only marked edges

Selecting a globally shortest path at launch assumes knowledge of the future. A different implementation broadcasts on the outgoing **marked** covers of the full order. At most one edge goes to the same rail and one to the opposite rail, since later marks on a given chain are obstructed by the earliest reachable one. On the emitting rail, forward the leg label and payload at each same-rail cover. At the opposite rail, the first receipt immediately initiates the next labeled leg. Ignore later duplicates by storing the label. This uses the two tags, zero processing time, an outgoing port on each marked covering edge and local state. It need not route through any bulk event. If a receiving tip alone can determine cover status, ideal delivery and filtering there is a separate apparatus assumption. No finite-energy broadcast implementation, quantum state cloning or global pruning of stale copies follows. A finite evaluation restricts attention to the causal past of its last scored event. A physical realization needs a termination and energy budget.

**Sufficient condition.** If the open causal interval from departure to the ideal earliest opposite mark is free of bulk points, any intervening points are precisely a consecutive list on the source rail. Ordered from earliest to latest, these give a saturated marked path ending with one cross-rail edge. Broadcast reaches the ideal first endpoint with no path optimization. If this holds on all ideal legs, induction gives exactly the ideal relay's returns. The strict preparation can still fail on almost every launch. With ports on every bulk cover too, unrestricted flooding would reach the earliest endpoint in any finite interval by existence of a saturated chain. This stronger communication resource is unnecessary for the high-rate result below.

## Quantitative bounds for the same clock budget

Generate the ideal earliest path before exposing the independent bulk. For leg i,
$$
 E_i=r\int_{t_i+d}^{t_i+d+w_i}a(u)du
$$
are independent unit exponential variates by the same future-increment argument. Put $A_i=1+(i+1)d$, then $w_i\le E_i/(r A_i^p)$. At $r=10^7$ define $z=128/r$. Except with probability at most $(2/e)^{64}<3\times10^{-9}$ by the exponential moment at 1/2, the **sum** of all 64 excess waits is at most z. This ensures every conformal round trip is within 1% of $2d$, since $z<.01(2d)$. It also bounds every arrival by $(i+1)d+z$.

In a unit flat diamond the expected bulk count is $N=10^{12}$. The flat diamond between the leg endpoints scales in volume by $[(d+w_i)^2-d^2]^2$. On the preceding good event its physical volume is bounded by the flat volume times $(A_i+z)^{4p}$. The chance of any bulk obstruction is bounded by the sum of the means. To average, use the good-event upper envelope and then drop the indicator on the nonnegative polynomial in $E_i$. Writing $s_i=rA_i^p$, the probability of a missed earliest endpoint **or** a timing failure is at most
$$
 (2/e)^{64}
 + N\sum_{i=0}^{63}(A_i+z)^{4p}
 \left[\frac{8d^2}{s_i^2}+\frac{24d}{s_i^3}+\frac{24}{s_i^4}\right].
$$
No independence between the obstruction events is needed. For $r=10^4$, already the first 1%-accurate bounce requires $E_0+E_1\le k=r(.02d)(1+2.02d)^p$, since both waits then occur before $2.02d$. This necessary condition has probability $1-(1+k)e^{-k}$.

|Host|Direct success ceiling, all 64, any r|Marked broadcast failure ceiling, high rate|Earliest timing success ceiling, sparse first bounce|
|---|---:|---:|---:|
|Flat|5.422 × 10⁻²⁰|.001251|.818761|
|Radiation|7.667 × 10⁻²⁰|.002947|.831857|
|Matter|1.085 × 10⁻¹⁹|.007898|.844465|

[Code](railcheck.py) checks the direct product and high-rate bounds by rational arithmetic with $e>2.718$. The sparse column evaluates the elementary distribution numerically. At high rate the marked-only construction therefore couples to the earliest-timing reference within the displayed error budget. Its full count-reader success is bounded below by the ideal reader's success probability **minus** this budget. The timing result alone cannot certify the independent duration, radar, drive or inverse tests. If tags, comoving status or edge delivery fail, neither the ideal reference nor the alternative follows from the unlabeled order.

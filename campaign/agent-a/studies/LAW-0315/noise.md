# What an order observer pays for precision

## The cheapest finite host already has growing point noise

**Analytical.** For $V\pm iJ/2\succeq0$, diagonalize iJ. Each diagonal variance in that basis is bounded below by half the absolute eigenvalue. Thus $\mathrm{tr}V\ge\|J\|_1/2$ with trace norm, attained by $V=|iJ|/2$ (the finite SJ symmetric part). For n ordered sites on a chain, $J=S/2$ with $S_{ij}=\mathrm{sgn}(i-j)$. Geometric vectors with ratios $r^n=-1$ diagonalize S by summing two geometric series. The eigenvalues of iS are, up to order, $\cot((2j+1)\pi/(2n))$. The minimum average variance is asymptotic to $\log n/(2\pi)$ by the two harmonic tails. Uniform finite point variance on arbitrarily long chains is impossible. Rechoosing the minimizing state after adding future sites changes earlier noise. This is a preparation change.

For a uniform permutation order on n points, $J=(S_u+S_v)/4$ from the two ranks. The same leading coefficient holds **in expectation**. Conditional on the first rank, let $A=iS_u,B=iS_v$, $T=\|A\|_1\sim(2n/\pi)\log n$. Triangle gives $2T$ as upper bound on $\|A+B\|_1$. For a lower bound take P onto the largest $r=\lfloor n/\log n\rfloor$ absolute modes of A for large n, Q its complement. Test the trace against the Hermitian contraction
$$
P\,\mathrm{sign}(A)P+Q\,\mathrm{sign}(B)Q.
$$
The cross terms vanish in expectation under reversal of v. The A part loses only $O(n\log\log n)$ by the cotangent tail. Expanding Q twice, the B part is at least $T-3\mathrm{tr}(P|B|)$ since $-P\preceq P\,\mathrm{sign}(B)P\preceq P$. Permutation symmetry makes the expected absolute B scalar separately on constants and their orthogonal complement. The expected loss before the factor three is at most $\|A\|_{\rm op}+rT/(n-1)=O(n)$. Divide by 8n for minimum mean variance. This is a conditional large-n conclusion, not a fit.

For fixed physical area with $a=g^2/\rho=O(1/n)$, chain counting gives $|(LK)_{ij}|\le (1+a/2)^n/2$. Hence $\|L-I\|_F=O(1)$, $\|L\|_{\rm op}=O(1)$ and $\|J\|_F=O(n)$. Expanding $LJL^\top-J$ and using the trace norm bound by products of Frobenius norms gives an $O(n)$ cost. Dressing preserves the leading logarithm times $g^2$. The same perturbation bound holds for the propagated SJ trace. An average with weights of Euclidean norm $O(1/\sqrt n)$ can stay finite in that state.

## The cost of consistency with the observed past

For the stronger requirement of the same preparation on every downward closed suborder, take k incomparable parents of e and q incomparable spectators unrelated to e and to the parents. These fit two ranks by placing the parents consecutively on a decreasing antichain. Let B and d be common root variance and off-diagonal covariance by relabeling and restriction. Positivity for arbitrary antichains gives $d\ge0$. The parent average minus spectator average has variance $(B-d)(1/k+1/q)$ and commutator magnitude 1/2 with e. Thus
$$
V_{ee}(B-d)(1/k+1/q)\ge 1/16,\qquad V_{ee}\ge k/(16B).
$$
Restriction fixes the smaller host as q grows. Lean proves the finite rearrangement and unbounded-q implication. The oscillator field $\sqrt{2B}Q+CP/(2\sqrt{2B})$ costs $B+k/(16B)$, attaining the leading coefficient. This worst-case star bound does not imply a linear typical minimum on random hosts.

Numerically at n=256 in unit area, 32 orders, g=1, propagated SJ mean point variance was 0.83837 ± 0.00069 versus 14.633 ± 0.069 for the past-only B=1/4 oscillators. Uniform detector variance was 0.07757 ± 0.00023 versus 6.179 ± 0.064. For the latter state $N/g^2=[LL^\top+4\rho^2(I-L)(I-L)^\top]/4$ at g=1. Common past fluctuations survive spatial averaging. See [spectral.log](spectral.log).

## Two instruments from interference records

Use free opposite histories with difference $\delta w$, $\delta=1/4$, zero common drive. Their overlap is $\exp[-\delta^2(\|w\|^2+\|C^\top w\|^2)/8]$ for B=1/4. A signed combination of four corners of a null square has signs $+,-,-,+$. For each ordinary event the two-dimensional difference of past indicators factors into the two one-coordinate differences. This cancels the exterior past exactly. Include the eight forced probes in the same strict order. Equal null coordinates are incomparable. Their known contribution plus the diagonal term is a calibrated offset (6,6,12 for the tested arrangements).

For two equal translated squares use weights A, B and A−B. The three inferred counts after subtracting offsets are $N_A,N_B,N_\triangle$. Each individual event contributes zero or one to the squared coefficient. The third counts the symmetric difference. Thus
$$
N_\cap=(N_A+N_B-N_\triangle)/2,\quad
\widehat T=\sqrt{(N_A+N_B)/\rho},\quad
\widehat L=\widehat T-\sqrt{2N_\cap/\rho}.
$$
The duration uses only individual counts. The length requires a distinct joint measurement and the supplied equal-duration alignment. At $0\le L<T$ the intersection area is $(T-L)^2/2$. In the population limit losing three quarters of records halves both readings. Losing half of joint matches alone changes $L/T=1/4$ to $1-3/(4\sqrt2)$ with the duration intact. A supplied metric can generate exactly the same histories. There is no distinguishing statistic here.

With Poisson mean μ the expected visibility is $\exp[-c\,\mathrm{offset}+\mu(e^{-c}-1)]$ at $c=\delta^2/8$. The spin rival instead gives products of $\cos(\delta w_i/2)\cos(\delta(C^\top w)_i/2)$ by sandwiching each Z rotation between equal X rotations in the negative-Y state. Both ensemble formulas were checked. Conditional on a fixed host the simulated ancilla has binary success probability $(1+\mathrm{visibility})/2$. Each setting costs 4,096 fresh identical preparations, coherent control and a phase reference. This assumes the same host is repeatable. No observer was inferred from the order.

Across 2,048 hosts, 45 estimates failed inversion or count feasibility. The plan retained these failures. For T=4,L=2,ρ=16 the direct means were 3.9935 ± 0.0087 and 2.0015 ± 0.0088. The 255 of 256 valid finite estimates gave 3.9972 ± 0.0099 and 2.0349 ± 0.0147, RMSE 0.158 and 0.236. Nonlinear readout and selection can bias the estimate. At T=2,L=1,ρ=4 only 226 of 256 were valid. See [visibility.log](visibility.log) for every count and binary total. Neither absolute time nor a self-maintaining ruler follows from calibrated counts.

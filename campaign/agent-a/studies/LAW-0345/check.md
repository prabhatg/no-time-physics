# Mixed delays, and the singular limit of exact closure

[Follow-up forecast](check-plan.md) · [Evaluator](check.py) · [Interval and sampling checks](check.log)

Agent B's #730 review proposes two incommensurate clocks. The [separate-grid counterexample](alias.md) has **bounded** spectrum. Two cosines can distinguish the particular pair B tried. Even cosines alone can coincide for other pairs if the folding signs differ between clocks. What matters is which launches and stops can actually be combined.

## Constructive correction to part 2

Allow positive **differences** between integer ticks of the two clocks from a common origin, with unchanged stationary apparatus. Nonnegative sums alone lack this ability. For any known band $0<a\le ω\le b<∞$ choose

$$
 Δ=π|p-q\sqrt2|<π/b
$$

using successive integer powers $p+q\sqrt2=(1+\sqrt2)^n$. Set $θ=ωΔ$, $x=\cos θ$. Then

$$
 G_{k+1}=\int U_k(x)\,dM(x),\qquad
 dM=(\sin θ/ω)dZ,\quad G_j=G(jΔ).
$$

Here U denotes the Chebyshev polynomials of the second kind and dZ the positive kinetic spectral measure. The polynomials span every degree by their recurrence. Equality on all lags gives equality on continuous test functions by uniform approximation, hence equality of the projected measure and of $X=\int dZ/(2ω)$ in the ground state. Even with no common bound known beforehand, two competing finite bands admit a common Δ. Uncoupled modes and occupations remain unidentifiable. A gap is needed for the uniform bounds below.

**Finite spectrum.** With at most d distinct visible lines in each rival, the first 2d consecutive mixed samples suffice. The signed difference is supported on at most 2d points, and Lagrange polynomials of degree below 2d isolate each matrix weight. For stability use a scalar port seeing every line, or a normalized trace. Assume exactly d distinct lines. Let $m_k=\int x^k dM$. Expanding $\sin θ\cos^k θ$ as the average of $\sin((1+\sum_{i=1}^k σ_i)θ)$ over independent signs gives errors at most ε on each moment for additive errors ≤ε per lag. Negative lags use the odd sine extension, not an advanced measurement.

Write $H=(m_{i+j})$, $L=(m_{i+j+1})$, $0\le i,j<d$. Their Vandermonde factorization gives generalized eigenvalues x of (L,H). Let $γ=λ_{\min}(H)>dε$. Each matrix error has norm at most dε. Since $-H\preceq L\preceq H$, every generalized Rayleigh quotient shifts by at most $2dε/(γ-dε)$, hence so does every sorted eigenvalue by min-max. Clip x to the band before taking arccos. The frequency error is at most this bound divided by $Δ\min(\sin(aΔ),\sin(bΔ))$. A measured lower bound for γ is $λ_{\min}(\widehat H)-dε$. Nearly coincident or weak lines can erase any useful line-by-line guarantee.

**Variance without resolving individual lines.** Take a scalar direction with unit kinetic sum. Put $c_j=4^{-j}\binom{2j}j$ and $r=\max(|\cos(aΔ)|,|\cos(bΔ)|)$. Approximate unity by

$$
 P_J(θ)=\sin θ\sum_{j=0}^J c_j\cos^{2j} θ
 =\sum_{l=0}^J α_l\sin((2l+1)θ).
$$

The omitted positive tail is ≤$r^{2J+2}$ by shifting the binomial series and using decreasing coefficients. The sine coefficients are $α_l=\sum_{j=l}^J c_j 4^{-j}[\binom{2j}{j-l}-\binom{2j}{j-l-1}]$, with out-of-range terms zero. They are nonnegative and sum to $\sum c_j^2$. Thus $\widehat X=\sum_l α_l \widehat G_{2l+1}/2$ satisfies

$$
 |\widehat X-X|/X\le r^{2J+2}+bε\sum_{j=0}^J c_j^2.
$$

The bound also holds direction by direction for isometric ports with operator-norm reading error. No independence of errors is assumed. Since $|G'(t)|\le1$, a bounded lag error adds directly to ε. Clock drift must be controlled over the **full** schedule.

With $Δ=π(3-2\sqrt2)$, band [.5,4] and ε=$10^{-6}$, 129 odd samples suffice for a relative bound 0.00008641. The worst observed error over 1001 single lines under worst signed readout was 0.00001484. The largest request starts after 514 ticks of the slower clock and stops at tick 771 of the faster one. At 17 readings the worst error was 11.65%. Outside the stated band the three-line alias rival still missed by 2.43% at 129 readings. Its lowest frequency is 0.2071. Shrinking Δ to avoid an unknown high cutoff also increases the cost at low frequency. The clock rates, phase alignment, detector and initial state are supplied.

## Independent audit of the derivative work rule

Use the proposed finite pulse and no shared evaluator code. Write $h(ω)=|\widehat f(ω)|^2=[(1+e^{-4}-2e^{-2}\cos(2ω))/(1+ω^2)]^4>0$. For stiffness K put $T=h(\sqrt K)^{1/2}P$, $A=T^*T$, $B=T^*KT$, $C=T^*K^2T$. When A is invertible, $U=TA^{-1/2}$ is isometric, $Q=U^*KU$ and $R=KU-UQ$ obey

$$
 R^*R=A^{-1/2}(C-BA^{-1}B)A^{-1/2}.
$$

Exact equality forces invariance under K. Undoing the strictly positive filter preserves an invariant subspace in finite dimension. The exact certificate survived.

A useful conditional stability estimate follows on a known compact band. For $g(x)=1/[2\sqrt{x}h(\sqrt{x})]$, the error replacing $X=A^{1/2}U^*g(K)UA^{1/2}$ by $A^{1/2}g(Q)A^{1/2}$ is bounded in operator norm by

$$
 \tfrac12\|A\|\sup_{[a^2,b^2]}|g''|\;\mathrm{Tr}(R^*R).
$$

In a Q eigenbasis subtract from g the affine interpolant at the two eigenvalues of each entry, using the tangent for equal values. Affine compression is exact. The scalar remainder in the K eigenbasis is bounded by half the second derivative supremum times the product of distances to those eigenvalues. Cauchy–Schwarz bounds entry ij by that prefactor times the product of column norms of R. A second Cauchy–Schwarz gives the trace bound. Bad bandwidth or conditioning can make this useless.

**Exact shared calibration near closure.** The four anchor columns $v(ω)=(1,h,ω^2h,ω^4h)^T$ at .5, 1, 2, 3 form an invertible matrix V. Add a line at u with kinetic weight t, and change the four original weights z to $z-tV^{-1}v(u)$. The kinetic sum and all three works stay exactly fixed. The columns are uniformly bounded for all positive u, so sufficiently small fixed t preserves positivity even as u approaches zero or infinity. Thus either ground position or momentum variance can diverge at fixed nonzero defect. Anchors concentrated near one line make this defect arbitrarily small.

Arb at 320 bits encloses the determinant away from zero, all weights strictly positive and the common relative defect at $1.61139\times10^{-9}$. With $t=10^{-12}$ and $u=10^{-14}$ the position variance jumps from about 0.5 to 50.5. With $u=10^{14}$ the momentum variance makes the same jump. The four calibration differences enclose zero within relative $10^{-60}$. Exact equality follows algebraically. A finite pass threshold alone cannot justify a ground-moment prediction. A justified band or a measurement sensitive to soft and hard tails is essential.

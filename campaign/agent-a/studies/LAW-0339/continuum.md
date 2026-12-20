# The scale at which an order leaves an interference signal

[Scaling protocol](scaling-plan.md) · [Patch protocol](patch-plan.md) · [First solver](scaling.py) · [Trials](scaling.dat) · [Scores](scaling.log) · [Follow-up](refine-plan.md) · [Series solver](refine.py) · [Results](refine.log)

The [single-probe analysis](remote.md) supplies a limit in which the signed event operator becomes local on smooth test functions. Can the same parameters preserve measurable matter feedback? This comparison uses a Poisson square, not a gravity-weighted ensemble. Visibility always compares the normalized event history with an isolated register history in the same basis. We use one real scalar throughout unless specified.

Let $r=\rho\epsilon$, $\epsilon=\rho^{-3/4}$ and $\mu=1/(2r)$. The more general sufficient conditions in the fluctuation proof are $r\to\infty$ and $r\sqrt\epsilon\log r\to0$ for a fixed physical mass. The results below apply to this regime. The coefficient running and the null square are external assumptions.

## Small and large experiments lose different information

**One added target.** For at most n independent unsheared root controls the variance V of the displacement is at most $2n\epsilon^2$. For n of order ρ it vanishes. The [work relation](matter.md) implies unit overlap and a vanishing dark probability at fixed species count. This bound requires independent roots. An arbitrary amplified past need not satisfy it.

**The whole square.** Set $D=I-C$, $R=(I+D^TD)/2$, and $T=\|C\|_{HS}^2$. For singular values s of D put $w=s^2$. Since det D=1,

$$
(\det R)^2=\prod_w [1+(w+w^{-1}-2)/4]\ge 1+T/4 .
$$

Indeed $\sum(w-1)=T$ by strict triangularity of C and $\sum(w^{-1}-1)\ge0$ by AM–GM. Dropping phases in the Gaussian overlap gives the classical affinity $\det(R)^{-1/2}\le(1+T/4)^{-1/4}$. Conversely $\log\det R\le T/2$ by the trace bound. These inequalities are checked in every numerical trial. The list product and reciprocal inequalities are proved in Lean.

Partition u into $\lfloor16r\rfloor$ complete vertical strips of width $1/(16r)$ and a remainder. Order the variables by strip. Conditional on earlier values, the law in a strip is a shifted Gaussian. Its affinity with the isolated Gaussian is at most its centered affinity (complete the square). Integrating the latest strip first and repeating bounds the global visibility by the product of the internal strip bounds. No bound on the size of the inverse retarded matrix is needed. Interval counts within each strip depend only on points there.

Each full strip contains a Poisson mean $1/(16\epsilon)$ events. Call the strip good if its count is at most $1/(8\epsilon)$ and each southwest and northeast quarter contains at least $1/(128\epsilon)$ points. Chernoff bounds give probability at least $p=1-2e^{-1/(512\epsilon)}-e^{-1/(48\epsilon)}$. In such a strip every southwest-to-northeast pair is comparable. At sufficiently small ε (ε≤1/8 and μ≤1/2 suffice), its multiplier satisfies $(1-\epsilon)^k\ge7/8$ and the bracket in the rule is at least $1-1/[4(1-\epsilon)]$. Thus each coupling is at least ε/2 and $T_{strip}\ge 1/65536$. Independence gives

$$
\mathbb E |z|\le [1-p(1-(1+1/262144)^{-1/4})]^{\lfloor16r\rfloor}.
$$

This exponential bound is conservative. The [large-density rows](scaling.log) are evaluations of the bound at powers of two. In particular the whole-order dark probability approaches one half. It carries vanishing contrast relative to complete path dephasing. This is a result for a particular pair of alternatives and a particular detector.

At fixed count 512 the running prescription gives mean visibility .43987, far from its eventual limit. At fixed ε=.5 and 128 events the mean visibility is about 6.29e−18. The control ε=1/n gives .97457 at 512 but r stays one, outside the local limit. The [20 trials per size](scaling.dat) record log overlap (real and imaginary), T, log det R, complex overlap, visibility and dark probability. These finite simulations condition on n and do not establish the Poisson theorem by themselves.

## Intermediate patches retain a nontrivial quantum overlap

Restrict both histories to a fresh causal rectangle of area A/r, A fixed and positive, no incoming field from outside. Equivalently compare two otherwise identical nontrivial orders with a common incomparable spectator component. This assumption matters. The experiment does not recover an arbitrary subregion of an entangled exterior. The number N in the patch has mean A/ε. Rescale its null coordinates to the unit square. In the high-density limit the strictly causal operator C becomes the Hilbert–Schmidt integral operator

$$
C_A(x,y)=2A\,1_{y\prec x}\,P(Ah)e^{-Ah},\quad h=(u_x-u_y)(v_x-v_y),\quad P(t)=1-2t+t^2/2.
$$

**Justification.** Conditional on N the points are uniform. Place each sample point on a cell of area 1/N, identifying the matrix with the step kernel N times its entries. Partitions can be chosen so the assigned points approach the cell coordinates in measure. For each finite square grid match points within their grid box up to the empirical surplus, redistributing the vanishing unmatched fraction arbitrarily. Refine the grid sufficiently slowly. Empirical rectangle masses converge uniformly by the same finite-grid argument and boundary strips. Consequently $\epsilon k\to Ah$ in measure, the comparability boundaries have measure zero and $N\epsilon\to A$. The elementary weight envelope of the [remote proof](remote.md) gives bounded kernels along any converging count sequence. This gives Hilbert–Schmidt convergence in probability, also valid with N fixed and ε=A/N. Resolvent convergence here concerns the rescaled finite patch only.

**Determinant identity.** Write $a=-1/2+i/4$, $g=1/2-a^2$, $V=C(I+aC)^{-1}$. The bra is the isolated history. Direct Gaussian integration followed by factorization gives

$$
\begin{aligned}
z^{-2}&=\det[I+a(C+C^T)+C^TC/2]\\
&=\det[(I+aC^T)(I+gV^TV)(I+aC)]\\
&=\det(I+gV^TV).
\end{aligned}
$$

The outer determinants are one. The transpose is bilinear, without complex conjugation. [Lean](Record.lean) checks the sandwich and determinant cancellation under these hypotheses. V is Hilbert–Schmidt in the limit because the Volterra powers of the bounded kernel are bounded by $M^j/((j-1)!)^2$ for j≥1, from two ordered simplex integrals. Thus the inverse series converges. Products of two Hilbert–Schmidt operators converge in trace norm, so the ordinary Fredholm determinant on the last line is continuous. One proof is to expand in exterior powers, whose k-th trace is bounded in modulus by the k-th power of the trace norm divided by k factorial. This factorization removes every linear trace ambiguity at the diagonal.

The finite matrix on the first line has real part at least I/2. The limit determinant on the last line has modulus at least $\sqrt{1+\|C_A\|_{HS}^2/4}$ by the previous bound and is finite. The same reasoning works along the path C→tC for $0\le t\le1$. Uniform convergence on this path follows from resolvent continuity on a compact parameter set, and fixes the square-root branch from z=1. Therefore **for each A>0 the limiting visibility is strictly between zero and one**. This yields a finite, nonzero phase-dependent effect with both ports counted. No free physical conversion from A to a length or duration follows. Rectangles rescaled by $(u,v)\mapsto(8u,v/8)$ have identical order data and area, as checked in code.

## Numerical prediction and failed control

The first midpoint grid excluded points sharing either coordinate cell. At A=4 its final two overlaps differed by only .02359 but the 26-axis estimate missed the μ=0 finite-order mean by .12918, failing the .06 test. It captured only 3.798 of the continuum squared norm 4.935. Keep this failure. The massive finite sequence happens to be closer to the coarse grid.

For the revised solver let J integrate from zero to x on one axis. Then $C_A=\sum_{j\ge1} A(-A)^{j-1}(j+1)!\, J^j\otimes J^j$. This follows by the Taylor series and the two integration kernels. Divide the series by $1+aC_A$ to obtain V. Compute powers in the shifted orthonormal Legendre basis, padding by the truncation degree before compression. Correct the first log term by adding $g[\mathrm{tr}(V^TV)-\mathrm{tr}(V_m^TV_m)]$. The first trace uses the exact integrals of monomial pairs, $[(j+k-1)(j+k)]^{-2}$ after removing factorial denominators. Higher trace terms are approximations. A separate uncorrected Gaussian evaluation with its spurious linear trace removed selects the continuous sign. The first comparison script read the squared norm column as the real part. The final parser uses the actual two complex components.

|A|Estimated z|Dark probability|Gap to 512-event mean, μ=0|Gap with running μ|
|---:|---:|---:|---:|---:|
|.25|.991062 − .006697i|.004469|.000007|.00160|
|1|.890854 − .065310i|.054573|.000444|.02673|
|4|.332994 − .190162i|.333503|.000615|.14731|

These are retrospective estimates, not certified error intervals. The largest determinant change from basis 22 to 26 is .0000362. At basis 26 the series change from degree 38 to 52 in z is below 2e−14. The independent linear-trace-only estimate at A=4 differs by .0245. The running mass at finite N changes the answer appreciably. A larger held-out density and a patch with an interacting exterior are required before extrapolating.

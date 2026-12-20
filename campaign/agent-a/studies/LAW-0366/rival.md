# Can every three tagged trajectories miss a change in stress?

[Independent plan](rivalplan.md) · [Exact enumeration and Arb evaluator](rival.py) · [Results](rival.log) · [Primary design](protocol.md)

**Yes, outside independent motion.** I received the zero-field lazy walk, the selector and the proposed covariance law. I derived the challenge independently of primary code and scores. I read the detailed midpoint protocol after scoring the first parity test. The two-rank cancellation, finite canonical extension and reversible driven implementation are exploratory. The parity idea has precedents in [0007](../LAW-0007/result.md) and [0365](../LAW-0365/port.md). The issue here is whether the ambiguity survives complete low-order tagged paths, exact thermal equilibrium and an unchanged static modulus.

## A competing dynamics

Use N distinguishable conserved walkers on an even periodic ring of L sites, with the uniform distribution on assignments. At each layer select one of the two matchings of adjacent sites with equal prior probabilities. From each site flag each walker with probability 1/2. Flagged walkers go to the midpoint of the matched edge and unflagged walkers to the other incident midpoint. Redistribute the latter independently with equal probabilities on their two possible sites.

For each matched edge with exactly r flagged walkers, encode the starting side of each flag by a sign in x and the final side by a sign in y. Replace fair independent output by

$$
 T_r(x,y)=2^{-r}[1+\kappa_r \prod_i x_i \prod_i y_i],\qquad |\kappa_r|\le1 .
$$

Use independent conditional choices on different edges. Initially only r=4 has nonzero coupling. This symmetric stochastic matrix preserves independent fair signs in equilibrium. Reversing a path through its midpoints has identical weight, since the midpoint allocation costs the same factor $2^{-N}$ in either direction. The chain is reversible and has exactly the same site-count distribution as the reference. The random offset is an extra common bit. One may hold a fixed partition for the uniform and staggered autocorrelations below, at the cost of explicit two-site axes.

Every proper subset of an interacting output vector is independent and fair, even conditional on all starting sites and midpoint choices. Integrate out one unused output sign. Iterating conditional probabilities now shows that **every joint trajectory of up to three distinct tagged walkers at zero field**, including arbitrary multiple returns, has the reference law. The same holds for moments of site counts of degree at most three at arbitrary layers, by expanding in labels. The full multitime occupancy law need not agree. A nonlinear count gate is precisely a way to probe that distinction. The model uses an extra local many-particle interaction, with no change to conserved charge, maximal single-step displacement, equilibrium assignment probabilities, or static work coupling.

## Observable shift

Write $p(k)=\min(1,4/(1+k))$, $S_q=\sum_x e^{iqx}p(K_x)$, and let $C_q$ be its connected lag-one autocovariance divided by L, conjugating the first factor. All shifts here are rival minus reference in gate-squared units. Multiply by $\beta g^2$ for a one-step modulus shift under the same Gibbs coupling.

For even r, fixing the two background counts b,c on an edge, the opposite sign contrast of its gate sum is
$$
 E_{\rm fair}\big[\prod_i x_i\,(p(b+\#x_+)+p(c+\#x_-))\big]
 =2^{-r}[\Delta^r p(b)+\Delta^r p(c)] .
$$
Each of the two gate terms separately gives one summand. Only terms where both ends of the covariance see the same interacting midpoint contribute a change. Taking a gate at only one end leaves an unused parity with zero mean. The change therefore adds linearly in the couplings, including when many edges interact.

At $N/L\to 8$, the flagged total per matched edge tends to Poisson(8). The two background counts at one site at consecutive layers are Poisson(4) variables sharing an independent Poisson component of mean 2 from unflagged walkers staying put. For opposite sites of the matched pair the shared component has mean 0. Let
$$
 F_r(c)=E[\Delta^r p(H+U)\Delta^r p(H+V)],\quad
 H\sim {\rm Pois}(c),\quad U,V\sim {\rm Pois}(4-c)
$$
with independent components. The L/2 edges and the two same-side and two opposite-side terms give
$$
 \delta C_q=\sum_{r\ {\rm even}} \kappa_r D_r(q),\qquad
 D_r(q)=\Pr({\rm Pois}(8)=r) 4^{-r}[F_r(2)+F_r(0)\cos q].
$$
This difference is local at every finite L. It does not require replacing a fixed-total long-range covariance by zero. For every even r≥4, $F_r(2)>0$ because it is the mean square of a conditional difference and $\Delta^r p(k)>0$ for k≥3 by the integral of $4x^k(1-x)^r$ from zero to one. So no finite tagged order suffices without a restriction on interactions.

The reference uniform covariance is .001368557642 in the thermodynamic limit. To check that normalization the code sums the bivariate gate covariances at shared means 4 and twice 2, and subtracts $8(E\Delta p)^2$ for the conserved number. At fixed total, far pairs have shared single-particle probability zero versus $1/L^2$ under independence. Their combined first-order term tends to the stated subtraction and higher orders vanish. At staggered q the subtraction cancels under the spatial sum.

|Zero-field variation|Uniform lag-one shift|Extra test|
|---|---:|---|
|$\kappa_4=1$|$1.068765\times10^{-7}$|Measure four-sign parity on a triggered edge|
|$\kappa_6=1$|$4.552225\times10^{-8}$|All four-walker tests can now pass. Test six signs.|
|$\kappa_4=1/4$, $\kappa_6=-D_4(0)/(4D_6(0))$|Exactly zero|Staggered shift $-5.212652\times10^{-9}$|

For the mixed law $\kappa_6\simeq-.5869464$. It spends one tuning relation to pass the uniform test. The staggered shift is only about eleven parts per million relative to its lag-one reference. This is an identifiability counterexample. No practical resolution is assumed. The conditional parity statistic $\prod_i x_i y_i$ has mean $\kappa_r$ on a triggered edge, zero in the reference. Its measurement needs midpoint tags and a way to count every flagged arrival. For six-body motion use the corresponding six-body test. A fourth-order check alone is insufficient.

## Finite canonical correction and precision

For N=512, L=64 the active probability is $\Pr({\rm Bin}(N,1/L)=r)$. Conditional on a specified active edge with r occupants, the other N−r labels avoid that midpoint. Their individual marginal probability of contributing to a given background site is $b=1/[2(L-1)]$. The same-side joint probability is $c=1/[4(L-1)]$ and the opposite-side value is zero. For $n=N-r$ remaining labels, the bivariate expectation of $f=\Delta^r p$ is
$$
 \sum_{j=0}^n {n\choose j}(c-b^2)^j
  (E\Delta^j f({\rm Bin}(n-j,b)))^2.
$$
Expand the joint single-label generating polynomial as $(1-b+bz)(1-b+bw)+(c-b^2)(z-1)(w-1)$ and take its nth power. The code uses this finite expression in the preceding edge sum. It gives $D_4(0)=1.014149\times10^{-7}$ and the mixed cancellation now requires $\kappa_6\simeq-.5954573$, leaving a staggered shift $-5.571224\times10^{-9}$. A separate tuning for a different ring is a detectable cost.

The script verifies all proper subsets in both gates and the forward differences by exact arithmetic. For the infinite-volume calculation the three Poisson series each keep 64 terms with omitted probability bounded by a geometric series. Multiply total tail probability by $4^r$ to bound absolute error. All numerical intervals use Arb at 192 bits.

## Matching the equilibrium response protocol

Reuse the [palindromic midpoint scheme](protocol.md) with the interacting matching in the middle. Use heat baths for the first and last matching. At the middle update, hold other orientations fixed and write $U(x)$ for the dimensionless energy of the two affected sites under the prescribed strain. A deformation that preserves detailed balance multiplies off-diagonals of $T_r(x,y)$ by $\exp[(U(x)-U(y))/2]$, then adjusts each diagonal for row sum one. For the mixed rival all interacting diagonals are positive at zero field. A sufficiently small field works by continuity uniformly in the background numbers since the gates are bounded and r is only four or six. Use the original conditional Gibbs sampler for other ranks. Conditional detailed balance with the same Gibbs weight follows by multiplication by $e^{-U(x)}$. At zero field the first and last updates simply re-randomize the unflagged orientations independently, giving the transition above. Marginalization over midpoint allocations preserves reversibility. The equilibrium energy and all static derivatives coincide. Differentiating stationarity gives the usual step response from the undeformed covariance, so the shifted lag is a mechanical discriminator as well.

Substeps, random bits, site scale, thermal contact, stress calibration and strain schedule remain supplied. This adversary establishes no additional geometric observable, time standard or gravitational coupling. A fundamental metric yielding the same records remains admissible.

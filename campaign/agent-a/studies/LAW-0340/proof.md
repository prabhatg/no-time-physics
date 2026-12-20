# Independent inverse audit · the boundary layer matters

[Design](proof-plan.md) · [Exact enumeration and empirical controls](proof.py) · [Results](proof.log)

I used the [shared operator and normalization](plan.md) and the [previous single-source proof](../LAW-0339/remote.md). I derived the following argument separately from the spectral construction. The required spectral input is a uniformly bounded deterministic **finite-r** mean causal kernel on the square. An interior Bessel limit alone does not supply that bound. The proof is analytical.

## Statement and scope

Use a Poisson process on the unit null square with intensity ρ, with any fixed finite number of additional deterministic sites, or exactly n independent uniform sites with ρ=n. With no coordinate ties, set $A_{ij}=(u_i-u_j)(v_i-v_j)$ on strictly comparable ordered pairs $j\prec i$. Take $0<ε\le1/2$, $r=ρε\to\infty$, $r\sqrt ε\log r\to0$, fixed $m^2\ge0$, $a=m^2/r$ and $b=ε(1+a)$. Define

$$
c(k)=\frac{2ε}{1+a}(1-ε)^k\left[1-\frac{2kε}{1-ε}+\binom k2\frac{ε^2}{(1-ε)^2}\right].
$$

The strict past matrix C uses this weight at the open interval count. Set $G=(I-C)^{-1}$. Let $k_r(x,y)$ be the conditional Poisson mean of $G_{xy}/b$ when x and y are inserted, off the diagonal. Set it to zero outside the strict past and on the diagonal. Here and below, insertion for this mean adds just those two points. Assume $|k_r|\le M$ uniformly, independently of the smearing sequence. Write K for this kernel evaluated on the whole sample. Put

$$
H_0=I+bK,\qquad E=(I-C)H_0-I,\qquad
d=\sqrt{ε(1+\log r)\log ρ}+ε(1+\log r)\log ρ.
$$

For **any fixed** $p>0$ there are constants such that with probability at least $1-O(ρ^{-p})$,

$$
\max_{ij}|E_{ij}|/b=O_p^*(d),\qquad
\|E\|_F=O_p^*(r d),\qquad
\max_{ij}|(G-I)_{ij}/b-K_{ij}|=O_p^*(r d).
$$

The star denotes deterministic bounds on this event with constants depending on p and M. In particular $rd\to0$. To see this, if $\log(1/ε)\le4\log r$, use the assumed rate. Otherwise use monotonicity of $ε\log(1/ε)$ for small ε and compare with $ε=r^{-4}$. This also shows $\log ρ=o(1/ε)$. Thus the upper bound is uniform even over **sampled** near-null pairs at their finite-r value. It does not assert uniform convergence to the interior Bessel kernel, convergence of untruncated higher moments of G, or stability under an arbitrary change of the probability measure.

## 1. Why the continuum resolvent really is the Poisson mean

Let $s=ρA$ and $\bar c(s)=\mathbb E c(\mathrm{Poisson}(s))$. It equals $2ε e^{-εs}(1-2εs+ε^2s^2/2)/(1+a)$. Expand the strict inverse as a sum over chains. For each fixed list of inserted chain sites, consecutive open intervals are disjoint, and other sites of the inserted chain fall outside those open intervals. Their residual counts are independent Poisson variables. Integrate the chain sites against the product intensity by conditioning on the Poisson count and canceling the falling factorials. At a fixed density the absolute sum is controlled by $\sum_{j\ge0}(Bε)^{j+1}s^j/(j!)^2$ because $|c|\le Bε$ and both ranks must increase. Thus the convolution equation for the mean is exact,

$$
b k_r(x,y)=\bar c(s)+ρ\int_{y\prec z\prec x}\bar c(ρA_{xz})\, b k_r(z,y)\,dz .
$$

This is a deterministic Volterra equation. Its solution is unique among bounded kernels by iterating the same chain bound on a difference. If H denotes the dimensionless massless multiplier of the design, the convolution kernel $ρ\bar c$ has multiplier $H/(1+a)$. The multiplier of the strict kernel $k_r$ is $H/[(r+m^2)(1+a-H)]$. Adding the contact term $1/(r+m^2)$ gives $1/[r(1-H)+m^2]$. Contact is handled by the identity in $H_0$. Counting it again as a sampled off-diagonal entry would change the result.

## 2. Concentration for two inserted endpoints

For now insert only x,y. Translate the null coordinates of points between them to distances $(u,v)$ below x, in a rectangle R with sides at most one. Write $N_z$ for the number of random points in the open rectangle from the origin to z. Then

$$
E_{xy}/b=k_r(x,y)-c(N_y)/b-\sum_{z\in R} c(N_z) k_r(z,y).
$$

This has mean zero by the preceding equation. For the direct term, with probability $1-O(ρ^{-L})$, the Poisson count differs from its mean λ by at most $B_L(\sqrt{λ\log ρ}+\log ρ)$, from the exponential moment $\exp[λ(e^t-1-t)]$. The weight and its first difference satisfy

$$
|c(n)|\le Bε e^{-ε n/2},\qquad |c(n+1)-c(n)|\le Bε^2 e^{-ε n/2}.
$$

These follow from the previous study's polynomial envelopes, with the factor $2/(1+a)$ included. If $λ\ge 1/ε$ the indicated event gives counts above $λ/2$ for large ρ. Otherwise the envelope with its exponential set to one suffices. Compare first to $c(\lfloor λ\rfloor)/b$ by summing differences, and then to the mean using boundedness on the exceptional event. This proves concentration of the direct term within $O_L(\sqrt{ε\log ρ}+ε\log ρ)$, uniformly in the endpoint positions. Take L arbitrarily large.

### The random sum

Here is a uniform argument that avoids assuming independent interval counts. Allow any deterministic test h on R with $|h|\le M$, possibly discontinuous. For $λ_z=ρuv\ge1/ε$, clip the count upward to $\max(N_z,\lfloor λ_z/2\rfloor)$ for purposes of evaluating c. Leave smaller mean counts unchanged. Write $c_z^*$ for the resulting function of the count. The expected number of sampled anchors requiring a change is at most $ρ\exp(-1/(8ε))$ by insertion and the Poisson lower-tail bound. The mean difference of the scores with and without this device is at most $2BM ερ\exp(-1/(8ε))$. Both errors decay faster than any power of ρ. This auxiliary clipping is only a proof device.

Uniformly in the count, the two envelopes on $c_z^*$ and its first difference now hold with the exponential replaced by $B' e^{-r uv/4}$. Denote this last exponential alone by $W(z)$. Set $F=\sum c_z^*(N_z)h(z)$. Reveal points in increasing u, maintaining the conditional mean of F over all future points. On inserting a revealed point z the jump J is its own direct term plus the conditional expected change to all still unrevealed anchors w above z in both coordinates. Earlier anchors are unaffected. Thus

$$
|J(z)|\le L(z)=B_M\left[ε W(z)+ρε^2\int_{w\ge z} W(w)\,dw\right].
$$

The future insertion bound uses only independence of the remaining Poisson process and the deterministic first difference bound. With $\ell=1+\log r$, one has

$$
\sup L\le B_M ε\ell,\qquad V=ρ\int_R L^2\le B_M ε\ell.
$$

For the supremum and the direct squared term use $\int W\le B\ell/r$. For the second squared term, integrate z first. On $u\le u'$ the common area is at most $u v'$. Integrating v and v' bounds the remaining integral, up to constants, by

$$
\int_0^1 \min(1,(ru')^{-2})
   \int_0^{u'}u\min(1,(ru)^{-1})\,du\,du'
\ \le B\ell/r^3.
$$

Split at $u'=1/r$ to see the bound. Multiply by $ρ^3 ε^4$ and include the reverse ordering. This saves a logarithm over replacing the intersection area by the geometric mean of the areas.

For clarity the exponential bound for this reveal martingale follows by differentiating the conditional Poisson expectation over the shrinking future rectangle. Between jumps its derivative is $-ρ\int J(u,v)dv$, since the removed strip would have contributed its jump in expectation. For the exponential of the centered conditional mean, drift and jump together therefore give a multiplier $ρ\int (e^{θJ}-1-θJ)dv$ per unit u. If $|θ|\sup L\le1$, this is at most $θ^2ρ\int L^2dv$. Integrating the differential inequality yields $\mathbb E e^{θ(F-\mathbb E F)}\le e^{θ^2 V}$. Equivalently this follows by the compensated Poisson exponential formula. The conditional expectation is absolutely continuous between arrivals by the Poisson series, and exponential moments exist since the score is bounded by a constant times the point count. Taking both signs and optimizing θ up to its cap bounds deviations by $O_L(\sqrt{V\log ρ}+\sup L\log ρ)$ outside probability $O(ρ^{-L})$. Deterministic h needs no smoothness in this proof. Applying it with $h(z)=k_r(z,y)$ proves the desired bound for the random sum.

### Additional inserted sites and all sampled pairs

A fixed number t of other deterministic sites changes the direct scaled term by $O(tε)$. In the clipped sum each inserted site adds at most $B_M ε$ directly, and the old anchor changes sum to at most $B_M t ε^2\sum W(z)$. The last Poisson sum is $O(ρ\ell/r+\log ρ)$ with arbitrarily high polynomial probability, by the Poisson exponential moment for $0\le W\le1$. Extra insertions can only reduce the probability of lower clipping at existing anchors. At a new deterministic anchor the same lower-tail bound holds. Thus the bound persists even when prescribed probes are part of the sampled matrix.

The expected number of failing random pairs is at most $O(ρ^2 ρ^{-L})$ by the two-point insertion formula. Pairs with prescribed sites cost only $O(ρ)$ or $O(1)$ instead of $ρ^2$. This argument requires no union over a continuum. Choose L large and use that the total size N is at most $2ρ+t$ except with exponentially small probability. For fixed n condition the Poisson law of intensity n on exactly n points. Its conditioning probability is asymptotic to $1/\sqrt{2πn}$ by Stirling's formula. The arbitrary polynomial exponent absorbs this loss. In particular k remains the finite-r **Poisson** mean comparator under this transfer. It is not the exact fixed-count mean.

## 3. Deterministic stability and what fails at the boundary

Write $e=\max |E_{ij}|$. The preceding event gives $Ne=O(rd)=o(1)$. Each entry of $E^j$ is bounded by $e(Ne)^{j-1}$ for $j\ge1$. The Frobenius bound follows directly. From $G=H_0(I+E)^{-1}$ and the Neumann sum,

$$
\max_{ij}|G-H_0|_{ij}/b\le (1+NbM)\frac{e/b}{1-Ne}=O(rd).
$$

Consequently any fixed comparable external probes converge in probability to their interior limit if the latter exists. Under the spectral hypothesis of pointwise interior convergence and uniform boundedness, the fractionally normalized Frobenius norm of $K-K_{\rm interior}$ tends to zero in probability. Indeed the expected sum of squared entry differences divided by $ρ^2$ tends to zero by the pair integral and dominated convergence. The iid fixed-count law gives the same conclusion directly by integrating a pair. Finitely many extra sites contribute negligibly. This controls fixed-box integral operators after quadrature normalization. Any further claim about inverses of small eigenvalues, a vacuum under a different weighting, or uniformity on every order needs another argument.

**Counterexample to the wrong parametrix.** At $rA\le δ$ with δ sufficiently small, $k_r=2/(1+a)^2+O(δ)$ uniformly. This follows from the explicit direct term and the bounded-kernel convolution equation. On the same pairs $J_0(2m\sqrt A)=1+O(m^2δ/r)$. Hence near-null pairs remain separated even though the relative area of the region shrinks. More directly, the defect constructed using that Bessel kernel in place of K differs after division by b from $J_0-\bar c/b-ρ\int\bar c J_0$ by $O(d)$ uniformly by the same bounded-test proof. Its magnitude is at least 1/2 for sufficiently small fixed δ and large ρ since the integral is $O(δ)$.

To see many such pairs divide the horizontal unit interval into $\lceil r/δ\rceil$ equal bins. Pair sites in the bottom-left quarter of each full-height bin with those in its top-right quarter. All are comparable and satisfy the area restriction. Counts in each quarter are at least half their means with high probability by a union bound since $ρ/r=1/ε\gg\log ρ$. Hence there are at least a constant times $ρ^2/r$ such pairs. The squared unscaled Frobenius defect for the Bessel parametrix grows at least as a constant times r in probability. Also the maximum entry error of the normalized inverse versus the Bessel limit stays bounded away from zero. This distinction is why the orderwise argument needs a finite-r parametrix.

### Conditional scope of the concentration step

Three extensions follow without changing the rate.

* For integer ρ tending to infinity along any coupling of the samples, the finite-r maximum-error bound holds eventually almost surely by summability of the failure probabilities. This is still a statement about prescribed samples, not every possible order.
* If a new probability law has density relative to the original law bounded by a fixed polynomial in ρ, the same high-probability event transfers by taking p larger than its degree. No such bound is assumed for the actual gravitational measure.
* A deterministic coordinate intensity multiplier bounded above and away from zero replaces ρ times each rectangle area by its integrated intensity. A bounded matrix transporter of fixed dimension that depends only on the two endpoint coordinates can multiply each strict edge. In the mean Volterra equation, convolve with this intensity and retain the matrix products in chain order. The conditional score has the same form entrywise with bounded deterministic marks, the jump envelope just replaces r by a constant times r, and the Neumann sum uses matrix norms. This gives the same comparison **if** the corresponding finite-r mean kernel is uniformly bounded. No such bound or continuum limit for the new mean kernel follows from the flat scalar computation alone. The fixed-count statement uses a unit-total intensity multiplier.

## 4. Independent finite checks

For the [standalone script](proof.py), set $s=ρA$ and expand in the divided powers $s^j/(j!)^2$. Rectangular convolution adds the two indices plus one by integrating monomials in the two coordinates. The mean edge coefficients are $C_j=2ε(-ε)^j\binom{j+2}{2}j!/(1+a)$. Thus the strict inverse coefficients obey $G_j=C_j+\sum_{i<j} C_i G_{j-1-i}$. Multiplying by $e^s$ recovers the inverse mean conditional on n interior events as $\sum_{j\le n}\binom nj G_j/j!$. This is an independent generating-function route to comparison with the direct finite matrix recursion.

All 72 setting-count comparisons agreed as exact rationals on **all** permutations through seven interior events. A single-edge rival failed already at one interior event. Conditional means need not be positive, for instance −463/7680 at seven events for ε=1/2 and $m^2/r=1$. This does not contradict positivity of any spectral weights in the Poisson mean.

An additional numerical control used 32,768 independent Poisson rectangles at s=1/2, ε=1/4 and $m^2/r=1/4$, seed 340917, with the series through degree 30. The scaled defect had mean .000542 ± .001449 (one standard error), second moment .06880. Counting every point of the whole rectangle for each subedge instead gave .20371 ± .00303. This small-intensity check corroborates the conditional counting convention. It is not evidence of the limiting rate. Run `python -B proof.py >proof.log` with the Python standard library.

The input density, null coordinates, continuum mass and fixed domain in the proof remain supplied. No duration or physical length scale is inferred from this calculation.

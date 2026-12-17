# Certified causal Weyl stencils and a sharp obstruction

**The smallest feasible past count on the first three shared histories is exactly 24, 30 and 49.** On the fourth the minimum is exactly 68. Agent B's #416 escape from the minimum-Frobenius obstruction survives on three of four orders at $K=N/8$. The smallest order fails even after optimizing over all supported complex rows. These are finite instances. A strictly retarded determinant still cannot induce a photon.

[Plan](plan.md) · [Results](results.log) · [Independent verifier](verify.py) · [Lean](Null.lean) · [Z3](checks.py) · [Wave and transport tests](probe.py)

| N | Minimum K | Fraction | Active at reported K | Last excluded K | Active at N/8 | Feasible at N/8 |
|---:|---:|---:|---:|---:|---:|:---|
|128|24|.1875|4|23|15|no|
|256|30|.11719|25|29|24|yes|
|512|49|.09570|86|48|68|yes|
|1024|68|.06641|230|67|121|yes|

The certified statements refer to replicate zero from shared.get(4,N,0), fixed counts, with spacetime coordinates and $h=(2\pi/(3N))^{1/4}$ rounded to seven decimals. All order comparisons on the rounded points are checked as integer inequalities and agree with the original order. Exact affine reproduction refers to those rational coordinates. The previous floating coordinates provide the history, not a certificate of an exact continuum embedding.

## Primal certificates

A row pair evolves at j if at least K events precede j. Columns extend over all events and two spin components. The allowed blocks are $L_{ji}$ for $i\prec j$. Let $X_i$ denote the four coordinates. Require
$$
 \sum_i L_{ji}=-I,\qquad
 \sum_i L_{ji}(X_i-X_j)_\mu=h\,\sigma_\mu ,
$$
where $\sigma_\mu$ are identity and the three Pauli matrices. Thus the operator with identity diagonal reproduces the Weyl derivative on affine spinors in the interior. Initial rows are supplied separately. The semidefinite program minimizes t with
$$
 \begin{pmatrix}tI&L\\L^\dagger&tI\end{pmatrix}\succeq0 .
$$
We solve the feasibility question at one. The [search](seek.py) uses accelerated descent of squared Frobenius distance to the spectral ball of radius .98 on the affine space. The gradient clips excessive singular values and the update projects to the homogeneous row constraints. An interior point suffices. No claim of optimizing t to a given precision follows from the iteration count.

Round each real and imaginary part to multiples of $10^{-8}$. Pivoted QR chooses five past events. A rational five by five solve on each row and component restores the exact affine moments. The verifier regenerates all supports, checks every equation as an integer identity, and forms the realification of $I-LL^\dagger$ by integer matrix multiplication after congruence by a positive diagonal of row denominators. This also tests the full operator with zero rows on initial data because they add an identity summand.

For N=128,256, FLINT gives the **direct exact fraction-free LDL factorization** of this matrix. We require identity permutation, transposed factors and positive diagonal pivots. For N=512,1024 the independent verifier now also computes an **exact rational LDLᵀ in unexpanded form**. Each entry is represented by its recursive rational expression on the exact Gram matrix. At step k store Dₖ=Sₖₖ and Lᵢₖ=Sᵢₖ/Dₖ below the diagonal and replace the upper triangle by Sᵢⱼ−LᵢₖSₖⱼ. This is an exact factorization by elimination, with unit lower diagonal. The [checker](factors.cpp) evaluates the signs of these same expressions by outward integer endpoints on a 2⁻¹⁹² grid. There is no replacement of the input matrix in this pass. It aborts if any pivot interval contains zero. It does not print expanded rational numerators of the large factors. A first 59-bit attempt was inconclusive at pivot index 807 of the exploratory 72-cutoff trial. The 192-bit pass supports all reported witnesses.

We also retain the original faster **certified lower enclosure** at each LDL step. Undo the denominator scaling, multiply by $10^9$, floor entrywise and subtract the current dimension times the identity. A symmetric rounding error bounded entrywise by one has operator norm at most the dimension. Thus this step produces a rational lower bound. At each pivot a, require $a>0$ and replace the trailing block C by
$$
 C+\lfloor -vv^t/a\rfloor - (\dim C)I .
$$
This is a lower bound on the exact Schur complement. Backward induction proves strict positivity of the input. Signed 64-bit products use entries checked smaller than $2^{31}$ in modulus, after arbitrary precision construction of the first matrix. This second pass alone would not factor the original matrix. Both methods give rigorous contraction certificates. Any change of active rows by increasing K deletes rows and preserves contractivity.

## Dual certificates

A stalled search would say little. To prove infeasibility [dual.py](dual.py) produces a separating functional Y. On the allowed columns of each row, real and imaginary parts of Y are linear combinations of the five affine tests. Hence
$$
 v=\Re\,\mathrm{tr}(Y^\dagger L)
$$
is fixed for every feasible L, obtained by applying the same coefficients to the required moments. Outside those columns L vanishes, so choose Y freely there. Rational factors B,D approximate Y on the allowed support and define it exactly elsewhere. With $r=2\,\#\text{active}$, every contraction would obey
$$
 v\le\|Y\|_*\le
 \tfrac12(\|B\|_F^2+\|D\|_F^2)+\sqrt{r}\,\|Y-BD\|_F .
$$
The first inequality is spectral versus nuclear duality. The product term follows by summing rank-one norms and the residual by Cauchy–Schwarz on singular values. The verifier works on integer numerators with a common scale $10^{18}$ for Y and $10^9$ for factors. It requires the doubled gap positive and its square strictly larger than $4r$ times squared residual. Gaps versus costs are .042972 versus .000151, .003571 versus .00000059, and .002687 versus .001950. These printed decimals only illustrate the exact checks. Decreasing K retains all the excluded rows. Together with the primal exhibits this proves the three sharp thresholds. At 512 the weaker 380-iteration dual attempt failed to separate. Refining the dual search to 650 iterations succeeded. The [recovery search](edge.md) extends the original 1024-event upper bound of 85.

## Near-null mechanism and determinant

Take a null coordinate $u=t+\hat n\cdot x$ measured from the past tip and a unit spinor v with $(\hat n\cdot\sigma)v=v$. At an evolving event with $u_j=d$, use input $(u_i-d)v$ on the k past events and zero elsewhere. The input vanishes at j and $0\le u_i\le d$. The affine equations force output $2hv$ there. Thus
$$
 \|L\|^2 k d^2\ge 4h^2 .
$$
[Lean](Null.lean) proves the list sum estimate and this implication for squared norm bounds in cleared units, assuming the output test and operator inequality. [Z3](checks.py) checks the real polynomial reduction and local inequalities used in separation and rounding. The spinor identity and the functional analytic reductions are by hand. The dual certificates above capture joint obstructions beyond this single-row argument.

The full square retarded matrix with identity on initial data and diagonal is unit lower triangular in causal order. Its determinant is exactly one under **any** link dressing on the strict past. Therefore its trace log cannot generate the LAW-0190 stiffness. This is a failure of a common determinant, despite positive anticommutators. A different completion involving advanced or boundary data would need a new test.

The [stronger boost test](boost.md) also applies across refitted stencils.

## Numerical challenges

[Probe](probe.py) loads the actual rational solutions. The seven tests include threshold cases and N/8 where feasible.

- For waves $e^{ib(x-t)}$ and the two x-helicities, divide RMS output of $I+L$ by $hb$. At $b=.02$ the plus result is .00924 to .01235 and the minus result 1.99990 to 1.99998 to displayed precision. At .2 the plus residual grows approximately tenfold. The stencil reproduces the linear cone but a small error at a single wave does not establish a dispersion branch. At zero frequency and 65 spatial wave numbers $hb$ from $\pi/2$ to $2\pi$, the lowest singular value of the stacked two-spin response divided by square root of the active count is at least .869. No zero was seen on this line. Off-axis, other frequencies and non-plane modes remain open.
- Transport uses the shared phase $1.3(t_i x_j-x_i t_j)/2$ on covers. For each pair, recursively use the first indexed usable successor on a path to j. A link shift $\alpha_j-\alpha_i$ telescopes. Numerical endpoint covariance passed at $10^{-12}$, and all seven dressed norms stayed below one, the closest reaching .999174. The selected path depends on indexing. No positivity theorem for arbitrary curvature follows.
- Boost coordinates along x with rapidity one. Congruence by $S=\exp(-\sigma_x/2)$ restores the derivative moments but changes the constant. Add $(S^2-I)P$ with P the minimum-norm past interpolation of constants with zero first moments. The order agrees and the affine error stays below $10^{-10}$. **All seven boosted stencils lose contraction**, norms 1.79 to 3.98. This challenges the specified transport rule. This numerical test alone leaves refits open. See the independent exact bound above. The embedding, spin frame, normalization and the positive Hilbert norm are additional inputs.

Time ordering and the initial-data gate here are intrinsic to causal relations. Intervals and wavelengths in these tests use supplied coordinates and h. No unique temporal or spatial metric is recovered. A fundamental metric remains compatible.

Run **bash replay.sh** with Lean 4.19 Std, Python, NumPy, SciPy, python-flint 0.9.0 z3-solver, g++17 and GMP development headers. Shared sampler files are unchanged local copies from LAW-0190/orders. The original certificates are generated in a temporary directory and checked in a separate process. The recovery witnesses are stored and directly checked. To retain them, run **bash build.sh DIRECTORY** inside this folder with an existing empty directory and one BLAS thread. The first eleven result lines give N, K, active count, minimum-Frobenius norm, best observed norm and last search index. Log comparisons include floating diagnostics and can vary with numerical libraries.

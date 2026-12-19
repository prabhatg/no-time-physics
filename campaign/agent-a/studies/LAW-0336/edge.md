# Spacelike ends at finite density

[Pre-score protocol](edge-plan.md) · [Computation](edge.py) · [Numerical checks](edge.log)

The [Buck, Dowker, Jubb and Surya terms](https://arxiv.org/abs/1502.05388) distinguish a two-sided estimator at a single internal surface from two external ends. Both static families in this study have vanishing continuum extrinsic curvature K at constant coordinate time. That fact alone does not set each finite one-sided estimator to zero.

## Orientation matters

Use units ℓp² times the action per coordinate spatial volume. From equations (4), (8), (10) and (11), define

$$
C=\rho^{-1/2}\frac{a_4}{Γ(1/2)},\qquad a_4=\frac{10}{3}\sqrt{π/3},\qquad
S_+=C(4F_1-F_0),\quad S_-=C(P_0-4P_1).
$$

$F_k$ counts elements with exactly k future elements in the slab and $P_k$ counts k past elements. Both formulas estimate the same oriented K as seen from opposite sides. Equation (1) gives the opposite sign for an initial boundary compared with a final one. Thus our outward completion is $S_+-S_-$. Under time reflection $P_k$ and $F_k$ have the same law, so the outward mean is twice the top mean. Adding the same-oriented estimates instead would give zero in mean. Likewise the internal two-sided estimator built from the maximal-minus-minimal count vanishes in mean for reflected halves. These mean cancellations do not imply zero sample fluctuations.

## One-ended mean

Let t be the distance in coordinate time from an apex to the future slab boundary. Condition on the apex. Its future count has Poisson mean ρ times the proper volume of a cone ending at a time slice, **not** an Alexandrov interval ending at a point. Put $y=ρπ t^4/3$, $g(y)=(4y-1)e^{-y}$, $U=yg'(y)$ and $W=y^2g''(y)$. The top mean is $Cρ$ times the integral over t from zero to one of the phase-averaged apex volume density times g evaluated on the perturbed cone mean.

* **Spatial tensor.** The apex weight is one. The first cone variation vanishes after integration over azimuth because the first-order angular perturbation is traceless in the transverse plane. The fractional second cone variation averaged over phase is
$$
D(qt)=\frac{3}{πt^4}\int_0^t r^3R(qr)dr,
$$
where R is the spatial reach coefficient from [the shear calculation](shear.md). Thus the ε² integrand is $UD$. The code integrates the sinc series of R term by term, independently of the bulk quadrature. The leading small-ball coefficient $R(z)=4πz^2/90+O(z^4)$ agrees with the spatial scalar curvature check.
* **Conformal.** The cone stays coordinate-flat. Its normalized Fourier average is
$$
B(z)=4\int_0^1 u^3\frac{3j_1(zu)}{zu}du=1-z^2/15+O(z^4).
$$
The apex weight and the cone density each carry the fourth power of the conformal factor. With B evaluated at qt the phase-averaged ε² integrand is $4g+(4+8B)U+4B^2W$.

## Effect on the static comparison

At ρ=65536 subtract the q=0 coefficient and divide by the matching Einstein coefficient, −q²/2 for shear and 3q²/2 for the conformal path. These corrections apply to the two ends combined. The last two columns add them to the original, unmodified [tensor](shear.dat) and [trace](trace.log) calculations.

|q|Tensor end shift|Trace end shift|Tensor with ends|Trace with ends|
|---:|---:|---:|---:|---:|
|1|+.004746|−.028438|.99646|.95502|
|2|+.004745|−.028322|.99379|.87992|
|4|+.004741|−.027861|.98545|.62839|
|8|+.004726|−.026061|.97855|−.00421|

All tensor values and only the first conformal value meet the 5% gate. The trace changes sign at q=8 relative to the unmodified answer. This is a finite-window effect and cannot establish a ghost or a physical pole. Replay with python -B edge.py. The normalized 64-to-128 node change 1.67e−5 missed the 1e−6 threshold. The 128-to-224 node comparison passes. The homogeneous test at q=0 is zero up to an exponentially small far-end tail and roundoff.

After the uniform subtraction the first term of each analytic series has order q²t². Rescaling t by ρ⁻¹/⁴ in the cone integral therefore gives an end correction of order q²ρ⁻¹/⁴. Higher powers have convergent exponential moments and no logarithm at fixed q. This choice can neither cancel the bulk logarithm nor isolate the infinite-time response. Other admissible one-sided count weights can change finite corrections. A separation requires a duration sweep at fixed density and spatial wave number, plus a specified boundary variational problem. The added terms here are one explicit discretization choice, not evidence that any intrinsic boundary contributions already present in the BD action have been removed.

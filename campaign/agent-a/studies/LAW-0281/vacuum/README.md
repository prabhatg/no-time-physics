# Uniform shear, supertraces and a finite Newton coefficient

**Independent physical audit.** In the free continuum determinant a Majorana field and two matched real scalars cancel the entire flat volume term. With three different matched mass blocks we can also cancel the divergent inverse Newton terms and leave a positive finite coefficient. Neither result cancels a hypercubic polarization difference.

[Design](design.md) · [Finite-G extension](extra.md) · [Lean](Vacuum.lean) · [Proof dependencies](Vacuum.log) · [Arb and Z3](test.py) · [Results](test.log)

## What was invariant in LAW-0280?

Take the two [parent enclosures](../../LAW-0280/axis.log) in the source normalization of that study, with tr h²=2 per unit wave amplitude. On traceless symmetric tensors in four dimensions the off-diagonal representation has dimension six and the diagonal one dimension three. At zero momentum reflection and permutation symmetry make each block scalar. The O(4) average of that Hessian on the traceless subspace preserves its trace. It follows that

    K_iso = (6 K_X + 3 K_P)/9 = −.2259721
    K_X − K_iso = +.0094506
    K_P − K_iso = −.0189011.

The common part is compatible with a vacuum density. Its magnitude and sign alone cannot identify a fermion vacuum energy. For a linear metric g=I+t h, both frozen polarizations give √det g=√(1−t²)=1−t²/2+O(t⁴), as B observed. For a linear inverse frame e=I+t h the volume factor is 1/det e=1+t²+O(t⁴). For g=exp(t h) it is exactly one. At nonzero tadpole a second derivative depends on the path in field space. The Wilson action also held the scalar Wilson hops fixed. **One invariant volume correction shifts both polarizations equally** along either specified linear path. It cannot remove the 13.09% relative splitting. Stationarity needs a separate first-derivative condition. The earlier all-mass identity uses that particular linear source. It is not equivalent to a continuum supertrace theorem.

At nonzero fixed axis the transverse traceless space is five-dimensional with three off-diagonal and two diagonal polarizations. Its rotational average at order q² is (3 C_X+2 C_P)/5=.01252453. The difference C_P−C_X=.0022182 remains. This projection does not restore the longitudinal Ward identities.

## Continuum determinant challenge

Use smooth 4D Euclidean geometry, no boundary, infinite-volume flat density, free fields, no background gauge strength, common proper-time cutoff u, ℏ=c=1. Count a real scalar as +1 in Str, a Majorana as −2 and a Dirac as −4. See [Frolov, Fursaev and Zelnikov, Eqs. 2.4–2.9](https://arxiv.org/pdf/hep-th/9607104), [Visser](https://arxiv.org/abs/gr-qc/0204062) and [Vassilevich](https://arxiv.org/abs/hep-th/0306138). With z=m² and E₁ the exponential integral define

    J(z,u)=∫_{1/u²}^∞ ds exp(−zs)/s² = u² exp(−z/u²)−z E₁(z/u²)
    V(z,u)=∫_{1/u²}^∞ ds exp(−zs)/s³ = [u⁴ exp(−z/u²)−z J(z,u)]/2
    ρ_vac=−Str V/(32π²).

The three supertraces Str 1, Str z, Str z² cancel quartic, quadratic and logarithmic divergences. They still permit Str[z² ln(z/μ²)]/(64π²). In the [unequal control](design.md), using fixed reference μ in place of the original mass units as the cutoff is taken to infinity, the first three moments vanish exactly but the finite density is −2.07914131×10⁻⁷ μ⁴. The remaining logarithmic moment is scale independent by Str z²=0.

For one Majorana and two real scalars, equality of both moments forces both scalar masses equal to the fermion mass. A Dirac copy needs four real scalars, which could also represent two complex fields. With matched masses Str vanishes for **every** function of z. This removes both uniform volume responses exactly in the covariant continuum at this order. Interactions, unequal boundary conditions, gauge backgrounds and radiative stability are separate questions. Equal masses are imposed.

## What gravity remains?

The curvature trace of a real scalar is (1/6−ξ)R for operator −∇²+ξR, and that of a Dirac field before its statistics sign is −R/3. Matching −R/(16πG) with zero bare Einstein term gives one Dirac block and four equal scalars

    1/G = (6−24ξ) J(z,u)/(12π).

One Majorana block gives half. The flat cancellation is independent of ξ. Here m=Λ/4. The mixed prescription averages both entire determinants at cutoffs Λ/2 and 2Λ, keeping m fixed.

| Scalar ξ | Sharp 1/(GΛ²) | Mixed 1/(GΛ²) |
|---:|---:|---:|
| 0 | .12706233 | .30578370 |
| 1/6 | .04235411 | .10192790 |
| 1/4 | 0 | 0 |
| 1/3 | −.04235411 | −.10192790 |

A negative value fails the positive gravity gate. A zero coefficient gives no inverse kinetic term. In this single paired block, canceling the leading curvature divergence by ξ=1/4 removes all of the Einstein term.

### Three masses, no curvature divergence

Choose three matched Dirac blocks, with z/M²=(1,2,4). Give each block's four scalars ξ=(1/6,3/8,5/24), respectively. Then a=6−24ξ=(2,−3,1), Σa=Σaz=0. These two conditions force trivial weights at one or two distinct masses. At three masses the leading u² and z ln u² pieces cancel, leaving

    1/G = Σ a z ln(z/M²)/(12π) = M² ln 2/(6π) ≈ .0367726000 M².

At u/M=4096 the dimensionless coefficient lies within 4.75×10⁻⁹ of the limit. This simple one-loop example fixes neither the mass unit M nor the weight normalization. Scaling a by a common factor changes G at unchanged masses and vacuum density. Curvature-squared divergences and higher-order stability have not been removed. There is no inference of actual bosonic partners.

## How this differs from the primary hypothesis

The [spectral action](../plan.md) takes a direct trace with prescribed weights and removes its flat volume term. The determinant challenge integrates the heat kernel with the statistics signs, proper-time measure and bosonic partners. Those signs do not arise in the ordinary positive spectral trace. The finite coefficient above belongs to this independent alternative. It cannot establish short-distance stability of the primary model or predict a cosmological constant.

Run `bash replay.sh` using the parent environment. Twelve Lean statements check algebra, signs and nondegeneracy. Z3 runs five exclusions and two witnesses. Arb evaluates the stated inputs and functions at 192 bits. Group averaging, field-theory normalizations and asymptotic expansions are analytic. No experiment was performed.

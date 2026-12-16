# Can a passive receiver conceal two directions?

[Protocol](plan.md) · [Exact formulas and state calculation](check.py) · [Results](check.log)

**Yes, even if two coherent probes agree with the single-direction prediction at one full complex frequency.** A test at a positive real Laplace argument rules out that particular loophole under fixed-vector coupling. A bridge with a derivative coupling can defeat the additional measurement. These examples test the receiver assumptions independently of the fitted metric numbers.

## One receiver, two A ports

Place two A transducers with a common local phase at different separations from an unmoved B. Use the convention exp(−iωt), Laplace variable z=−iω on the boundary. Factor the link at each port into a complex scalar Kᵢ and a fixed real vector bᵢ of B displacement couplings. Assume reciprocity, linearity, an initially quiet receiver, and subtract the complete inverse response of A without B, including its direct mutual field, using the sign that leaves a positive static echo. Eliminating unit-mass B coordinates with positive stiffness S and nonnegative damping D gives

    Eᵢⱼ(z) = Kᵢ(z) Kⱼ(z) bᵢᵀ [z²I+zD+S]⁻¹ bⱼ.

This Schur complement uses transpose, even when the numbers are complex. Simultaneous instrumentation requires its own baseline and a stable receiver. Comparing two separate drives with the *other* port freely responding requires matrix inversion before subtraction. One may measure the cross entry from the two linear responses or polarize the quadratic form with sum and difference drives. An uncalibrated independent phase per port destroys the signed comparison.

If b₂=b₁ then E₁₂/E₁₁=K₂/K₁, with the relative sign retained. Separate echoes yield only the square. Flipping **both** links leaves every linear echo unchanged. Flipping the second direction alone is indistinguishable from flipping the second link. For unknown b₂=λb₁ one recovers λK₂/K₁. Independent identical copies of a receiver match both single readings at all frequencies while giving zero cross echo. Give the reference spare copies at rest to match the mode count. Absence of one echo leaves the closure statistic undefined. A null link gives a zero row and column. The independent-copy case gives a defined zero closure if both diagonals survive.

## Stable exact rival

Use the two susceptibilities

    h(z)=1/(z²+z/4+2),
    g(z)=(z²+1)/[(z²+1+z/4)(z²+1)−1/4].

The second uses masses of one, stiffness diagonals one and off-diagonal 1/2, and damping 1/4 on the first coordinate only. Drive and read the first coordinate. Mechanical energy changes by the input power minus the dissipated velocity squares. The stiffness eigenvalues of the pair are 1/2 and 3/2. No free normal mode can have the first coordinate permanently still, since the off-diagonal spring would then force the second coordinate to be still too. The system decays. At ω=1 the driven coordinate has an exact zero while the second carries the cancellation. Stored energy and transients have not vanished.

Use couplings (1,1,0) and (1,σ,0) to these three coordinates, σ=±1. At every frequency the two diagonal factors are h+g, while the cross factor is h+σg. The reference σ=+1 is a scalar receiver with multiple internal poles. The rival σ=−1 changes only the overlap, retaining the mode count, link functions, damping and identical single responses. It requires two independent patterns of B illumination. An enforced common polarization and direction exclude this rival. The examples are reduced passive loads, with no derivation of a second gravitational pattern in the parent spacetime.

Write C=E₁₂²/(E₁₁E₂₂) where the diagonals are nonzero. All scalar links cancel, including their phases. The reference gives C=1. For the rival we get

| Reading | Absolute discrepancy from 1 | Lower bound with 1% complex errors |
|---|---:|---:|
| Pilot ω=1 | 0 | 0 |
| Held-out ω=1/2 | .641766 | .626437 |
| Real z=1 | .956192 | .954395 |
| Pilot with extra damping .001 on second mass | .016442 | 0 |

If each measured entry has relative complex error at most e, then the change in C is bounded by |C| (4e+2e²)/(1−e)² by the triangle inequality. At e=.01 the reference stays within .042. This is a conditional error budget after subtraction. No finite acquisition time, receiver noise floor or link attenuation is inferred from these numbers. In particular the extra damper spoils exact equality but does not separate the pilot under this budget.

## A stronger positive-axis test

At any real z>0 the matrix W=[z²I+zD+S]⁻¹ is positive definite. After removal of nonzero scalar links the echo is the Gram matrix of the b vectors in the W inner product. Equality C=1 is equivalent to

    (b₂−λb₁)ᵀ W (b₂−λb₁)=0,
    λ=(b₁ᵀW b₂)/(b₁ᵀW b₁).

Hence b₂=λb₁ at the level of the original physical coordinates. Under fixed real coupling vectors that relation then persists across the spectrum. With finite errors the squared residual divided by b₂ᵀW b₂ is 1−C for exact positive-axis data. Applying the test near a weakly visible direction gives only a weighted bound. Converting it to a Euclidean angle requires conditioning information.

The positive-axis test can use an exponentially weighted causal impulse record. The truncation control here is for the isolated, de-embedded receiver. A unit impulse through bⱼ gives velocity norm at most √2 at all later times by passivity. Thus a single output displacement is bounded by 2t. At z=1 omitting t>T costs at most 2(T+1) exp(−T). At T=12 the bound is .00015975, and a matrix exponential gives maximum omitted magnitude .000001237. **T=1 failed** with error .336752. Real gravitational delays, finite pulses, imperfect deconvolution and loss need separate bounds on the full measured response. Both the impulse preparation and the exponential weights consume local timing information. Distances enter the K functions externally. Identical-record fundamental metrics survive.

## Challenge to the stronger test

Change the connection to the hidden pair to (z−1)/8 and the direct h connection to 1/8. In this lumped control the A coordinates have unit mass, stiffness 2 and damping 1. Off-diagonal spring and damping entries generate the two couplings. The code checks positive stiffness and nonnegative damping by principal minors for both signs. The echo has diagonal [h+(z−1)²g]/64 and cross [h+σ(z−1)²g]/64. The two signs still match every diagonal and both full pilot matrices at ω=1 and z=1. At z=2 the cross entries multiplied by 64 are 478/1417 and −42/1417. This comparison changes the calibration family relative to the first experiment. Within the new family both signs share all calibration data. It adds a direct mechanical connection with dissipation and gives no causal long-range gravitational realization. It shows why passivity alone is insufficient. A meter at the hidden displacement or independent constraints on the coupling direction would test this extension.

The six small real-algebra Z3 queries cover sign, zero cross, two-dimensional Gram equality, opposite positive components, scalar ratio and bridge zero. They give three satisfiable and three unsatisfiable cases. The frequency and matrix identities use exact SymPy rationals. SciPy independently solves the first-order state equations and checks truncation. No gravity hardware, environmental bath fluctuations or absolute scales were fitted.

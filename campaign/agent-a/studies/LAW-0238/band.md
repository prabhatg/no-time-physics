# Finite angular modes with a radial confinement cost

[Design](plan.md) · [Additional tests](extra.md) · [Arb calculation](band.py) · [Log](band.log) · [Mobile fluid](fluid/README.md) · [Interaction scales](cutoff/README.md)

**Result.** In a specific confined weak-limit problem, there is an imaginary frequency between ℓ/2 and 2ℓ in inverse stellar light-crossing units for each integer 200000≤ℓ≤1000000. The proof retains the full flat Einstein exchange at imaginary frequency. It uses imposed scalar boundary conditions. The separate fluid calculation retains matter feedback locally. No complete evolving stellar eigenmode follows by combining these tests.

## Define the boundary problem precisely

Use the [modified equilibrium and kernel](fluid/kernel.py) derived from the [parent shell](../LAW-0237/exterior/README.md). Fix stellar radius to one, visible x=R_L/Rstar, h=100(x−.99). Confine the two relative scalar amplitudes to .69<h<.71. The common hub radius is u=b_L(x)x. Test χ_i(u)Y_ℓm with χ_i in H¹₀ of this annulus and normalized angular harmonic. Extend the scalar amplitudes by zero outside, and solve the tensor fields in each entire flat space with decay at infinity, first at real Euclidean frequency σ>0. This continues to the growing Lorentzian sign. The tensor sources include any distributional boundary contribution of the extension. The scalar variation vanishes on the imposed walls. The walls constrain the displacement and could exert a force.

At leading decoupling order the direct terms in the action are obtained by twice integrating the Hessian minors by parts, including the second variation of the inverse map. The derivatives of the complementary minors cancel by antisymmetry. At each point evaluate them in the local orthonormal radial frame. With map eigenvalues g=(a,ζ,b,b) and volume D=aζb², the coefficient for derivative j on each leaf is g_j²/D times the direct leaf term, plus the hub direct and dual terms in the parent. The code independently sums the direct permutations and reuses the profile, inverse correction and metric derivatives. Curved background Hessians are retained at this order. Matter perturbations and higher orders in the metric potentials are absent from this boundary problem.

## Bounding the nonlocal tensor term

Let C_ij be 1+A(l_k+l_n)+B l_k l_n on the complementary pair, with l=g−1 or the corresponding inverse perturbation. For each independent tensor the linear source J of a variation φ is the divergence of a flux. In a locally diagonal Cartesian basis the diagonal source ii has flux components C_ij ∂_jφ along j≠i, and the off-diagonal source ij has −C_ij ∂_iφ along j. One takes divergence in the fixed Cartesian frame, including the rotating basis. This follows from differentiating the antisymmetrized Newton tensors of a Hessian. Each coefficient differentiated in a contracted slot cancels by commuting derivatives. The source is transverse. Start with smooth compactly supported tests and extend by continuity.

For Euclidean four-momentum Q the exchange is the integral of J*·(J−I tr J/2)/(2Q²). Trace reversal has operator norm one in four dimensions. Since J is a divergence, Parseval and Cauchy bound the absolute integral by half the squared flux norm. Each component of ∂φ occurs three times in the diagonal flux and three times in the off-diagonal flux. Thus the exchange is bounded by the integral of 3 max|C_ij|² |∂φ|². This argument includes radial variation and requires no local plane-wave replacement. On the hub the two sources add before squaring, so charge each link at most twice this bound times p/(1−2p).

The right leaf needs a sharper **upper** bound. At C_ij=1 the exact exchange is −3/4 times the derivative norm squared, since the flat source is (Q²I−QQᵀ)φ up to sign. Its norm after dividing by |Q| is √3 times the derivative norm. With the uniform error δ=.031 enclosing |C_ij−1| over the whole layer, the error source has norm at most √6 δ times that norm. Thus use −3/4+√18 δ+3δ² on R. A global constant avoids a pointwise estimate of a product of two Fourier norms. The bound on L and on the hub uses pointwise weights inside the separate flux integrals.

## Endpoint argument

[Arb](band.log) with 100 and 200 boxes verifies .987<u<.989 and du/dx>.99. It gives the following conservative coefficients bounding the **whole integrated form**, including exchange. Time multiplies σ², radius multiplies |∂_u|², angle multiplies ℓ(ℓ+1)/u². The two-sided bounds use different estimates.

| Site and direction | Time | Radial | Angular |
|---|---:|---:|---:|
| L lower bound | −210 | −530 | +60 |
| L upper bound | −140 | −450 | +110 |
| R upper bound | −.4 | −.4 | −.4 |

At σ=ℓ/2 set χ_R=0 and χ_L=sin(π(u−u_min)/w)/u, w the hub interval width. In measure u²du the radial cost per unit norm is exactly π²/w² by integration by parts. Since w>.000198 this is below 2.60×10⁸. The lower bound divided by ℓ² is

    60 − 210/4 − 530 × 2.60×10⁸ / ℓ².

This exceeds 4 throughout the stated band. At ℓ=10000 and 100000 it is inconclusive. At σ=2ℓ the visible upper bound is below −400ℓ² times its norm squared even dropping radial cost, since ℓ(ℓ+1)/u²≤1.03ℓ². R is strictly negative too. [Lean](Surface.lean) checks the reduced arithmetic. Even a perturbation of absolute form size ≤.1 times the sum of the three derivative norms squared would preserve the endpoint signs and radial coercivity. No such complete error estimate for finite-mass gravity is assumed.

At fixed ℓ the upper bound is C times the L² norm squared minus a positive multiple of the radial derivative norm squared uniformly in the σ interval. The form is symmetric and continuous on H¹₀. Its negative after adding a sufficiently large positive L² term is coercive. Compact embedding therefore gives a largest eigenvalue attained at fixed unit L² norm. The Fourier multipliers and the differential sources vary continuously in form norm away from σ=0. The maximizing tests are uniformly bounded in H¹ by the upper estimate and a fixed lower trial. Hence the top eigenvalue is continuous and crosses zero. This is an analytical argument outside the proof kernel.

At a zero mode the upper estimate bounds the weighted radial costs by 450‖χ_L′‖²+.4‖χ_R′‖²≤113.3ℓ²‖χ_L‖². It gives no hard momentum ceiling. Ideal walls can generate high-frequency tails. The [interaction calculation](cutoff/README.md) finds a nonzero cubic even at vanishing angular stiffness. The [local mobile-source test](fluid/README.md) checks the Jeans, pressure and shift effects, with an explicit caveat about finite gravitational constraints. A physically controlled band in the freely matched star needs all these effects in one operator and ultraviolet error bounds. The confined result makes that remaining distinction testable.

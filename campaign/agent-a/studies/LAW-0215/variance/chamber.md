# Two locally identifiable shells and their normalizations

**Analytical follow-up prompted by the parent after the Palm challenge.** The parent proposed using integral reflections and three-point chain intervals in place of the infinite-order reconstruction for the two shells. Both tests work. The normalizations below are in the unit-covolume lattice, one future sheet, with Lebesgue coordinate measure and the (+−−−) sign convention. The past sheet gives identical coefficients. These calculations assume a single randomly shifted Lorentz image of the integer lattice.

## Chamber reduction and the local test

Use the group Γ of integer Lorentz isometries preserving time orientation, including spatial reflections. Enlarging the proper group this way just identifies equivalent lattice descriptions. Sort the spatial coordinates of a future causal integer vector as x≥y≥z≥0 by signed permutations. If t<x+y+z, reflect in the vector a=(1,1,1,1) of norm −2. This sends v to v+(v·a)a and lowers t to 2t−x−y−z>0 by x+y+z≤√3 t. Repeat until t≥x+y+z. The resulting vector is the sum of x,y,z future null axis steps and t−x−y−z time steps.

Thus a causal cover must reduce to a single step. Each step is a cover since its time coordinate is one. Conversely every unit timelike vector is a cover, since two nonzero causal integer vectors at least one timelike give a sum of norm squared greater than one, and two nulls have an even squared sum. Every primitive future null vector is a cover by collinearity. Consequently these are exactly two transitive Γ-orbits. The stabilizer of the unit time step is the 48-element signed permutation group.

A cover is null iff it occurs in a three-point interval that is a chain. A null step v extends to the three-point chain from zero to 2v. For any three-point chain, exchanging its two consecutive displacements gives an intermediate event again. Uniqueness forces the displacements to coincide. But 2e₀ also splits into two null steps, so the repeated unit timelike case is impossible. To classify an incoming cover at o, test for an extension farther into the past with endpoint o. A **positive finite witness for the other branch** avoids the need to check infinitely many failed extensions. A timelike cover ending at o is the central step into o in an interval with exactly seven intermediate points, pairwise incomparable. In the frame of that cover take the interval from o−2e₀ to o. The seven possibilities on its middle slice are one time step and six null axis steps. Conversely a height-two interval of this cardinality must have displacement 2e₀ up to Γ. Reduction to the chamber gives a chain of t steps, so t≤2. For t=2 the other chamber possibilities with spatial part (1,0,0), (1,1,0), (2,0,0) have only 2, 2, 1 intermediate points respectively by enumerating the unit spatial ball at time one. Therefore any such seven-middle interval has exactly one timelike incoming step. Certify the six *other* incoming steps as null using three-point extensions, reaching outside this interval where necessary. This certifies the remaining one as timelike. See [integer enumeration](witness.py).

These tests classify each given cover with finite witnesses if past events can be enumerated and full finite intervals read. A finite cut can erase the witnesses and there is no uniform search radius or claim to know all incoming edges at finite cost. The rest of the order reconstruction in [the challenge](README.md) is unnecessary for assigning common weights to the two shells.

## Fundamental volume

Let u denote a future unit timelike observer in lattice coordinates. The invariant hyperbolic volume element is dV=d³u/u⁰. Take

    D = {u₁≥u₂≥u₃≥0, u₁+u₂+u₃≤u⁰, u⁰=√(1+|u_space|²)}.
    V = ∫_D d³u/u⁰.

This is an explicit positive convergent integral. For u₁≥1 the inequality 2u₁(u₂+u₃)+2u₂u₃≤1 bounds the transverse area by 1/(8u₁²). The remaining region is bounded.

D is a fundamental region up to boundaries. Indeed, for any u choose the future integer unit vector v minimizing u·v. The minimum exists since u·v≥(u⁰−|u_space|)v⁰. Transform v to e₀ by chamber reduction, then sort u. Comparison to (2,1,1,1) gives the chamber inequality. Conversely each other future integer unit vector v has max |vᵢ|≤v⁰−1, so in the interior u·v>u⁰. Uniqueness of the nearest vector and the ordering removes all further identifications there. The quotient measure projected to the observer is dV/V within D, with the remaining compact spatial rotations and reflections averaged with probability one.

## Unfolding the two orbits

For either shell apply a nonnegative compactly supported test f to the observed time coordinate. The expected sum of f(u·v) over all vectors v in an orbit is the integral of f(u·v₀) over the stabilizer quotient of the hyperboloid divided by V. This follows by tiling that quotient with the images of D indexed by the orbit and changing variables termwise. No convergence interchange for signed terms is needed. The random translation does not bias a typical site because each orientation has intensity one. Rotation symmetry supplies the uniform angular factor.

For v₀=e₀, the unfolded volume is 1/48 of the hyperbolic volume. After setting t=u⁰, radial integration gives 4π√(t²−1)dt/(48V). The measure 1_{t>0} δ(t²−|x|²−1)dt d³x has radial marginal 2π√(t²−1)dt. Thus the multiplier is

    C₁ = 1/(24V).

For v₀=(1,1,0,0), use r=u⁰−u₁>0, w=(u₂,u₃) and z=w/r. Then u⁰+u₁=1/r+r|z|². The volume is d²w dr/r=r d²z dr by the Jacobian at fixed w. Every isometry fixing v₀ fixes r and acts by w↦Aw+rb with A orthogonal. Indeed linearity and fixing v₀ eliminate dependence of w′ on u⁰+u₁, and the induced transverse metric is Euclidean. Preservation of the form r(u⁰+u₁)−|w|² then adds 2b·Aw+r|b|² to u⁰+u₁. For integer lattice preservation, evaluating on the time and transverse unit vectors requires b integral, |b|² even and A a signed permutation. Conversely these conditions preserve the lattice and so do their inverses. Hence z transforms by signed permutations of order eight and by a translation lattice of index two. Its quotient has area 2/8=1/4. The resulting time marginal r dr/(4V) divided by 2πr dr for the future null delta gives

    C₀ = 1/(8πV),    C₀/C₁ = 3/π.

A common dilation by length ℓ scales the two displacement measures to C₀ℓ⁻² δ(t²−|x|²) and C₁ℓ⁻² δ(t²−|x|²−ℓ²), on the positive sheet. Dilation changes site intensity separately by ℓ⁻⁴. Sampling an event instead of a realization biases any random dilation by that latter factor. These are displacement means at a site. They do not include a second factor of the site intensity.

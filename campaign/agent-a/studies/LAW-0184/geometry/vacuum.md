# Vacuum normalization, the square insertion and counts

## Same charged histories

[Insertion program](insertion.py) uses every field, its log Pfaffian and the sign flip at the charge-conjugating seam of [the mobile study](../mobile/). Keep normalized Haar measure, one Wilson carrier coupled to U², and b=1+[cosh(8 asinh(x/2))−1]/4. The earlier [periodic box](../../LAW-0183/scan/README.md) used a different coefficient and unit link convention. At fixed flux define

$$
S_f=\log[2(b-\cos\phi_f)],\qquad
y=x^2,\quad r=y+2,\quad D_f=\partial_y S_f=\frac{r(r^2-2)}{2(b-\cos\phi_f)} .
$$

Under y→y+ηR, the local shift in the coefficient of −R/2 is −12η⟨D⟩ per cell with six faces. This is a possible extension of the **parameter** y into curved space, including the factor 1/4 in the derivative of b. A different derivative with respect to the actual ring mass would define a different continuation. Setting η=0 or adding a pure curvature term is invisible in the flat charge data. Neither Newton's constant nor the metric action is derived.

Raise y by 10⁻⁵ uniformly or on either half of the x sites. Average the prescribed increment at the four vertices of each face. Also use a signed pattern ±10⁻⁵ times g=(1,1,−1,−1) in x. With N=1+εg a chain-clock lapse, the linearized scalar curvature under the nearest-neighbor Laplacian is −2ΔN=4εg. Thus 4ηε=±10⁻⁵ reproduces the signed insertion. This tests only the explicit R term at fixed kinetic, volume and measure conventions. No actual lattice metric is evolved. In particular this is a short-wavelength source. The continuum long-wave analysis in the [clock comparison](README.md) uses orthogonal static probes for each time choice. The finite C* box is not reinterpreted as a thermal trace about the diagonal.

At fixed links reweight by exp(−ΔS) relative to the same positive sea weights. Write F for the change in minus log Z of the entire box. The excess is (F_left+F_right−F_full)/2. The even shift is (F₊+F₋)/2. The [full table](insertion.log) includes both signs, D(0)/⟨D⟩, importance overlap and errors. Values below use only the first smooth and hot sequences per mass for display. Two more smooth sequences at each mass are retained separately in the log.

| x, start | ⟨D⟩ | F full | Excess | F₊ | F₋ | Even |
|---|---:|---:|---:|---:|---:|---:|
| .10652 smooth | 66.915 ± .085 | 2.05479 | .000051 | −.00227 | .00102 | −.000625 |
| .10652 hot | 65.187 ± .073 | 2.00172 | .000050 | −.00020 | −.00103 | −.000615 |
| .0668 smooth | 168.85 ± .22 | 5.18153 | .000272 | −.00355 | −.00556 | −.004554 |
| .0668 hot | 163.76 ± .17 | 5.02511 | .000419 | −.00187 | −.00608 | −.003977 |

The smooth range in D is 66.915–67.037 or 168.85–169.30. The quoted errors take the larger delete-block spread at lengths 4 and 8 within each 48-row stream. Importance ESS exceeds 47 in each. The hot and smooth starts are nevertheless incompatible with such small errors. These are conditional comparisons. The individual sign signals are noisy. Negative even shifts here also follow from concavity of each S_f in y over the interval and the additional negative variance in the log partition derivative. That sign alone cannot validate a gravity coupling. The excess includes interface smoothing and correlations, without the mechanical energy of domain walls.

[Retained rows](compact.dat) give stream, log Pfaffian, mean D, then action differences for full, left, right, positive pattern and negative pattern. The fields are unchanged by these virtual probes. The changed normalized expectations include their induced reweighting.

## Absolute partition bounds

Adapt the [earlier determinant argument](../../LAW-0183/gravity/README.md) to the C* doublet. With d=4.1 the Hermitian part of the doubled operator is positive, bounded below by .1. γ₅ hermiticity pairs nonreal eigenvalues, and the continuous Pfaffian branch is chosen positive at zero links. Its logarithm is half the doubled determinant logarithm. For unitary transport including the seam the row norm squared is d²+4, giving the upper log bound 2 log(d²+4) per site. For the lower bound factor out the Hermitian part and use that I plus an anti-Hermitian matrix has singular values ≥1. Bipartite parity pairs the Hermitian hopping eigenvalues ±λ. They satisfy |λ|≤4 and mean square 2 by the two-hop trace. The chord bound on log(1−λ²/d²) yields log Pfaffian per site ≥4g with g=log d + log(1−16/d²)/16.

Put A=acosh b, h=log[2(b−1)], c=log(2 sinh A). The square weight has Fourier coefficients exp(−c−A|j|). The C* seam changes signs of transported angles and leaves the coefficient magnitudes intact. Bounding spatial weights by exp(−h) and integrating temporal stacks of spatial links at fixed time links leaves a winding integer per stack. Its absolute sum is exp(−Tc)coth(TA/2) at T=8. In the opposite direction, retain independent integer fluxes around disjoint spatial checkerboard cubes after bounding the Pfaffian below. Every such flux has six faces. The signed seam closure and disjoint packing are checked in [volume.py](volume.py). The other surviving Haar terms have nonnegative weights. Thus the finite free energy f=−log Z/(4³T) satisfies

$$
3(c+h)-2\log(d^2+4)+3\log\tanh(TA/2)/T
\le f\le 6c-4g+\tfrac12\log\tanh(3A).
$$

[Arb results](volume.log) give outward intervals [−17.964,−10.211] at .10652 and [−22.344,−13.256] at .0668. The free energy difference when converting .10652 to .0668 lies in [−5.652,−.0417] per converted cell by bounding the six determinant ratios pointwise at cos φ=±1. The same result applies per six fully converted faces in a subregion with a fixed sea action. These absolute bounds include all sectors in the stated measure. A different vacuum normalization or explicit wall term changes them.

## Does the clock choice change the vacuum?

For a common four-volume the Euclidean action density is unchanged by slicing. A chain step has slice covolume and normal step both one. Body slices have primitive differences eᵢ−e₀ for i=1,2,3 with Gram determinant 4. Their spatial covolume is 2 and the step between consecutive layers is 1/2. A full translation by (1,1,1,1) advances four layers, with four times the primitive cell volume. Counting that as one ordinary cell would give a spurious factor of four. This calculation does not assert equality of finite thermal traces with differently oriented seams.

A shift Δρ multiplying volume contributes Δρ times the cell count in either slicing. A fixed-volume normalized record is invariant. Coupling it to √g gives a lapse derivative Δρ per spatial volume and Lorentzian stress −Δρ g in either frame. For an Einstein continuation Λ shifts by Δρ/B. In the b-deformed quadratic model a zero-mode field equation requires additional nonlinear input. The finite free energy density is not itself a measurement of cosmological stress. One common integration constant cannot remove a pressure difference between regions. Their interface stress must enter a conserved total source.

## Sprinkling does not fix the amplitude

At prescribed physical volume V, a Poisson count has mean ν=V/v₀ and variance ν, v₀ the fundamental volume. Relative RMS volume error is 1/√ν. For a homogeneous action a per event divided by the **counted** volume Nv₀, the inferred density a/v₀ has zero variance conditional on N>0. At fixed external denominator V it instead fluctuates by |a|/(v₀√ν). A term ΔρV independent of the random count has no such sampling fluctuation at fixed V.

For a distinct model with independent mean-zero action increments, variance σ² per event, and Λ=S/(BV), the RMS is σ/(B√(Vv₀)). With counted denominator instead, the RMS is σ√E[1/N | N>0]/(Bv₀). At ν=512 the numerical factor is .0442375 versus .0441942 for fixed V. [Numerical sums](volume.log) compare four volumes. Independent increments, coefficient σ and the conversion to Λ are additional inputs, motivated by the [fluctuating cosmological term literature](https://arxiv.org/abs/astro-ph/0209274). The order alone has not predicted nonzero Λ noise. Correlations or a covariant energy-exchange law would be needed before interpreting these estimates as time-varying stress. Duration is a choice of slicing or records. Volume and lengths here require an assumed cell scale or sprinkling density. A fundamental metric with the same records is still consistent.

# An independent cost of the neutral splitting

The [doublet analysis](doublet/README.md) gives the neutral splitting and abundance. Can a local portal adjustment absorb what this adds to the common scalar action? There is a useful comparison in which two arbitrary local matching parameters drop out.

## A three-background test

Use z=|Φ|²/f² and t=H†H. For this extension the unmixed doublet and singlet masses are m√z and N√z. Both Yukawas are allowed. Write T=|y₁|²+|y₂|² and p=Re(y₁y₂) in a convention with positive m,N and the relative phase in the Yukawas. The opposite windings of the two masses make p invariant under the continuous phase symmetry. The [neutral one-loop convention](../LAW-0266/dark/README.md) sums the squared Takagi masses xᵢ

    V₁ = − Σ xᵢ² [ln(xᵢ/μ²)−3/2]/(32π²).

The mass matrix is homogeneous, so xᵢ(z,t)=z xᵢ(1,t/z). Direct expansion of tr[(M†M)²] gives ∂ₜΣ xᵢ² at zero Higgs background equal to 4z[T(m²+N²)+2mNp]. Therefore the coefficient of t including arbitrary constant and linear-in-z local matching is

    C(z) = c₀ + c₁ z − B z ln z,
    B = [T(m²+N²)+2mNp]/(8π²).

Use the continuous z=0 limit. With only these counterterms the midpoint contrast is independent of μ and of both matches

    C(1/2)−[C(0)+C(1)]/2 = B ln(2)/2.

Take the aligned couplings of the trial, y₁=y₂ real, p=T/2. At t=v²/2 the light mass is m−δ, where T=δ(N−m+δ)/t exactly. A gap measurement and the unmixed masses now determine the contrast. [Arb](portal.log) gives **266.124 GeV²** for the 2.47178 MeV example. Even a 200 keV aligned gap would cost 21.533 GeV² at this N. These sizes exceed the inherited .09891176 GeV² endpoint scale from LAW-0266. The old scale is a comparison, not a measured upper limit on this new contrast. Requiring the contrast no larger than that scale as a sensitivity test with a 200 keV aligned gap would require N below about 1.680 TeV. That gap is itself insufficient for some of the fast recoil tails.

## Can a phase hide it?

Since 2p≥−T, B≥T(m²+N²−mN)/(8π²). Moreover, assume both light masses lie within .01 GeV of m. Hermitian dilation of the symmetric mass matrix gives a light block with eigenvalues ±m, a heavy block ±N and an off-diagonal mixing block of norm √(Tt). For a positive light eigenvalue λ, eliminating the heavy block shifts the light block by an operator of norm ≤Tt/(N−λ). The distance of λ to the original light spectrum is bounded by that norm, by applying the unperturbed resolvent to the light vector. Thus δ≤2Tt/(N−m−.01). Even optimizing phases, a 200 keV gap at the trial masses implies a contrast ≥8.465 GeV². The [Z3 checks](tests.py) cover the scalar reduction after the spectral bound. The matrix argument is analytical.

## Limits of this test

Pairing only the diagonal masses at H=0 can cancel the vacuum term z² ln z while leaving this mixed response intact. Equal scalar partners of the entire Higgs-dependent mass matrix would cancel the displayed fermion contribution, and require a decay and stability construction. A z²t operator or another threshold could also change the contrast. The calculation does not exclude these possibilities, establish radiative protection or provide a new vacuum fit. Its point is to expose an additional, independently checkable consequence of the proposed dark-sector repair.

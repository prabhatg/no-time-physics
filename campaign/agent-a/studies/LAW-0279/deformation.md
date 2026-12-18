# Breaking the pairing with a local circuit

[Static design](extension.md) · [Dynamic follow-up](temporal.md) · [Bloch calculation](loop.py) · [Static results](loop.log) · [Time response](timekernel.py) · [Dynamic results](timekernel.log) · [Direct box](box.log) · [Ratios](table.log)

## A deformation with no bare Maxwell term

For scalar parallel shifts Tⱼ in the given links define Bⱼ± with Tⱼ or Tⱼ† in its upper off-diagonal block and its adjoint below. Each B squares to I. On the left of the original step put in x,y,z product order

    Rⱼ=exp(−iεBⱼ+) exp(−iεBⱼ−) exp(2iετx).

This remains unitary, finite range and endpoint covariant on a spatial slice. The temporal link is applied last. At zero momentum without fields Rⱼ=I, so the rest gap is unchanged. To first order at zero field Rⱼ=I+2iε(1−cos kⱼ)τx+O(ε²). In general it breaks the grading symmetry. The additional gates and ε are new inputs. The metric source still rotates the spin projectors of W. The new scalar shifts have no independently derived coupling to the metric. There is no claim of isotropic Dirac dynamics for this variant.

The full change in any free eigenphase along the unitary deformation is bounded by the summed generator norm 12|ε|. Thus at |ε|=.04 the gap from either arc boundary remains at least arcsin(.6)−.48>.16 throughout the zone. At .08 this proof is unavailable. The positive .08 case approaches a gap closing and its spatial coefficient fails refinement.

## Compute the two parts of the same field response

Use the sum of occupied quasienergies per site, at fixed occupancy continued away from zero field. Use a plane-wave source A_x(y) or shear h_xy(z). Define K(q) as the second derivative divided by the spatial average of the squared profile. The physical gradient proxy is [K(q)−K(0)]/[4sin²(q/2)]. The subtraction removes elastic terms and a finite-volume twist response. For the shear, a uniform source has a nonzero curvature even on large grids. This needs a physical interpretation or cancellation in a true metric theory.

For clarity, take U(a)=U+aV+a²D/2 to the required order, λᵢ=exp(−iEᵢ), i occupied. The static Hessian is minus the imaginary part per site of

    Σᵢ Dᵢᵢ/λᵢ − Σᵢⱼ occupied VᵢⱼVⱼᵢ/(λᵢλⱼ)
        + 2 Σᵢ occupied, j empty VᵢⱼVⱼᵢ/[λᵢ(λᵢ−λⱼ)].

This follows by differentiating the occupied log determinant in the instantaneous eigenspaces. Symmetrizing pairs in the same band cancels poles from internal degeneracies. The code averages the two shifted momenta p±q for real harmonics and includes cross derivatives of both the new gates and W. At q=0 use a constant source. Sum the entire cubic zone. No cone or spin is discarded. The [direct calculation](box.py) builds real-space matrices, takes Schur forms and uses central differences at .001 and .0005 with extrapolation. Agreement at 4³ for q=π/2 is within 10⁻⁵ in all ten cases. A dimension mismatch in selecting the first two q values was fixed before the scan completed.

For the dynamic follow-up at zero spatial momentum let J=iU†V. In a temporal period with an oscillating source, diagonalizing time translations puts the two first-order insertions on the sidebands ±ω. Thus each occupied-empty term |Jᵢⱼ|² cot[(Eᵢ−Eⱼ)/2] in K(0) is replaced by its average after Eᵢ−Eⱼ→Eᵢ−Eⱼ±ω. This follows from the same Hessian on the enlarged period operator U followed by a time-slot shift, with the occupied subspace replicated in every slot. The same-band terms cancel in pairs. The contact is unchanged under the mean-square normalization. Expanding away from resonances gives

    K(ω)=K(0)−K_time ω²+O(ω⁴),
    K_time=−Σ |Jᵢⱼ|² cᵢⱼ(1+cᵢⱼ²)/(4 volume),
    cᵢⱼ=cot[(Eᵢ−Eⱼ)/2].

The sign convention makes a healthy kinetic term positive. Check against explicit five-step Floquet products at 4³ (period five, ω=2π/5) with no tilt or link background, ε=0 and .04. Continue the occupied subspace by overlap and unwrap the product determinant against its zero-source reference. The static and finite-frequency curvatures agree with the vertex formula within 10⁻⁵. This checks the sideband expression. The low-frequency extrapolation and larger grids remain numerical.

## The first positive case fails a common metric test

For ε=.04, q=2π/N, all four values are positive. In units of the period and spacing, for one four-component species,

| N | Magnetic B | Electric E | Shear gradient H | Shear time T |
|---:|---:|---:|---:|---:|
| 12 | .072238 | .120339 | .021981 | .053397 |
| 24 | .076403 | .113337 | .021029 | .051395 |
| 48 | .078449 | .113283 | .021247 | .051389 |

At fixed q=π/12 the two spatial values move by .034% and .064% between the last grids. At their lowest momenta they move by 2.68% and 1.04%. These are resolution checks, without a uniform infinite-volume error bound. Negative ε=.04 in magnitude reverses the signs. At ε=+.08 the magnetic estimate changes from 1.3083 to .7550 on refinement, while the electric estimate reaches 202.69. The minimum sampled |sin Eᵢ| there is .00350. We make no continuum inference from that case.

At ε=.04 and N=48 the nominal ratios √(B/E)=.83217 and √(H/T)=.64300 differ by a factor 1.2942. The second ratio uses the coefficient after removal of the elastic term. These are diagnostic speeds in the measured directions if no other terms are present. Neither is a measured photon or gravitational wave speed. The two transverse channels here have different polarizations and propagation directions. Even one common coordinate rescaling cannot enforce the nominal isotropic equalities for both. [Z3](sign.py) checks incompatibility inside stated rounded boxes. These boxes enclose the finite-grid outputs, without enclosing continuum errors. A full theory would need all polarizations, spin transport, constraints and covariance.

If one nevertheless matched the spatial terms to B=1/e² and H=ℓ²/(16πG) for off-diagonal shear, the nominal values would be α⁻¹=.98582, GM²=.38774 at Mℓ=arcsin(.6). From the time terms they are 1.42356 and .16031. Eliminating species multiplicity gives GM²/α=θ²B/(4H)=.38224 versus θ²E/(4T)=.22821. This is an internal contradiction for the proposed matching. The benchmark mass is a large fraction of the cutoff. None of those numbers is an inferred value for nature.

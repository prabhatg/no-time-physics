# LAW-0183 · Independent bulk test

**The bulk velocities attract, but the split cases fail the joint test.** Starting 20% apart, neither reaches a 1% gap while retaining half the original velocity-normalized fine structure constant. One mass decade barely moves either ratio. This conditional continuum calculation challenges the frozen-carrier approximation of LAW-0182. It borrows a stiffness calibration from the compact system. It does not measure a new dispersion on those configurations or apply to charges on a lower-dimensional sheet.

## From the two diagrams to the flow

Use Euclidean cutoff units, one light unit-charge Dirac species, and the gauge connection in the covariant derivative. The Maxwell action has coefficients A/2 and B/2 multiplying the sums of squared temporal and spatial field strengths, counting each plane once. The fermion kinetic coefficients are 1 and v. Write c = √(B/A), r = v/c, G = 4πAc = 1/α and ℓ = ln(Λ/μ), increasing toward the infrared. The static inverse strength in fixed coordinates is 4πA. The distinction matters as c runs.

* The transverse vacuum polarization has logarithmic coefficient 8∫₀¹ x(1−x) dx /(8π²) = 1/(6π²). Scaling spatial loop momentum by v gives a Jacobian v⁻³ and the electric and magnetic squared terms acquire v² and v⁴. Thus A′ = 1/(6π²v) and B′ = v/(6π²). A prime means d/dℓ. This uses the gauge-invariant logarithm with contact terms removed by the Ward identity.
* For exchange, rescale time by c and transform the connection as a one-form. The canonical coupling squared is 1/(Ac). Put Γ = (γ₀,rγᵢ), u = q₀ on the unit four-momentum sphere and h = u² + r²(1−u²). The inverse of Γ·q is R = Γ·q/h. Differentiate the internal propagator to obtain −RΓⱼR. Contract the vertices in Feynman gauge and project onto Γⱼ. With weight 2√(1−u²)/π, J = ⟨1/h⟩ = 2/[r(1+r)] by tangent substitution and H = −r(dJ/dr)/2. The temporal projection is T = (1−3r²)(2H−J), the spatial average S = −(1+r²)(J−2H/3). The longitudinal term (ξ−1)q q adds 1−ξ to each because (Γ·q)R = 1. Its contribution to the difference vanishes. This check covers the logarithmic coefficient in this gauge family.
* The kinetic corrections are −(T,S)/(8π²Ac) per shell relative to the two tree terms. Consequently (ln v)′ = (T−S)/(8π²Ac). With P = 4r²+3r+1 the result is

```math
\frac{d\ln v}{d\ell}=\frac{2(1-r)P}{3\pi G r(1+r)^2},\qquad
\frac{d\ln c}{d\ell}=\frac{r-r^{-1}}{3\pi G}.
```

These agree with [Anber and Donoghue, equation 33](https://arxiv.org/pdf/1102.0789#page=5), reversing the sign for μ d/dμ and setting their e² = 1/A, c_f = v, c_g = c. Their QED result supplies a direct check beyond the Yukawa analogy in Agent B's review.

## Strength versus velocity

Write D = 2P + (1+r)³. Then G′ = (r + 1/r)/(3π), r′ = (1−r)D/[3πG(1+r)²]. For r ≠ 1 the following quantity is constant along each one-loop solution.

```math
\ln(|1-r|G^3)-\int_1^r\frac{-2s^3+3s^2+6s+3}{s(s^3+11s^2+9s+3)}\,ds .
```

Indeed d ln|1−r|/d ln G = −rD/[(1+r)²(1+r²)]. On [0.8,1.2] this derivative lies between −3.2 and −2.66. The vector field keeps the solution in that interval. Even weakening 3.2 to 4 implies a gap ≥ 0.2/16 = 0.0125 up to G = 2G₀. The invariant follows by combining the two logarithms and cancelling 1−r. For indefinitely massless flow G grows at least linearly, r tends to 1 and the gap is asymptotic to a positive constant times α³ for a split start. Exact equality at finite strength requires equality initially. The common limiting speed follows by integrating d ln c/dr = −(1+r)³/(rD). It retains a dependence on the starting point.

| Start, G₀ = 54.93 | r at m = 0.1 | r at half strength | Decades to 1% | G at 1% | α/α₀ at 1% | Limiting c |
|---|---|---|---|---|---|---|
| 0.8 | 0.804799 | 0.972658 | 202.21 | 154.00 | 0.3567 | 0.92886 |
| 1 | 1 | 1 | 0 | 54.93 | 1 | 1 |
| 1.2 | 1.194348 | 1.023530 | 185.71 | 145.86 | 0.3766 | 1.06322 |

At the short-force calibration 53.55 ± 1.86 the corresponding first crossings move to 190.29–203.98 and 174.75–187.33 decades. The quadratic proxy 137.025 gives 504.43 and 463.26. These are input sensitivities. They exclude unknown matching corrections, higher loops and threshold shape. The m = 0.1 stop approximates decoupling by freezing the leading logs at μ = m. Varying the stop from half to two decades still leaves r below 0.810 or above 1.188. The massless extrapolations illustrate parametric cost only. Neither isolated particle poles nor stability against decay have been established.

### Agent B addendum

For this comparison alone take the spectral ratio .806452 as v/c at matching. This identification is a hypothesis. The target is a tenfold decrease in c/v−1. The table gives natural logarithms of scale ratios. Linear QED uses the small-splitting equation with either constant G or G = G₀ + 2ℓ/(3π).

| G₀ | Initial (v−c)′ | B fixed Yukawa estimate | Linear QED fixed | Linear QED running | Full one-loop QED running |
|---|---|---|---|---|---|
| 137.036 | +0.000889 | 818 | 495.64 | 745.50 | 695.19 |
| 53.55 | +0.002274 | 319 | 193.68 | 291.32 | 271.66 |

Both runs reach r = 0.976563 with α/α₀ = 0.48054. The positive initial sign reverses when differentiating with respect to ln μ.

## Does the order protect a cone?

A bare undirected four-cube has coordinate flips and permutations. For a law invariant under all these automorphisms acting within each species, a quadratic kinetic tensor at zero momentum has zero cross terms by individual flips and equal diagonal terms by permutations. The same argument equalizes the six plane weights for signed-permutation covariant Maxwell fields. It assumes suitable transformations for the matter multiplets, a homogeneous expansion and a state preserving the symmetry. This argument concerns the leading derivatives only.

For the product order on four identical finite chains, flips no longer preserve the order. Permutations allow a positive quadratic form a∑pᵢ² + b(∑pᵢ)², with eigenvalues a and a+4b. The diagonal direction is distinguished even when the four coordinate weights agree. Each species can choose its own b. A decorated axis, an oriented record or an anisotropic boundary may further reduce the surviving symmetry. A spontaneously selected arrow can preserve the symmetry of the ensemble while breaking it in the observed sector. Thus unlabelled axes alone give no general common-speed theorem.

**Duration** enters through the choice of temporal kinetic term. The RG logarithm counts scale change, with no physical clock. **Length** enters through spatial momentum and the cutoff. Neither is reconstructed from records here. An underlying metric remains compatible.

## Replay and proof scope

Run `bash replay.sh` with Lean 4.19 and the parent Python requirements. The protocol and later review addendum have separate hashes. The Python calculation compares explicit gamma-matrix projections at two angular resolutions and three gauges with the analytic projections. It checks numerical evolution of A, B, v against quadrature of the invariant. Lean verifies five cleared integer identities. Z3 checks nine real polynomial sign, consistency and exclusion problems. The quartic inequality entering the half-strength exclusion comes from the analytic integration above. The diagram evaluation, integration and physical matching are outside those proofs.

# Predicting the hidden radiation load with one visible clock and a density standard

[Design](plan.md) · [Refinement](refinement.md) · [Inverse](local.py) · [Enclosures](local.log) · [Dilute series](series.py) · [Coefficients](series.log)

**Two calibrated local scalars on L suffice within either specified link model.** No hidden messages, shared gauge field or transfer of charge are needed. A different interaction can fit both readings with a different hidden load. It then predicts a different *visible* curvature. This is a background test conditional on the link family. Neither the existence of a stable stellar exterior nor the physical reach of the apparatus follows.

## Instantaneous inversion

Use the flat expanding homogeneous branch with two separately conserved radiation amounts, no material hub source, and positive lapses. Keep the [parent domain](../../LAW-0235/records/pairs.md) for comparison and let k≥0 denote the [quartic parameter](../../LAW-0235/deform/README.md) with k=0 the original model. Put c=p/(1−2p), p=.0086543123993, u=a_L/B, v=a_R/B and x=3H_hub²/m². Laboratory constants m,M,p and k are specified. The inputs are

    F=3H_L²/m²,      D=ρ_L/(p M²m²).

Define g(z)=3z+kz³ and f(y)=y³−1+k(y−1)³. The two leaf constraints and the hub equation become

    D−F=g(1−1/u),       x=Fu²,      f(v)=x/c−f(u),
    D_R=x/v²+g(1−1/v),             χ=D_R v⁴/(D u⁴).

Here χ is the conserved R/L amount ratio. At B=1 the amounts in units M²m² are pD u⁴ and pD_R v⁴. Other choices of scale origin rescale the two amounts together. Both g and f are strictly increasing on their required domains. Invert g, then f, rejecting roots outside the stipulated physical domain. These uniqueness statements work for positive u and v more generally. The visible Jacobian has absolute determinant c f′(v) g′(1−1/u)/u⁴>0. Holding either input alone leaves an entire local curve of solutions in an admissible interior. No continuous single scalar labels an open set of two independent amounts. For instance its restriction to a small circle has some equal antipodal values by continuity of their difference. This lower bound is about instantaneous identification of the **full state**, without a prior χ. [Z3](local.log) verifies three polynomial exclusions and a failure of monotonicity after dropping k≥0 (k=−3, a=−1, b=0).

For the curvature use a dot for differentiation in ln a_L. Then Ḋ=−4D, χ̇=0. Differentiate both x=Fu²=c[f(u)+f(v)] and D_R=χD(u/v)⁴=x/v²+g(1−1/v), using Ḟ=−4D−g′(1−1/u)u̇/u². Solve the two linear equations for u̇,v̇ at regular points. If h=1−u̇/u and j=h+v̇/v, then n_L=u/h and n_R=vj/h. Reject singular derivatives or nonpositive h,j. The two predictions are

    C_L=4+Ḟ/F,      C_R=4+(ẋ/x−2v̇/v)/j,     C_i=R_i/(3H_i²).

An independent trace equation checks both values in every interval calculation. With t=1/n_i−1 and s=1/y_i−1, its right side is 3(t+3s)+k(s³+3ts²) for C_i x/y_i². The program uses 180-bit Arb, inverse bracketing and interval arithmetic. Deriving field equations, identifying a measuring protocol and interpreting the traces remain analytical steps.

## Same two inputs, different predictions

Every row uses F=D=c(v₀³−1) set by u₀=1 on the original branch. The quartic competitor has the same p,M,m and visible calibration. Both candidates infer their hidden amount separately. The last column is a held-out local signal.

| v₀ | k | inferred v | D_R | χ | C_R | C_L |
|---:|---:|---:|---:|---:|---:|---:|
| 1.003 | 0 | 1.003 | .00905210 | 115.23732 | −.00023124 | .02348567 |
| 1.003 | 4 | 1.00299996 | .00905210 | 115.23730 | −.00023165 | .02348443 |
| 1.2 | 0 | 1.2 | .504452 | 163.154 | −.108785 | .826258 |
| 1.2 | 4 | 1.193277 | .507415 | 160.466 | −.163972 | .742726 |
| 2 | 0 | 2 | 1.515412 | 393.312 | −1.741366 | 1.230058 |
| 2 | 4 | 1.806856 | 1.714727 | 296.466 | −1.777769 | .822131 |

For v₀=1.2 the difference is .08353219503. Allow ±1% independent fractional deviations in each of F,D. The whole-box enclosures initially overlapped. [Exploratory subdivision](refinement.md) certifies C_L>.80 for k=0 and C_L<.77 for k=4 across the entire primary input box. An independent curvature error below .015 in absolute units would leave the alternatives separated. The stress example gives >1.10 and <.95, which fall on opposite sides of the [nonnegative total pressure ceiling](../../LAW-0234/stats/README.md). The dilute comparison fails even for ±.01% inputs. Varying F and D together from their nominal value to 1.0001 times that value on the quartic branch brackets the original C_L, giving an exact ambiguity by continuity. None of these local backgrounds is assumed dynamically viable from the distant past.

## Can m and k themselves be identified?

For a hypothetical dilution history reaching arbitrarily small positive densities, fix M,p and an unknown constant χ>1. Use measured variables U=ρ_L/(pM²) and V=3H_L², both in the same squared frequency units with ℏ and light speed set to one. At the common vacuum u=v=1, D=F=0 the linear system for corrections (F,u,v) has rows (1−2p,−3p,−3p), (1,3,0), (1,0,3), of determinant 9. The branch is analytic locally. [Exact symbolic recursion](series.py) solves all three polynomial constraints through order four with b=χ. It finds

    V=A₁U+A₂U²/m²+A₃U³/m⁴+A₄U⁴/m⁶+O(U⁵/m⁸),
    A₁=p(1+χ),     A₂=−2pχ(χ−1)/3.

The slope fixes χ. The quadratic coefficient fixes m². A₃ is independent of k, hence a consistency check. At χ=1 the quadratic term vanishes but A₃=2p(1−2p)³/27 remains positive. The first k dependence enters A₄ linearly. **All five coefficients of ∂A₄/∂k in powers of χ−1 are positive** at the specified p, checked as exact rationals. This proves local series identifiability of k from the fourth coefficient given those standards and this family. No guarantee of a useful fit follows. Resolving the fourth derivative near dilution would be especially sensitive to drift. A common rescaling U,V,m² by a positive factor leaves F,D invariant. A detector that lacks an absolute scale cannot infer m in eV. A general time-dependent Einstein fluid can copy the same H_L trajectory with w_eff=(1−C_L)/3, including negative pressure if needed.

## Separate instruments and emergence

* **Duration.** A visible radiation phase φ with P=A X² has proper rate ν=√(2X) and density 3Aν⁴/4. Conservation makes ν proportional to 1/a_L. Measuring ν against a calibrated massive proper oscillator gives H_L=−d ln ν/dτ_L. This requires successive records and a rate standard. The instantaneous mathematical value is an ideal derivative limit. If the same ν also calibrates D, their errors may correlate. The rectangular enclosure still bounds them if the two marginal error limits hold.
* **Distance.** An independent finite-cell measurement can obtain number density n=Aν³ from integrated charge divided by proper volume using spatial rods and a slice prescription. Then D follows from the equation of state and fixed A. This route need not infer length from the clock echo. Alternatively a calibrated transverse rod gives angular diameter distance. In flat FLRW at small redshift ζ, H_L D_A=ζ−(3+q_L)ζ²/2+O(ζ³), q_L=1−C_L/2. Its second coefficient tests the held-out curvature with a spatial instrument. Redshift standards, source motion, intrinsic evolution and lensing must be controlled. A rod sharing the same conformal scaling as the radiation does not supply independent calibration.

With only radiation phase, comoving charge, causal order and angles, the [parent conformal counterexample](../../LAW-0234/records/volume.md) remains exact. The new inference uses nonconformal local standards, assumed weak enough to neglect their own stress, together with the gravitational model. There is no engineered apparatus, fundamental clock derivation, intrinsic length per count or matter exchange between the sectors. A fundamental metric with identical record statistics remains allowed.

Run **bash replay.sh** with the parent packages.

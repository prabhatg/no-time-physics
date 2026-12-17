# Can a visible observer read a moving relative lapse?

[Protocol](plan.md) · [Extension](refine.md) · [Center](center.py) · [Series](series.py) · [Matched histories](alias.py) · [Parent inversion](../../LAW-0236/bridge/README.md)

**A pair of stress and curvature residuals determines the two local hub-to-leaf ratios on a specified regular branch.** Unknown calibration or unknown interactions can defeat it. There is even a tuned cosmology in which changing the mass changes the relative lapse but leaves the visible expansion exactly unchanged at every epoch on a common interval.

## An isotropic center with no stationarity assumption

Use the [two-parameter convention](../../LAW-0236/family.md) with spatial eigenvalue b, timelike eigenvalue a, δ=b−1, t=a−1 and J=1+2Aδ+Bδ². On the common central proper line these give dτ_hub/dτ_L=a and dℓ_hub/dℓ_L=b for a matched infinitesimal spatial vector. Normalize visible Riemann components by m², K_t=R₀ᵢ₀ᵢ/m² and K_s=Rᵢⱼᵢⱼ/m² for i≠j in the orthonormal matter frame. Write ρ,P in units pM²m². By isotropy G₀₀/m²=3K_s and Gᵢᵢ/m²=2K_t−K_s. The visible field equations give

    U=3K_s−ρ=3δ+3Aδ²+Bδ³,
    V=P−2K_t+K_s=2δ+Aδ²+tJ,
    V−U=ρ+P−2(K_t+K_s)=(a−b)J.

The map (δ,t)→(U,V) has determinant 3J². On a known connected interval where J>0, invert U and set a=b+(V−U)/J. This is a field-equation inference, not a direct comparison of clocks on two sites. It needs no hidden radiation measurements or choice of radial shift away from the center. It does require known couplings, dimensions and stress normalization. On disconnected components, A=−3,B=6 permits U=V=0 at a=b=1 and a=b=2, each with J=1. This is a local algebraic ambiguity with no implied pair of global solutions. At J=0 the observable differences lose their dependence on a.

* **Time.** Measure K_t by the relative acceleration of initially comoving free tracers per separation, using a massive proper-rate oscillator, a Fermi frame and controlled gradients. The comparison uses a proper second derivative. The acquisition is not supplied by a phase count alone.
* **Space.** K_s can be inferred from the area deficit of a small geodesic ball boundary on a central Fermi slice, area divided by 4πℓ² equal to 1−m²K_sℓ²/3 at leading correction. Extrinsic curvature vanishes at the central event in this construction. It would need subtraction on a general slice. Calibrated rods and an independent local density standard are required. A flight-time radius would reuse the clock calibration.
* **Null control.** A unit-energy ray has Ric(k,k)/m²=2(K_t+K_s). Shear and the receiver's energy normalization matter. Thus a measured null focusing residual alone can give the sign of a−b when J>0. Its magnitude alone cannot recover a.

For the nominal compressed example A=0,B=4,a=1,b=.5, U=−2,V=−1,J=2, and V−U=1. With ρ=3T, P=10⁻⁶ρ, assume independent bounded fractional errors ε on ρ,P,K_t,K_s, fixed couplings and m, and known signs. The worst absolute error in V−U is ε(ρ+P+2|K_t|+2|K_s|). Resolving the nominal value within half its unit gap requires ε smaller than .00847, .000835 and 4.53×10⁻²⁹ at T=10,100 and 1.84×10²⁷ respectively ([log](center.log), rounded). The exact criteria are in the script. These are conditioning examples, without a global stellar solution. A common calibration may correlate or cancel errors. A separate clock drift affects K_t, a rod drift affects K_s and the density estimate, and small uncertainties in gravitational normalization multiply the large matter term. More samples do not remove a common gain error.

## Three matched readings still leave a hidden ambiguity

Use the spatially flat expanding two-radiation solution in the parent, without a stellar perturbation. Set u,v to the L and R scale factors divided by the hub factor, x=3H_hub²/m², c=p/(1−2p), F=3H_L²/m², D=ρ_L/(pM²m²), and χ to the R/L ratio of conserved amounts. The full family gives

    g(z)=3z−3Az²+Bz³,    f(y)=3s+3(1−A)s²+(1−2A+B)s³,    s=y−1,
    D−F=g(1−1/u),    x=Fu²=c[f(u)+f(v)],
    D_R=x/v²+g(1−1/v),    χ=D_R v⁴/(D u⁴).

The derivative of g is 3J at δ=−z. For f it is 3y²J at δ=1/y−1. Thus the parent inversion works on known connected J>0 intervals. The central V−U identity still holds, with K_s=F/3 and a=(1−u̇/u)/u using a dot for the derivative with respect to ln a_L. Differentiating the three constraints at fixed χ and Ḋ=−4D gives C_L=4+Ḟ/F and C_R by the analogous right derivative.

Take F=D=c(1.2³−1)≈.00641131039, u=1. For each v, eliminate B by f(v)=1.2³−1, then solve exactly for A to match the original C_L=.82625792. The visible lapse is automatically equal at this point because J=b=1 and a=1+C_L F/3. The [algebraic search and interval log](alias.log) includes alternative roots and exploratory probes. Select the smaller root at v=1.21.

| v | A | B | χ | C_R | a | F after D halves |
|---|---:|---:|---:|---:|---:|---:|
| 1.20 | 0 | 0 | 163.15421 | −.108785 | 1.0017658 | .00363669462 |
| 1.21 | .666590 | 6.152186 | 166.15819 | −.147459 | 1.0017658 | .00365196624 |

The second fit has B>A² and thus J>0. The first-event equality is exact. Each fit keeps its own χ fixed along the second-epoch calculation. Arb at 164 bits encloses the algebraic parameters by rational comparisons, then verifies interval Newton inclusion on 128 parameter boxes in D. A second inclusion at each interface lies in both adjacent boxes, tying together the locally unique roots. Positive lapses and expansion are checked throughout. This verifies continuation over that interval only. No kinetic stability or physical preparation follows.

The held-out F values differ by .41993% relative to the first. An effective clock interval gain of √(F₂/F₁)≈1.00209746 at the second event on model two, with unit gain initially, makes both inferred values coincide if D is independently fixed. The gain can have vanishing derivative at the calibration event. A separately calibrated rod test of the low-redshift distance slope D_A≈ζ/H_L can expose that drift if a frequency standard for redshift, source motion and intrinsic ruler evolution are controlled. A second adjustable ruler gain can also hide that one slope. No dimensionful standard is derived from the radiation alone.

## When more of the history helps, and when it cannot

Let U_m=ρ_L/(pM²), V_m=3H_L² in common frequency units and set p=.0086543123993. On the analytic dilution branch write

    V_m=c₁ U_m+c₂ U_m²/m²+c₃ U_m³/m⁴+c₄ U_m⁴/m⁶+⋯.

The [exact recursion](series.log) generalizes the parent at fixed χ. It gives c₁=p(1+χ), c₂=−2pχ(χ−1)/3, c₃ affine in A and independent of B, and c₄ affine in B at fixed A. All coefficients of ∂c₃/∂A in powers of χ−1 are strictly negative, and those of ∂c₄/∂B strictly positive at this p. For χ>1 the first four derivatives thus determine χ,m²,A,B sequentially given calibrated M,p and no drift. This is an exact identifiability statement about an ideal history. Estimation of fourth derivatives in actual data is a separate problem.

**An exact hole at equal loads.** For χ=1 choose u=v=y, s=y−1. Then f(y)−y²g(1−1/y)=s³(1−2A+B−B/y). At A=1/2,B=0 the right side vanishes identically. Thus F=2pD, or 3H_L²=2ρ_L/M², independent of m. Set b=1/y. The visible constraint and conservation give

    b²=1−2(1−2p)D/3,    a=(2−b²)/b,    J=b,    W=1+A(t+δ)+Btδ=1/b.

Both ratios are positive on any common interval with 0<b≤1. Distinct values of m change D and both ratios at fixed physical density. The visible expansion, radiation history, curvature and spatial metric in the homogeneous solution remain identical. The residual inversion used m as input. This is why the two results are compatible. A measurement of a massive pole or of additional gravitational characteristics could break this equivalence. We do not claim a degeneracy of all perturbations, or a viable screened star.

Run **bash replay.sh** with the parent packages. Six Z3 exclusions and one satisfiable witness complement the symbolic and interval tests. Proper time and spatial metric inputs both remain necessary for these calculations. A fundamental metric with the same records is allowed.

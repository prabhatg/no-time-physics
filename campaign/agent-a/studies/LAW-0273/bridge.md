# Linking the gauge meeting to the origin curvature

[Input and fixed-mass audit](gauge/README.md) · [Variable-mass calculation](bridge.py) · [Intervals](bridge.log) · [Soft test](contact.py) · [Results](contact.log) · [Lean](Local.lean)

**Main result.** Moving the colored masses can restore a one-loop meeting with far lighter gauginos than the fixed spectrum permits. Even after this freedom, the mass product controlling the leading soft response has a lower bound. This tests radiative sensitivity within a specified EFT. It cannot exclude a physical model on the basis of a renormalization scale alone.

## First obstruction with minimal mediation

For a vectorlike pair with cold supersymmetric mass m, put t=m²z. Its scalar matrix has diagonal t+a,t+b and off-diagonal h√t. The complex-scalar trace of its square minus 2t² is

    a²+b²+2(a+b+|h|²)t.

The real degree count doubles this. The explicit derivative of the one-loop Coleman–Weinberg potential with respect to ln μ at fixed couplings is −STr M⁴/(32π²). Hence the absolute coefficient of the scale variation of W′(0), with shifts held constant, is

    C₁=Σ dᵢ mᵢ²(aᵢ+bᵢ+|hᵢ|²)/(8π²).

Use the backgrounds of [the local test](local.md) with color fields, no Higgs mixing, no other charged condensates, and shifts constant to first order in z. In particular |F|²=G⁴(1−z²)² has zero first derivative at z=0. At a stable massless-fermion origin a,b≥0. No cancellation among these terms can remove C₁, even for opposite signs of h. The sign argument need not hold for other fields, nonanalytic backgrounds or different source dependence.

Compare to the [LAW-0266](../LAW-0266/matching.md) individual origin matter allowance R=19817.32 GeV⁴. Applying that allowance to the **change per natural log** before retuning is an extra naturalness test. In minimal mediation a=b≈w², |h|=w, dropping a positive 3H² at launch. Color alone has Σd m²=1.008×10¹¹ GeV². C₁≤R requires w≤2.275 MeV. A 1.1 TeV gravitino already costs 2.34×10¹¹ R. A heavy gravitino could make L the lightest odd particle only with additional assumptions. With no independent protection this simple budget and that mass ordering are incompatible. For w=3000 GeV and the fixed spectrum, varying one contact at a time requires 0≤1−3c≲8.63×10⁻¹³ and |r−1|≲1.32×10⁻⁶, in the constant cold-shift comparison. Exact contact matching avoids C₁ at one scale.

## A stronger test after matching

Work above charged and soft thresholds. Assume Majorana gaugino masses, conventional soft breaking, and identify step masses with running masses at the comparison scale at leading order. The pure gauge contribution per scalar to 16π² d a/d ln μ is −8 C₂(R) g² |M_g|², with the analogous color Casimir. See [Martin and Vaughn](https://arxiv.org/abs/hep-ph/9311340) and [Martin §6.5](https://arxiv.org/abs/hep-ph/9709356). Hypercharge trace pieces cancel in a conjugate pair. At a=b=h=0 derivatives of the prefactors and of |h|² drop out. Define C₂ here as the magnitude of the gauge contribution to d C₁/d ln μ, using the signed polynomial continuation through zero. It has units GeV⁴ per squared natural log. The integrated quadratic term would carry an extra 1/2.

The [fixed-mass bound](gauge/README.md) requires at least one wino or gluino above 280.98 TeV across the input box. Even using 280 TeV and g²=.1, the wino projection costs over 4.11×10¹² R and the gluino projection over 6.82×10¹³ R. This holds at the matched point before other interactions, threshold jumps or counterterms. Superheavy gauginos need not be active below their thresholds.

## Remove the fixed exotic masses

This extension was developed after the fixed-spectrum test. Let Z=91.19 GeV, M=2.435×10¹⁸ GeV. Allow every vectorlike pair mass and every MSSM threshold to move between Z and the proposed crossing μ≤M. Thresholds above μ may be clipped to it for the gauge equation. The soft test presumes a common EFT containing the relevant multiplets. For two Q masses take their geometric mean Q, so their sum of squares is at least 2Q². Let D be the D mass, Gₘ the larger wino or gluino mass. Do not confuse Q with a supercharge. Treat the step equations as a one-loop mass-independent projection with no finite matching corrections.

Write u(A)=ln(A/Z)/(2π), xᵢ=αᵢ⁻¹, b₀=−10x₁(Z)+6x₂(Z)+16x₃(Z)≤−274.66. At x₁=x₂, x₃>5, Δ=x₃−x₁>−.25 the following combination eliminates the common scale, both U masses, L, the bino and several MSSM thresholds exactly.

    59 < 12x₃+4Δ
       = b₀+12u(D)+96u(Q)+24u(Q̃)+6u(D̃)−6u(Ẽ)+8u(wino)+32u(gluino)
       ≤ b₀+42u(M)+96[u(Q)+u(Gₘ)].

The last line uses nonnegative logs. The upper bound deliberately overestimates the positive gaugino contributions. [Lean](Local.log) checks the projection and inequality. Thus

    Q Gₘ > Z² exp{[2π(59+274.66)−42 ln(M/Z)]/96}
         > 1,649,677 GeV².

The Q pair feels both gauge groups. The smaller Casimir is 3/4. The one-loop SM slopes bound x₂,x₃ from above along the flow because every added matter increment is nonnegative, giving g²>.1. With 12 complex-representation dimensions counted in the two Dirac Q multiplets,

    C₂/R ≥ 12 × 16 × (3/4) × .1 × (Q Gₘ)² / [(16π²)(8π²) R] > 158,600.

This result uses the running sensitivity criterion, not a lifetime or a measured Higgs mass. A model could correlate other terms or add thresholds. If an omitted correction adds J to the projected crossing equation, the lower bound on C₂ scales as exp(−4πJ/96) holding the coupling floor fixed. An adverse projection of 91.48, or at least 2.86 in one of the three inverse couplings if their errors are bounded equally, erases this particular exclusion. The conservative proof allows the D mass as high as M, where a linear order Yukawa would be nonperturbative. Restricting D≤f/2 raises the lower bound to 3.77×10⁷ R.

## A constructive evasion of the fixed spectrum

For a common MSSM threshold S the projection instead has 64u(S). If all linear exotic Yukawas are ≤1, so D,Q≤f/2, S must exceed 32.45 TeV across the box. With central inputs choose D=Q=f/2 and S=100 TeV. Solving for both U masses equal gives 76.5284 TeV, μ=1.04429×10¹⁷ GeV and all xᵢ=5.67189. At S=1000 TeV a different solution has xᵢ=7.62639. Arb verifies the intersections using the unrounded formulas, without certifying a full physical solution. The one-loop slopes only increase with active thresholds, so each x is concave and its minimum is at an endpoint. The 100 TeV example has an earlier x₁−x₂ slope of negative sign as well. It spends a gauge sensitivity above 3×10²⁰ R in this projection.

These are explicit rival threshold fits with order-one Yukawas. They require a two-loop and vacuum refit. Neither the conditional one-loop bound nor the exact algebra gives posterior exclusion of supersymmetry as a class. A supersoft Dirac sector with extra adjoint matter would change both the projection and the mass beta functions. It is a distinct test.

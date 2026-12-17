# Three contacts from no-scale geometry, one more from the stabilizer metric

**The simplest no-scale identity gets three of the four conditions.** It leaves a spectator shift of +2H² at the hilltop, despite exact matching at the cold vacuum. A specific stabilizer metric removes the shift. A restricted isometry selects that metric, but is broken by the full action. No quantum protection has been established.

[Design](design.md) · [Checks](check.py) · [Outputs](check.log) · [Lean](Factor.lean) · [Axioms](Factor.log). Run bash replay.sh with the study environment. The parent [local model](../../LAW-0273/local.md) is shared input. The exact supergravity potential, kinetic conventions and soft masses follow [Brignole, Ibáñez and Muñoz](https://arxiv.org/abs/hep-ph/9707209). For background see [no-scale models](https://arxiv.org/abs/1308.5685) and [nilpotent inflation](https://doi.org/10.1007/JHEP12(2014)172). The construction below is a conditional EFT test.

## Auxiliary elimination

Set reduced Planck mass M=1 temporarily. Take the parent chiral order fields S,T, stabilizer X, nilpotent chiral field Y with Y²=0, w>0, and canonically normalized exotic components q at the origin. Put y=Y/√3, Q=Σ|q|² and use

    K = K₀−3 log Ω,       K₀=|S−T*|²,     Ω=1−y−y*−H/3,
    H = Q+Z(Q)|X|²−κ|X|⁴,                 Z(0)=1, κ≥0,
    𝒲 = w+X F(S,T)+P(S,T,q),             F=G²[1−(4ST/f²)²].

P is homogeneous quadratic in q. Ignore other auxiliary sources and gauge contributions to the background. The visible Kähler metric requires Ω>0 and the Hessian Hᵢⱼ̄ positive definite, true locally at q=X=0. Away from this patch the quartic truncation may fail. Nilpotency sets the bosonic y to zero after taking derivatives. The y kinetic block and the remaining X,q block admit the exact square decomposition

    ds² = 3|dy+Hᵢdφⁱ/3|²/Ω² + Hᵢⱼ̄dφⁱdφ*ʲ/Ω .

Since 𝒲 is y independent, D_y𝒲=3𝒲/Ω, Dᵢ𝒲=𝒲ᵢ+Hᵢ𝒲/Ω. The inverse square removes the second term, and the y contribution cancels −3|𝒲|². This leaves

    V=e^K₀ [Ω⁻² Hⁱʲ̄𝒲ᵢ𝒲*ⱼ + Ω⁻³ (|D_S𝒲|²+|D_T𝒲|²)].

On the positive trajectory T=S*, X=q=0 one gets V=|F|², no X tadpole and |F^Y|=√3 w. At finite Q, X=0, the first bracket includes |F|²/[(1−Q/3)² Z(Q)]. The K₀ derivatives vanish on the slice, while derivatives of P with respect to S,T contribute from fourth order in the scalar fields. At zero X the quadratic fermion coefficient Pᵢⱼ is canonical at q=0 and there is no matter-goldstino mixing there.

## Reading the four parent coefficients

Use the holomorphic change q_old=(1−y)q, X_old=(1−y)X and Kähler transformation K→K−3(y+y*), 𝒲→e^(3y)𝒲. The factor on degree n in X,q is 1+(3−n)y. In these coordinates the terms YP and YXF yield r=vₓ=1. The metric gives c=1/3 and d=1/3+Z′(0) in the parent convention. Other higher interactions also occur. SymPy extracts these coefficients independently of the auxiliary calculation.

The remaining mass shift is (2/3−Z′(0))|F|². With M restored this is multiplied by 1/M², and the argument of Z is Q/M². Thus Z′(0)=2/3 is necessary and sufficient for the quadratic match in this class. A neutral operator |X|²Q can vary that derivative continuously without violating the no-scale square. The stronger demand of no Q dependence anywhere in this one energy channel selects Z=(1−Q/3)⁻² wherever F≠0. At Z=1 the hilltop mass-squared shift +2H² belongs to q, not to the inflaton.

**Exploratory explanation.** With y set to zero and through order |X|², write z=q/√3 for one component, D=1−|z|². A disk transformation z′=(z+a)/(1+a* z) gives D′=D/|j|² for j=(1+a* z)/√(1−|a|²). The disk term changes K by 3 log|j|². Let X′=X/j³ so XF transforms with the correct weight. Invariance of the coefficient Z|X|²/D requires Z′ at the transformed point to equal |j|⁴ Z at the original point. Transitivity selects Z=D⁻². This sector argument cannot compel the full action. In particular a fixed nonzero constant w fails that transformation, ordinary gauge charges obstruct a disk translation and P depends on the translated component.

A rival Z=D⁻²(1+εQ²) preserves all four matching conditions yet alters the zero-derivative Q² coefficient by −ε|F|² in Planck units. At launch the coefficient shift is −1.667×10⁻⁴⁹ ε. This affects the four-field vertex while leaving the two-point masses unchanged. It has negligible leverage at ordinary precision and vanishes at the cold F=0 vacuum. No laboratory discrimination is assumed. Independent matter and gauge counterterms are allowed. A Y-dependent gauge kinetic function creates soft terms even when 𝒲 stays independent of Y.

## Stability and physical scope

For the instantaneous Hessian set S=(fu+b+ip)/2 and T=(fu−b+ip)/2, with real u, p the common imaginary displacement and b the extra relative amplitude. At X=q=0 the relative mode has

    m_b² = 4w² + 2|F|²/M² + (m²/4)u²(1−u⁴),    m=√32 G²/f.

In the common imaginary sector let g=−4G²u³/f, A=2|F|²/M²+8G⁴u²(3+u⁴)/f² and d₀=(2/3+4κ)|F|²/M². The p,√2 Im X block has diagonal A+4w², 2g²+d₀ and mixing −2√2 gw. Its determinant is A(2g²+d₀)+4w²d₀, positive for finite real u. The real X mode has mass squared 2g²+d₀. The first symbolic check caught a factor of two in the unsquared common-imaginary curvature. The formulas here use the corrected second derivative.

At cold u=1, m_b=2w. On the half-energy orbit of LAW-0273 the largest possible negative term in m_b² occurs at u⁴=1+√.5. Dropping the positive F contribution everywhere gives an upper bracket for the critical w, and retaining it at that endpoint gives a lower bracket. Both round to **2176.92423 GeV**, below the kinematic pair threshold w=m/4≈2264.83 GeV. A positive static Hessian does not ensure dynamical stability under periodic driving. The previous global Floquet rates cannot be applied unchanged here.

**Validity checks.** For one direction at X=0 and T=S*, the y auxiliary is proportional to w+P/3. Thus some finite configurations can invalidate nilpotency. For P=m_R q₁q₂ the smallest Q attaining zero is 6w/m_R, reached by equal magnitudes and opposite product phase. At 100 TeV, Q/M²=.18 for w=3000 GeV and 3.44×10⁻¹¹ for w=H at launch with the mass evaluated at the cold point. Neither value implies that a trajectory reaches this surface. Use the patch with auxiliary nonzero.

For the illustrative holomorphic gauge kinetic function g_a⁻²(1+ηY/M), a Majorana mass has magnitude √3 w|η|/2 on the slice. Applying just the parent fixed-spectrum 280 TeV bound needs |η|>107.77 at w=3000 GeV or >5.63×10¹¹ at w=.574 keV. The corresponding suppressions M/|η| are at most 2.26×10¹⁶ and 4.33×10⁶ GeV. This is a warning about extrapolating the EFT to unification, not a calculated unitarity limit. The hidden kinetic function and gaugino thresholds have not been predicted.

Lean proves the square algebra, slope and all-background identities and determinant implications. Z3 checks four exclusions and three controls. The geometry, supergravity interpretation and domain assumptions are analytical. Arb encloses reduced arithmetic. All clocks use supplied masses or expansion and all spatial scales use the background metric. A fundamental metric with the same records remains allowed.

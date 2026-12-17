# A fixed-basis mass matrix and its radial derivative

Following [B #559](https://github.com/prabhatg/no-time-physics/pull/559), write both right-handed fermions in a canonical basis with identical charges. For each row (a,b) of the real mass matrix use fixed-basis entries F=ac+bs and J=−as+bc with c²+s²=1. The two rows are (m_d,δ) and (0,Q) before this multiplication. The first denotes electroweak Yukawa interactions prior to symmetry breaking. The pair F,J is exactly the row of a mass matrix with two radial profiles. Their derivatives for s′=cw and c′=−sw satisfy

    F′ = a′c+b′s+wJ
    J′ = −a′s+b′c−wF.

Return to the mass-row orientation by one constant transformation evaluated at the vacuum. In that basis the original row is (a,b) and the derivative row is (a′+wb, b′−wa). For the carrier this is (wQ,Q′) where Q′ here denotes a radial derivative. Ignoring small electroweak mixing the off-diagonal interaction is hQ/f with w=h/f. At 60 TeV and h=1 it is 3.97×10⁻⁵. The invariant signed area F′J−J′F=wQ² extracts this mismatch directly from the fixed profiles in a proper orthogonal basis. A common rescaling cannot produce it. A constant right-handed relabeling leaves the prediction unchanged.

[Lean](Single.lean) checks these equalities for any row using first-order jets. A pair records value and radial derivative, and the multiplication rule follows by retaining the exact quadratic remainder in firstProduct. The derivative of a unit rotation is supplied in tangent form (c′,s′)=w(−s,c). The algebra uses arbitrary real inputs on this unit circle. Neither the continuum chain rule nor a microscopic determination of w is claimed. Complex CP phases and a full electroweak diagonalization remain open. Altering the kinetic terms defines another action.

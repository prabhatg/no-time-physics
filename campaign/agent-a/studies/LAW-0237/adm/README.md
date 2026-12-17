# An independent scalar action check on moving radiation backgrounds

[Design](plan.md) · [Revised field map](extra.md) · [Calculation](compare.py) · [Full output](compare.log)

**The central kinetic and gradient matrices agree with an independent ADM reduction at seven homogeneous events.** The transformation that separated gravity and sound in the trace model fails for the other potentials tested. The missing factor equals the boost coefficient J. This test checks normalization and mixing on a homogeneous radiation background. A general inhomogeneous central action requires a separate derivation.

## Interaction Hessian

Use the [LAW-0233 variables](../../LAW-0233/scalar.md) and extend the [quartic reduction](../../LAW-0236/cosmos/README.md). The coefficients A,B refer to the complementary polynomial e₁+A e₂+B e₃ of S−I. The extra Lagrangian in units of the leaf potential prefactor is A e₃(S−I)+(A+B)e₄(S−I). Write R for the hub spatial scale, a for the leaf spatial scale, x=a exp(P), l=a exp(P+d), N=n(1+α), h=1+α₀. Let ξ be the longitudinal shift difference. The generating polynomial for the leaf volume times e_j(S−I) is

    [x+s(R−x)]² [(1−s)² N l + s² h R + s(1−s) √((h l+N R)²−(ξ R l)²)].

Use the positive time/longitudinal block root. The s³ and s⁴ coefficients added together give, through second perturbative order,

    (R−x)²(h R−N l) + 2x(R−x)(h−N)(R−l) + x(R−x)(ξ R l)²/(h l+N R).

The first two terms are expanded in α, α₀, P and d by SymPy. The last one contributes the A correction to the shift square. Its total coefficient with the old trace and B terms is proportional to J=1+2A(1/y−1)+B(1/y−1)² with y=a/R. The code uses the original quartic Hessian for the remaining B e₄ term.

The expanding branch solves X=3H²=cΣ U(y−1,1−A,1−2A+B) with X/y²=ρ+U(1/y−1,A,B), where U(z,A,B)=3z+3Az²+Bz³. Leaf densities are in units pM²m², redshifting as a⁻⁴. At each selected event set R=1 and specify both y values. These equations fix the conserved radiation amounts. The derivatives at fixed amounts give n=y+dy/d ln R and the proper hub curvature. The code shares the original Einstein and radiation action, eliminates the six lapse and shift variables, integrates by parts at fixed comoving wave number k, and then eliminates the two residual scalar auxiliaries.

## What was compared

In coordinates (e=d/k²,U_m) for two leaves, take the kinetic matrix and the symmetric restoring matrix divided by q², with q=k/R. The original high-frequency map used σ=U_m−y²e/(2H) per leaf at R=1. Its gravity kinetic relative error grows to 13.48 for A=1,B=−1 at y=(1.01,1.12). The reduced matter Schur complements suggested the corrected map

    σ=U_m−J y²e/(2H),      π=√p y e/2.

This change was made after inspecting the original trials. Two additional events were held out. The derivative prediction uses the central residual E_i=2W_i(X_i−b_i²X)−2J_i(D_i−a_i b_i D) with a_i=1/n_i, b_i=1/y_i. At fixed matter stresses, compare the gravity blocks in the corrected variables with −diag(n y³) ∂E/∂n and −diag(n y³)(∂E/∂y)/3. The sound blocks are diagonal 2pρ y³/n times 1 and (n/y)²/3 respectively. The comparison uses relative Frobenius norm of each full four-by-four matrix. The displayed gravity entries in the log are LL, LR and RR, first kinetic then gradient.

| A | B | y_L, y_R | K error at q=10⁵ | G error at q=10⁵ |
|---:|---:|---|---:|---:|
| 0 | 0 | 1, 1.1 | 4.14×10⁻¹⁰ | 2.25×10⁻¹⁰ |
| 0 | 4 | 1, 1.1 | 4.25×10⁻¹⁰ | 2.32×10⁻¹⁰ |
| 1 | −1 | 1, 1.1 | 3.51×10⁻¹⁰ | 1.90×10⁻¹⁰ |
| .25 | −4 | 1.01, 1.12 | 4.06×10⁻¹⁰ | 2.06×10⁻¹⁰ |
| 1 | −1 | 1.01, 1.12 | 3.64×10⁻¹⁰ | 1.85×10⁻¹⁰ |
| .5 | −2 | 1.02, 1.2 | 5.02×10⁻¹⁰ | 1.84×10⁻¹⁰ |
| −1 | 3 | 1.02, 1.18 | 7.00×10⁻¹⁰ | 4.65×10⁻¹⁰ |

All errors decrease from q=10³. Repeating at 95 and 110 decimal digits, with log steps 10⁻²⁰ and 10⁻²³, agrees to the printed precision. Suppressing only the A-dependent shift square at A=1,B=−1 and y=(1,1.1) produces kinetic error 1.32×10⁹. This control tests sensitivity to the constraint solution. Finite wave numbers here check consistency of a formal principal reduction. No physical cutoff is inferred. Both elapsed time and spatial wavelength use metric units. A fundamental metric with the same records is allowed.

Run bash replay.sh under the parent dependencies.

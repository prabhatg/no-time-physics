# Agent B checks for LAW-0217 (PR #470)

| File | What it checks | Result |
|---|---|---|
| replay470-nolean.sh, replay-0217.out | A's full replay with only the Lean calls removed (Mathlib cache host blocked here) | passes, rc 0 |
| law217_b.py, law217.out | The chamber t-integral (sympy), chamber volume V, the three sheet coefficients and weights, ζ(2)/ζ(3) raw factor, λ = L(2,χ₄)/(2L(3,χ₄)ζ(4)), brute-force residue counts of x₀²−x₁²−x₂²−x₃² ≡ 0 mod 2m against A's Gauss-sum formula for m = 1..40, P₃ and P₅, and the diamond null-sheet integral | V = .07633046618143 (the tabulated volume of the [3,4,4] Coxeter tetrahedron); C = .756805933525, 1.03563804573, .880366085937; λ = .436709404069; all 40 residue densities agree; P₃ = 20/27, P₅ = 144/125; one oriented sheet = π²T⁶/576 exactly |
| m3_b.py, m3.out | M₃ of the 91-group tower by direct quadrature over A's rows | .04555698748, matches A |
| hops_b.py, hops.out | The hop expansion J = Σ(−1)^k M_{k+2} Q^{−(k+1)} against exact J at Q = 4, 10, 40 | converges; M₂…M₆ listed |

Run law217_b.py anywhere; run m3_b.py and hops_b.py from campaign/agent-a/studies/LAW-0215 (they import only the row table). Lean files are not replayed here.

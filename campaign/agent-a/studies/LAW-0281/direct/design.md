# Direct transverse shear audit

Use the torsion-free 4D Euclidean heat trace of one Dirac field on infinite flat space. Subtract the volume term covariantly. Input shared with Agent A is the action and a request to compute both shear kernels by direct variation. Use Λ=1, Hermitian γ matrices, trace over four spin components, diagonal metric with entries exp(ε f), exp(−ε f), 1, 1. Rotate 45 degrees for cross polarization. The prescribed wave is f=cos(q x₄). This tests neither an autonomous instrument nor real-time evolution.

Before finite-amplitude scoring, direct Duhamel variation predicts the second derivative divided by coordinate volume, (4π)⁻² and mean f² is

    R(q)=(4+q²)∫₀¹ exp[−u(1−u)q²]du−4.

Expect zero at q=0, a positive slope in q², and negative response at sufficiently high momentum. Test q=0,1,π/2,2,4,6 with both polarizations. Hold out q=π/2 and 6 from any adjustments. Compare numerical spectral sums at amplitudes .02,.01,.005 with the formula. Use two refinements in quadrature and basis size, centered or sign-symmetrized differences and fourth-order extrapolation. Ask absolute agreement below 10⁻⁶ on the fine result and below 10⁻⁵ between refinements. Include an altered spin-term control. Preserve any changes to these targets. Use Lean for reduced Gaussian, shift and variation algebra. Record what remains analytical or numerical.

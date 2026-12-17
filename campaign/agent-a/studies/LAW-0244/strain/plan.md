# Adversarial protocol

Test the [LAW-0243 two-strain proposal](../../LAW-0243/optical/bi.md) in a synthetic, passive, undamped harmonic medium at zero wave vector. Internal reviewer given the proposal and earlier parent files. Use one ionic x, three gapped hidden electronic coordinates y, all mass normalized. Fixed electric boundary. Internal strain enters the potential as

    2V=|ε|²+κ(x−p·ε)² + Σ H_i (y_i−h_i x−s r_i·ε)²

with s=±1. H=(101,201,301), h_i=.01, κ=1+Σ h_i² H_i/(H_i−1), p=(1,−1+δ), δ=10⁻¹⁰. Squared angular frequency z in units of the lowest pole. Trace drive ε=f(1,1). Set each row r_i=(R_i/2,R_i/2). Choose Σ h_i R_i=0, Σ h_i R_i/(H_i−1/4)=0 and Σ h_i R_i/(H_i−1)=κδ. No random inputs.

Predict opposite signs give unequal line strengths (zero vs positive) despite matching the two ionic strain derivatives, all relaxed, ion-frozen and fully frozen stiffness entries, the total inverse spectral moment, fixed-strain Hessian and optical response to a common output operator, and both driven ionic responses at z=1/4. Require exact equalities in rational arithmetic. Test the held-out discrimination at z=3/4 for both ionic output and dynamic stress, compare with exact direct elimination. Evaluate the added precision and a non-cancelling ionic calibration p=(1,0). Explicitly test whether the frozen hidden budget per axis is below 1 and bound the ambiguity by a gap inequality. All coordinates and frequencies require external calibration. No actual crystal assignment.

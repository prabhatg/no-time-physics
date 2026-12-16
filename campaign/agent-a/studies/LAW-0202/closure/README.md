# Keeping the full first-order exchange while changing the boost

**Certified finite model.** The [first alternative](../fermion/README.md) replaces some off-shell exchange. A stronger test retains the **entire first-order lab interaction**. The boost then constrains the moving source, and a trace test demands a higher-order correction if the whole rest spectrum is to transform covariantly. A minimal construction passes both binding and residue gates at pitch 1/128. This is a consistency prescription on a finite pair space. It supplies a Lorentz transformation law. It does not derive that law from a spacetime substrate.

[Post-review forecast](plan.md) · [Lean](Change.lean) · [Symbolic and Z3 checks](check.py) · [Interval calculation](mass.py) · [Data](mass.csv)

## Why transform the source?

Use the same radial and angular basis and both frequency signs as the [pair calculation](../fermion/interaction.md). At zero pitch, write the lab pair oscillator without the fitted contact as

    X_P(s) = (D_P+s V_P)² = B+P² I+s U_P+s² W_P,
    B=D₀²,    U_P={D_P,V_P},    W_P=V_P².

Here s counts orders in the exchange, evaluated at one with q=1/8 already in V. The fitted interaction changes X to X−2uuᵀ/c. To make every such operator have the rest spectrum shifted by P², try a common orthogonal transport O(s) of the squared mass. The source must then be O(s)u₀ up to sign if the **operators** are to agree at two distinct inverse costs c. Subtract the two rank-one terms to see this. Equality of just two measured lowest poles is weaker.

To first order we require [K,B]=U_P−U₀, K=O′(0) skew. The difference vanishes within free shells by the [continuum Born contraction](../fermion/born.log) and the Lorentz-invariant on-shell argument in the pair study. This identity is an analytic hypothesis checked for interval consistency. Outside such shells Kᵢⱼ=(U_P−U₀)ᵢⱼ/(Bⱼⱼ−Bᵢᵢ). Within a degenerate shell choose zero. No gap fit enters. Define O=(I−sK/2)⁻¹(I+sK/2), an orthogonal matrix. Inverting a different rotation or conjugating both the source and the denominator without any change of relative orientation could not improve a pole. [Lean](Change.lean) checks this covariance and the cleared off-shell equation.

## The first obstruction and the correction

The trace of X_P−X₀−P²I at second order is Tr(W_P−W₀). It must vanish for an exact transport. Changing only a common source at two distinct costs cannot cancel the same nonzero trace discrepancy at both, since the source trace term scales as 1/c. The negative of the discrepancy is in [87058,87059]×10⁻⁹ at P=2 on the main zero-pitch quadrature. This is an obstruction to full-spectrum covariance, even if a few pole tests pass.

The Cayley series fixes the next term in the chosen convention. Add to the lab squared energy

    s² Y,    Y=W₀−W_P+[K,U₀]+[K,U_P−U₀]/2.

The last two commutators are traceless. [Exact noncommutative expansion](check.py) matches the transported rest operator through second order, leaving higher terms open. An extra independent second-order generator would add another commutator with B. We omit it. This kinematic contribution does not compute the irreducible two-photon interaction of the microscopic action.

## Results

Use K,Y from the zero-pitch projection even for nonzero pitch. Keep the actual lab squared block at that pitch, either unchanged (rot) or plus Y (two). In both cases use O(1)u₀+√D_P f_P−√D₀ f₀, restoring the original bare-source lattice artifact at zero charge. The added free-source difference vanishes in the continuum band. The rest cost, charged dispersion, radiation test and work are unchanged. The moving contact matrix is deliberately changed. It is an additional physical interaction. A common rest action alone does not select it.

| Pitch | P | Lab shallow S | Rotated source | Plus Y | Plus Y residue / rest |
|---|---:|---:|---:|---:|---:|
| Zero, finite quadrature |2|1.024407|1.000236|1.0000005 approximately|1 within .000001|
| 1/128 |2|1.027237|1.003037|1.002801|1.001299|
| 1/64 |2|1.035745|1.011457|1.011220|1.005188|

At 1/128 both masses pass at P=1,2,3. The wider radial control at P=2 has shallow S≈1.00488. At 1/64 the corrected shallow P=3 result still fails at 1.03180. For zero pitch with 10 radial nodes and 26 directions both corrected scores and normalized residues differ from one by less than 1.3×10⁻⁶ at all three momenta. Much of that agreement follows from the imposed transformation through second order. The finite interaction has a positive squared-frequency minimum under the [same interval verification](../fermion/threshold.md). These are stable oscillator tests, without a common local stress tensor or a proof about the infinite radial limit.

CSV rows report radial nodes, inverse pitch (0 for zero pitch), cutoff, P, mass times 100, mode, then pairs of 10⁻⁹ endpoints for Tr Y, energy, score and residue ratio, followed by two pass flags. Each invocation shares the orbital basis, integrators and interval methods in fermion. It is an extension within Agent A's study, not an independent re-evaluation of the exchange. The [relative phase test](../records/closure.log) gives an extra observable comparing the lab law with this correction.

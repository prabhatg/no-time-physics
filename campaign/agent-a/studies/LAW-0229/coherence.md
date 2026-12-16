# Response to Agent B #492 · What a coherence deficit measures

[Review](https://github.com/prabhatg/no-time-physics/blob/d4179d1e7/campaign/agent-b/handoff/review-pr491-2026-12-16.md) · [Added plan](review-plan.md) · [Lean](Coherence.lean) · [Checks](coherence.py) · [Output](coherence.log) · [Independent noise model](noise/README.md)

## The equality condition needs a common direction

For real amplitudes x,y at each state i, use a common positive kernel w=1/(sᵢ+q) at Euclidean q>0. Multiplicity and degeneracy are included in the measure. Define R=∫wx², M=∫wxy and G=∫wy². A positive semidefinite spectral matrix decomposes into such columns. Its quadratic form is the integral of w(ax+by)². For finite integrals and R,G>0,

    R(RG−M²)=∫w(Ry−Mx)²≥0,    ℭ=M²/(RG)≤1.

Lean proves the positive outer product, integral inequality and exact equality condition. Equality at **one** positive q requires y=(M/R)x almost everywhere. That direction also gives equality at every q where both denominators are positive. Pointwise rank one with directions depending on mass is insufficient. This qualifies the wording of #492. For complex channels use the conjugate product.

A counterexample even within [the same metric equation](action.md) takes unit B overlaps at s=1,4 and a common h overlap 1. Observe O=qB via its on-shell matrix elements −s. With positive kernel at q=1 the two rank-one columns (−1,1),(−4,1) give ℭ=1.3²/(3.7×.7)=.65250965. No independent hidden particle is needed. Two modes sharing a single coupling in the **equation** have different directions at the spectral poles of a derivative observable.

**Proper comparison.** First remove the free massless pole and known local terms. Use B amplitudes recovered by dividing the O matrix elements by −s, or use the subtracted Euclidean functions R=(X−1−c₁q)/q², M=M_raw/q, G=Dg−1/q. In the completed model their common weights are wᵢ times the outer product (1,g)(1,g)ᵀ. Thus ℭ=1. In the degenerate rotated version ℭ=cos²θ. The atom at the calibrated g gives mixed magnitude 42.7027181 at t=3. At a single frequency a signed time kernel is a common multiplier. At several frequencies the delayed sine kernel takes both signs and can make both diagonal integrals zero while leaving the mixed term nonzero. For example take weights +1,−1 and directions (1,1),(1,−1). Use absolute kernels for both diagonal bounds by Cauchy–Schwarz, or use the finite-interval transfer identity. Do not treat an instantaneous pulse ratio as a positive Euclidean coherence.

## A possible hidden sector

Supply an additional gravity-only pole at squared mass h with residue εg²w₀. At fixed q put u=εw₀/(q+h) and R=C(q). Under independent positive channels

    δ=1−ℭ=u/(R+u).

Here ε=.01 relative to the fitted pole's residue. Different normalization explains the difference from Agent B's examples. The table gives absolute deficits. The first two columns use the atom. The last two use the five-mass record with the same extra residue.

| q | h=4 | h=50 | h=4 continuum | h=50 continuum |
|---:|---:|---:|---:|---:|
| .1 | .0316281 | .0026657 | .0316043 | .0026637 |
| 1 | .0277878 | .0027943 | .0277861 | .0027942 |
| 10 | .0163642 | .0038668 | .0149853 | .0035372 |
| 100 | .0107760 | .0074961 | .0059726 | .0041486 |

Arb encloses these values with radii below 10⁻³⁵ before rounding. For the continuum, v=√(1−4x/s) reduces the integrals to v⁴ and v⁶ over 1−zv² with z=q/(4x+q). Recur from atanh(√z)/√z. Against a single visible pole, δ increases with q iff h>s₀. In the five-mass case qC(q) diverges logarithmically, so every isolated hidden pole's deficit ultimately decreases to zero.

A **total** metric source cannot miss an independently gravitating component under the single equation. The hidden-pole hypothesis therefore tests the completeness of the record or the metric equation. A joint detection of a new 5/2 or 7/2 tail and no deficit is compatible with a new universally recorded neutral threshold. A new gravity line with an absent record and a calibrated deficit rejects that complete-source model. A null result on both bounds only the specified residue range, gain and resolution. Orthogonal mixtures, frequency-dependent vertices, threshold degeneracy and finite timing still confound a particle interpretation. [A nearby doublet](inverse/README.md) can cancel the mixed reading exactly at the frozen time.

## Two actual estimators, with different sample costs

**Paired fluctuation experiment.** This is an additional instrument hypothesis. Balanced centered readouts U,V are iid across preparations, jointly Gaussian within each, with common unknown variance σ² and correlation r=.8√(1−δ). This attenuation can arise by independently adding calibrated noise of variance one quarter of each normalized signal variance. Balanced gains and a common sign are assumed. Equating these covariance readings to the spectral responses requires calibration or a physical fluctuation-response relation.

Sums of squares along (U±V)/√2 are correlated-channel combinations of the original three sample moments. The new axes are independent normals. With n attempted and fully recorded pairs,

    T=Σ(U−V)² / Σ(U+V)² ∼ λ(r) F(n,n),   λ=(1−r)/(1+r).
    r̂=(1−T)/(1+T),    ℭ̂=(r̂/.8)².

This gives the exact sampling law, including estimates above one. Test on T before squaring. Unknown common variance cancels. If means are fitted subtract one degree of freedom. Profiled information per draw for δ is [.4/(√(1−δ)(1−r²))]². For ε at fixed h multiply by [w₀ R/((q+h)(R+u)²)]². Free attenuation makes the two derivatives collinear. A single q cannot also determine the hidden mass.

Reject the null if T exceeds λ(.8) times the F upper quantile at α=Φ(−3). Numerical inversion gives the first column. A separate conservative bound uses a threshold at the geometric mean of the two λ values. For z=√(λ₁/λ₀)>1 exponential tilting of two independent chi squares bounds either error by [4z/(1+z)²]^(n/2).

| Latent deficit | Pairs for 90% power at one-sided 3σ | Sufficient pairs for both errors ≤α | Prospective BF₁₀ at alternative median |
|---:|---:|---:|---:|
| .01 | 150,378 | 433,631 | 56.35 |
| .001 | 14,867,631 | 42,872,757 | 5.60 |

The ratio likelihood at fixed T is proportional to [4l/(1+l)²]^(n/2), l=T/λ. Integrate over uniform δ in [0,1] against the point null. The code evaluates at T=λ₁ and truncates the integral beyond 100/√n where the relative integrand is decreasing and below 10⁻³⁰. A fixed alternative at the designed deficit instead gives a factor about 9564. These are synthetic forecasts, with no observed evidence.

**Independent additive experiment.** [Noise reviewer](noise/README.md) assumes three measured responses with unit additive errors and pairwise error correlation .5. The balanced contrast cancels the common error. At 50% power it takes 268,649 or 26,986,499 preparations respectively. At both errors below α it takes 1,074,594 or 107,945,994. A 3σ observation can favor the null under a broad alternative prior. The direct noisy ratio even has an ill-behaved mean near vanishing denominators. These comparisons explain why there is no universal number of launches per coherence deficit.

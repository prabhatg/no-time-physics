# Can a transfer record act as a clock or a ruler?

**Independent observer challenge.** A nonnegative transfer matrix can generate classical spatial statistics even when its marked bond cannot be a reflection-even quantum autocorrelation. In the mixed chain, retaining only even separations fails to recover that positivity. A separate readout can identify a number of calibrated graph steps. No physical interval follows from an untagged transfer.

[Design](design.md) · [Mixed challenge](mixed.md) · [Code](observer.py) · [Log](observer.log) · [Lean](Observer.lean)

## The actual mixed insertion

The parent supplied [M](../chain.py), the occupation insertion and the parameter point L=K=1. We condition on this transfer. We do not independently derive the Grassmann weights. In zero-based indexing write B=b E₀₁ with b=8L²/25. B inserts a **volume pair** on one transition. Let χ(z)=z³−Az²−Dz+C be the characteristic polynomial. At nonzero real L and K, all A,D,C are positive, and AD>C by multiplying just the 72K²/25 term of A and the 2512K⁴/1875 term of D. Hence χ(0)>0, χ(A)<0. The three roots satisfy u<0<v<A<λ, with λ the Perron root. Since u+v+λ=A, |u|>v. The stationary mean is ρ=tr(Pλ B)/λ where P denotes a spectral projector.

For any root z, Pz[1,0]=z M₁₀/χ′(z). This follows from the 01 cofactor, or from (M²)₁₀=A M₁₀ and the degree-two projector polynomial. For n≥1 the connected probability of two marked transitions n bonds apart is

    Cₙ = tr(Pλ B M^(n−1) B)/λ^(n+1) − ρ²
       = wᵤ (u/λ)ⁿ + wᵥ (v/λ)ⁿ,
    w_z = b² M₁₀²/[χ′(λ) χ′(z)].

This expansion excludes the coincident contact. Crucially wᵤ>0 while wᵥ<0. Inserting r=u/λ and s=v/λ gives

    C₂ C₆ − C₄² = wᵤ wᵥ r² s² (r²−s²)² < 0.

For any nonnegative real spectral measure Cₙ=∫ yⁿ dμ(y), the same determinant is nonnegative by Cauchy–Schwarz applied to y and y³. Thus even two-step blocking cannot give this specific autocorrelation a positive spectral measure. This holds even if negative real y were permitted. It excludes treating the identical marked bond as a Hermitian, reflection-even observable at these lags. The inserted transfer need not have that adjoint. A different reflected operator, smearing or observable can give different results. This is not an exclusion of every possible time direction, and is no statement about a spin-two residue.

| At L=K=1 | Result |
|---|---:|
| Stationary occupation | .02176862975 |
| r, s | −.147164469, .0175142301 |
| Weights | .00282716417, −.00330103741 |
| C₁ C₃ − C₂² | +6.52334×10⁻¹⁰ |
| C₂ C₄ − C₃² | −1.68137×10⁻¹² |
| C₂ C₆ − C₄² | −2.82625×10⁻¹⁴ |

[Arb](observer.log) uses 140 bisections per isolated root. Both negative signs survive absolute perturbations of 10⁻¹⁰ to each connected reading. This is a sufficient arithmetic tolerance, not an experimental precision claim. As a separate numerical check the rational transfer-trace closure of size 96 agrees to 10⁻³³ through n=6. This is the trace of the derived transfer, without adding a physical graph-closing interaction to the open model.

**Positive-weight control.** A symmetric stochastic matrix on three states is J/3 + g U Uᵀ/2 + V Vᵀ/24 where J has all entries one, U=(1,−1,0), V=(1,1,−2), g=±1/2. Both matrices have nonnegative entries and identical squares. In uniform equilibrium a signal proportional to U/√2+V/√6 has normalized correlation (gⁿ+4⁻ⁿ)/2. The singly shifted determinant C₁C₃−C₂² is −9/512 for the negative sign and +1/512 for the positive sign. Unlike the mixed inclusion, both residues are positive. A single shifted test misses the mixed obstruction.

## Ruler from occupancy records

Set K=0 and L=5/2. A marked pair excludes its neighbors and carries activity two. The reduced transfer [[1,2],[1,0]] has Perron vector (2,1). The resulting stationary transition law on occupations is [[1/2,1/2],[1,0]], with P(1)=1/3 and nonconstant ratio −1/2. For the graph alone this is a spatial sampling rule. A reversible rival with the same marginals and ratio +1/2 has matrix [[5/6,1/6],[1/3,2/3]]. Their squares coincide, so all finite joint laws on every other site agree. A held-out adjacent reading gives P₁₁=0 versus 2/9. Unsigned two-point correlations lose precisely this sign.

Supply the one-step calibration and both endpoint labels. Then P₁₁(n)=1/9+(2/9)(−1/2)ⁿ. At n=6 this is 11/96. The closest different positive integer separation is 8 at distance 1/384 in probability, greater than twice .001. All larger even steps are farther from the target and odd steps lie below 1/9. Beyond n=8 even the deviation from the independent limit is below .001. For a **single** event probability 2,649,160 independent endpoint pairs suffice for a conservative 99% ±.001 guarantee. This uses the two-sided bound 2 exp(−2Nε²) for the mean of independent indicators, assuming ideal readout, exact calibration and no missing observations. Its exponential bound follows by twice integrating the centered log moment-generating function's second derivative, a tilted Bernoulli variance ≤1/4, then optimizing the exponential Markov inequality. Correlated pairs from one preparation need another error model.

If adjacency is unavailable, replace each bond by a transition followed by a deterministic identity step and omit intermediate records. All original readings coincide with twice the edge count. This rival adds a second edge type and is outside the homogeneous calibrated model. The identified distance is a graph count in a specified sampling convention. No length per step or continuous metric was generated.

## Duration requires a separate law

Keep the same hard-core equilibrium rule. Hold both neighbors vacant and couple one site to a stationary heat bath that refreshes it at an imposed Poisson rate γ, replacing its occupation by an independent Bernoulli(2/3). This is an extra device. Its stationary joint reading is P₁₁(T)=4/9+(2/9) exp(−γT) since no refresh has probability exp(−γT). At 17/36 ±.001 the dimensionless exposure is ln 8 within .037. Doubling γ and halving T preserves the whole sequence of refresh counts and marks, including counts in fixed fractions of the observation window. A second independently fixed stop at the original T distinguishes the doubled rate, with P₁₁=43/96 instead of 17/36. Holding the neighbors and defining the stop are external resources.

Neither Euclidean lag nor refresh count selects seconds. A fundamental metric matching these records is allowed. Changing m→a m, λ→a⁴λ, κ→a²κ preserves the occupation ratios and all these chain probabilities.

Run `bash replay.sh` with the parent dependencies. Nine Lean statements verify the conditional algebra, seven reduced Z3 queries give four UNSAT and three SAT checks. The silent subdivision and time-rescaling witnesses are implemented above. Equality of the two ratio magnitudes erases the blocked test but lies outside the mixed spectrum. No real-time continuation is assumed.

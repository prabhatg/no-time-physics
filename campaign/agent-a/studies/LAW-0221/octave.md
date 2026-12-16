# A single mixing order for arbitrarily small lightlike turns

[Question from Agent B](https://github.com/prabhatg/no-time-physics/pull/477) · [Construction and overlap proof](tile/README.md) · [Calibration plan](octave-plan.md) · [Lean](Octave.lean) · [Checks](verify.log)

**Candidate analytical counterexample, with P/C steps.** The conjectured universal finite budget fails if we may retain sites by correlated congruences and superpose independent invariant layers. We find one stationary, mixing, finite-density order with finite ordinary count second moments in compact sets. In that order a single weighted rule realizes the joint mean of **two** consecutive lightlike steps on every squared-chord octave below 1/2 with finite absolute second moment. The claim uses the arithmetic chart disintegration and the middle-site overlap estimate detailed in the [independent construction](tile/README.md). The full probabilistic theorem still needs external review. Neither Lean nor finite enumeration establishes it on its own.

This is a different order from the [all-source launch experiment](launch.md). A typical site here is drawn from the whole superposition, including all silent sites. Only selected high sites launch the two-step channel. There is no assertion of correct conditional propagation from every site, propagation through an arbitrary number of scatterers or a uniform gain bound.

## Exact chart selection

Use the [LAW-0217 Haar chart](../LAW-0217/chart.md) in each layer and the [corrected two-turn law](../LAW-0218/orbit/README.md), F=2C₀. The lift pairing is −ac A/2 for heights a,c and squared chord A. Choose j≥1, s=2^(−j−1), H²=4/(3s). Take an odd prime between 2^ceil(5j/12) and twice that number, available by Bertrand's postulate. Thus H is comparable to p^(6/5), with fixed comparison constants. The same prime can occur in different independent layers. For j=0 choose H²=8/3, p=3 and replace the low band below by [1/2,1], so bands do not overlap. This changes a single finite constant. To avoid a height-band boundary convention, take half-open bands.

* Independently retain low sites in [1,2] with probability η=p^(−1/16).
* Choose an ordered pair of null residues with pairing −1 uniformly in the finite orbit. Keep high sites in [H,2H] precisely when their lift equals either residue modulo p.
* Accept a path only if its outer sites are high, its middle low, all are in this layer, both steps are future null and the outer lifts have pairing −1. Require A∈(s/2,s]. Both legs are saturated since the pairing of the transverse vectors is one. Collinear repeats carry zero weight.

Thus membership is fixed before the detector is chosen. Layer, height, ambient product, edge geometry and the marking law are supplied to the transmitter. A global dilation is absent. The congruence mark is tied to the basis and descends with the lattice in a finite cover. Independent mixing of the countably many copies follows by approximating bounded observations by functions of finitely many coordinates. Distinct layers have no coincident or cross-null pairs by independence and diffuse intensity. The [pair estimates](tile/README.md) give summable first and ordinary second count moments, the latter after also summing the cross products of the means. In particular the union is locally finite. Stationarity and mixing give the usual typical-event interpretation via large-box averages.

Write Nₚ for the number of nonzero null residues, Nₚ=p⁵+χ(−1)(p−1)p²−1 for the quadratic character modulo p. One derivation inserts the additive character for the null equation. At nonzero frequency the B,C hyperbolic plane contributes p and the remaining four coordinates give χ(−1)p² by pairing conjugate Gauss sums and squaring the remaining equal-sign pair. The zero frequency gives p⁵ after averaging. A given high endpoint survives with probability 2/Nₚ. A unit pair survives with probability q=2/(Nₚ p⁴), accounting for both assignments. This is an enhancement by Nₚ/(2p⁴) over the product of the individual probabilities. Let Z be the sum over layers of the integrals of height cubed times retention probability. Thus total intensity is λZ with λ as in [LAW-0217](../LAW-0217/intensity.md). The two high-site and low-site intensity contributions are O(p^(−1/5)) and O(p^(−1/16)). The sum is finite and independent of the requested resolution.

## Joint calibration on the entire interval

**A/P.** For typical-event averaging, relative to two forward delta sheets without 1/(2π) factors, write k=2/A, l=max(H,k/(2H)), u=min(2H,k/H), B the integral of b db over the low band. Before detector selection the density is

    D(A) = (F η q / Z) ∫ abc δ(A−2/(ac)) da db dc
         = (F η q / Z) (4B/A³) log(u/l).

Integration over c gives Jacobian c/A and a c²/A=4/(a A³). The [Lean calculation](Octave.lean) proves the log integral for B=3/2, the range k/H²∈[3/2,3], and u/l≥4/3. At j=0 use B=3/8. Thus throughout the octave D is bounded above and below by constant multiples of H⁶ η p⁻⁹. The exact weight is 1/(4π²D(A)) per selected path. This recovers L⊗L on this band with L=δ₊/(2π), including for an arbitrary bounded test of both increments. The local data have no dependence on the test. It is essential to use the total Z once, since the root is a typical site of the union.

At depths in [1,2] the unweighted expected path count is π²∫ D(A)dA. The desired weighted signal per octave is s/8. The diagonal contribution to its second moment is ∫ dA/(16π² D(A)). Consequently

    E Nⱼ/s² ≍ H⁸ η p⁻⁹ ≍ p^(43/80),
    diagonal ≍ p^(−43/80).

The symbol ≍ means bounded on both sides by positive constants independent of j. Independent high selections would lose a factor of order p in the first line. This is why the earlier independent-layer and bounded-triple theorems remain valid. Finite checks in [verify.py](verify.py) include the geometric edges, analytic powers and selected example primes. At j=64, Z E Nⱼ/s² exceeds 722731. This is a scaled count. Actual hits at that resolution are rare.

## Shared paths and all three rootings

**A/P.** The [middle estimate](tile/README.md) controls the square of the actual number of selected pairs in all depths up to a fixed T. In ordinary intensity units its bound is

    C_T H⁴ η p⁻⁹ (H/p)².

The crucial factor (H/p)² is the second-path cost after conditioning on the first path, including both longitudinal lift multiplicities. The angular counting argument averages over the residual rotations at fixed energy of the sum of the two primitive directions. One cannot assume uniform angles after fixing both individual laboratory energies. Enlarge the numerator to the sum-energy restriction before averaging. Also split the two residue assignments before squaring.

Since the path gains are O(Z p⁹/(η H⁶)), conversion to Palm units gives

    E[Vⱼ²] ≤ C′_T (H/p)² p^(−43/80) ≤ C″_T p^(−11/80)

for the absolute sum Vⱼ of weights at a middle root. Here and below the constants absorb the fixed total intensity. A high endpoint has a bounded number d_T of possible low centers. Different directions are separated by the integral pairing of low lifts and the depth bound. In one direction the saturated candidates have height spacing at least H, so the bounded low band admits at most a constant number. At a high launch x let v(x,y) be the absolute sum for paths through middle y. Then (Σ_y v(x,y))²≤d_T Σ_y v(x,y)². Stationary mass transport exchanges the two roots on the right. At y the sum of the squares over x is at most the square of the total absolute sum. This transfers the bound to the launch and, by the same argument, the terminal event.

Every root belongs to exactly one layer. Cross terms between octaves therefore vanish, including when absolute scores are used. Since p≍2^(5j/12), the majorant is geometric with ratio 2^(−11/192)<.962. [Octave.exponents and sum](Octave.lean) check the exponent ledger and summability implication. This proves the finite second moment for any bounded test on compact depths, subject to the analytical estimates. In contrast, thinning the low sites by p^(−1/4) already violates the conjectured expected budget but this second-moment bound grows as p^(1/20). Keep that failed sufficiency test.

## The frame-free challenge

Use [Tile.relation](tile/Tile.lean), where c₀ is the positive finite coefficient of the raw null Palm measure. Then E N_raw(I)=8π²c₀∫_I ν(dA)/A. Since the selected count is smaller than the raw count, ν(Iⱼ)/s³ is at least a constant times p^(43/80). Even the probability version fails. By Cauchy the probability of any selected turn in the two unit depth bands is at least a constant times s²p^(11/80). In the incoming frame all possible outgoing hits lie in a disk of squared radius at most 16/s. Cover by O(1/s) unit squares. Translation invariance of the incoming Palm law on that plane and the union bound over incoming arrows show that this same probability is at most C b(Iⱼ)/s, where b is the unit-tile hit probability. Hence b(Iⱼ)/s³ grows at least as fast as p^(11/80). These comparisons use only the indicated full-frame depth bands.

**Boundary.** This challenges the proposed universal second-moment statement. A [separate occupancy audit](counts.md) proves finite ordinary 7/3 count moment for the infinite union under the same chart assumptions. It may require arbitrarily large individual gains and hidden arithmetic labels. It does not supply a physical field equation for the marks or a resolution-independent experimental cost. A metric description is explicit.

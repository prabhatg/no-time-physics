# A stable scalar sea and a finite-box trap

**Certified for a finite hard-contact model.** At h=1, adding every allowed virtual charged pair raises the score from **2.104 to 2.283** at the same vacuum-subtracted unit charge mass. Even after fitting the moving charge cost as well, the score rises from **2.074 to 2.248**. Both changes go away from one. This is a new scalar rival. A hard contact replaces the unrestricted cubic bosons of LAW-0197 and the ring is smaller. There is no claim of convergence to those models or to the Maxwell wire.

**Certified intervention.** On the four-site ring, the first nonzero momentum cannot be shared equally by two periodic charges. A seam that allows a balanced split reduces the moving deficit by over 28% in both primary strong cases. The no-sea sign reverses. The full-sea sign survives. A fit to a Galilean or instantaneous scale alone cannot identify the microscopic dynamics.

[Design](plan.md) · [Matched contact](extra.md) · [Moving charge refit](matched.md) · [Seam test](twist.md) · [Intervals](scores.log) · [Twist intervals](twist.log) · [Earlier X=3,5 controls](previous.log)

## Degrees of freedom and calibration

Use four sites at spacing π/4, units ℏ=1, two species of net opposite electric signs and a neutral spin. Each charged rotor has integer occupations −1, 0, 1. Infinite on-site repulsion forbids larger absolute occupations of each species. U raises a rotor with zero at its upper boundary. Both positive and negative charges propagate. d is the sum of the two squared occupations on one site. X,Z here mean Pauli operators. The Hamiltonian is

    H = Σ_i [Δ d_i − h Z_i d_i − X_i − Z_i Z_{i+1}/8]
        − t Σ_{i,s} (U_{si} U†_{s,i+1} + adjoint).

Nearest-neighbor charge transport includes the transition from 0,0 to +1,−1 and its conjugates. Both net species charges are conserved. Each charge polarizes the same dynamical scalar spin. Its finite local state space and the on-site hard contact are independent assumptions. There is no photon cap or cap on the number of virtual pairs beyond the local state space. In the control project onto the minimum total absolute charge in each net sector. For Δ≥h≥0 and 0<t≤1 the density term is positive semidefinite, four spin flips cost at worst −4, sixteen oriented moves −16 and four Ising links −1/2. Thus H≥−20.5. [Lean](Ring.lean) checks edge and bound arithmetic in integer units.

All charge and pair costs subtract the true vacuum once per reservoir. In each model fit Δ using only the rest cost M in net sector (1,0). All eight fits put M within 0.00001 of one. For the primary test take t=5/8. Also try h=1 with t fitted to C₁=√5 to the same tolerance. The latter uses up one additional observation. C₁ denotes a single charge at P=2. The pair in sector (1,1) cannot annihilate into scalar radiation. Its minimum energies are E₀ at rest and E₁ at P=2. The rest and moving separated thresholds are T₀=2M and T₂=M+C₁. On four periodic sites every split of the first momentum has one odd and one even momentum index. Reflection equates the two odd costs, and the nonpositive hopping puts the absolute charge minimum at zero. An extra neutral reservoir carrying odd momentum costs more than either boost increment. Extra even momentum cannot lower those thresholds. This checks independent reservoirs, with no inference of an infinite-volume pole or its spectral weight.

## Binding and the reference scale

Write B₀=T₀−E₀ and B₂=T₂−E₁. Let K=√(T₀²+4)−√(E₀²+4). Compare S=B₂/K to one, Galilean S_G=B₀/K and a separate instantaneous rival S_I. The often-quoted √2 is the **weak-binding limit** of S_G at M=1. [Agent B's 2.2–2.9 range](https://github.com/prabhatg/no-time-physics/pull/431) comes from another instantaneous toy. S_I uses this ring instead. Entries rounded within .001 from certified enclosures in units of 10⁻⁴.

|h|Sea|t|C₁|B₀|B₂|B₂/B₀|S|S_G|S_I|
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|.5|off|.625|2.189|.069|.124|1.790|2.555|1.427|2.809|
|.5|full|.625|2.482|.040|.087|2.189|3.111|1.421|2.823|
|1|off|.625|2.088|.196|.285|1.449|2.104|1.452|2.753|
|1|full|.625|2.389|.101|.161|1.594|2.283|1.433|2.809|
|1|off|.7178295|2.236|.200|.285|1.428|2.074|1.452|2.771|
|1|full|.5588056|2.236|.110|.173|1.567|2.248|1.435|2.799|

**Certified.** All six interacting cases fail the 1% and 10% tests. B₂>B₀ excludes any positive common shell speed for these uncorrected readings, by rationalizing the difference. [Z3](test.py) checks the real inequality, a rival with unequal shifts and the contact bracket below. At h=0 the measured deficits contain zero to within 0.00001, as expected by factorization. The earlier strong uncapped fixed-charge failure and cap-dependent tagged cases remain in [LAW-0197](../../LAW-0197/scalar/README.md).

**Exploratory matched instantaneous rival, certified arithmetic.** Give each constituent the hopping dispersion M+D(1−cos k), D=C₁−M. Fit an attractive on-site contact to B₀ only. In each momentum block this is a rank-one attraction, so its inverse strength is the mean free resolvent. At rest the four denominators are B₀, B₀+2D twice, B₀+4D. At the moving pole the denominators are x twice and x+2D twice. Equating means yields B₀<x<2B₀ and S_I=x/K. The ratio approaches two for shallow rest binding at fixed D due to the doubled threshold degeneracy. This rival misses all six at 1% and all but the weak no-sea row at 10%. In the weak full-sea row B₂ even exceeds 2B₀. Neither an instantaneous assignment nor relativistic binding follows from the scale comparison.

## Balanced momentum challenge

**Certified, exploratory.** Flip the charged hopping sign on the boundary link for both species, keep Δ and t fixed at their primary h=1 values and recompute the vacuum. Charge momenta are now odd in physical units. Two charges of momentum +1 can reach P=2. Two independent one-charge minima at +1 give the exact threshold. [Intervals](twist.log) use 10⁻⁷ units.

|Sea|Twisted vacuum|Twisted B₂|Fraction of periodic B₂|Ratio to periodic B₀|
|---|---:|---:|---:|---:|
|off|−4.01572|.18587|.6531–.6532|.9464–.9466|
|full|−5.28925|.11470|.7127–.7128|1.1358–1.1360|

The full-sea periodic vacuum was −5.52118. This boundary intervention changes the sea as well as the allowed splits. Comparing to periodic rest binding diagnoses regulator sensitivity. It does not remove finite volume. Duration comes from the supplied Hamiltonian phase, distance from the prescribed pitch. A fundamental metric remains possible. A discriminating follow-up would compare twists at increasing size, keeping the same measured mass and moving charge energy.

## Verification scope

- [Proposal](propose.py) uses floating sparse eigensolves. [Verifier](verify.py) independently builds the integer matrix in 10⁻⁷ units using one oriented move and its transpose. A positive vector with all component ratios bracketed proves the extremal energy by diagonal scaling and the variational principle. This checks all periodic net sectors up to sign and species symmetries. Absolute ground states may be taken nonnegative and translation invariant by averaging. For net negatives the projected control is charge conjugated.
- T translates one step and R reflects the ring. In the twisted check T picks up the parity of the charge crossing the seam. [The verifier](twist.py) checks the commutators, RTR=T⁻¹ and T⁴=(−1)^(net charge). Where T²=−1, T interchanges reflection parities with identical spectra and the ±i eigenvalues have equal costs. The real R-even block suffices. In the twisted neutral sector also bound both parities of T²=1 and project an upper witness to T=1. In the odd charge sector every T phase occurs with its conjugate. Bound all R-even states below and project the upper witness with √2 I+T+T⁻¹ onto phases ±π/4. Periodic sector minima bound twisted minima below by replacing amplitudes by absolute values, excluding any charged vacuum competitor.
- For each unnormalized orbit basis Q, W=QᵀQ is diagonal with entries 1 to 4. Let X=QᵀHQ−ref W in integer ticks. Upper bounds use integer or Arb Rayleigh signs at ref+5. For the lower bound approximate (X+3W)/10⁷ by a dyadic Gram product. The exact symmetric residual has row norm below two ticks, so X+5W is positive. Product entries use two base-2¹⁹ digits and binary64 dot products with all partial absolute sums below 2⁵² by the checked row-square bounds. This assumes conventional IEEE dot products. Three floor operations cost less than three units per entry at scale 2³⁸. Integer matrix-vector products are split as needed to fit int64 before final Python integer sums. [Arb](score.py) propagates all energy limits. [Lean](lean.log) checks the listed algebraic implications, with no claim of a formalized spectral theorem.
- Run `bash replay.sh`. This includes all proposals, the independently built periodic spectral checks, the twist extension sharing the verifier, Z3 and Lean. No experimental data enter.

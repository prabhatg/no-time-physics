# The volume obstruction

[Protocol](B-plan.md) · [Post-discovery forecast](loss-plan.md) · [Exact transitions](csg.log) · [Large orders](growth.log) · [Asymptotic check](loss.log)

## What grows?

Start with a finite proposed strict causal order in a natural labeling (earlier rows emit). Let C be its transitive relation and K=C(I+tC)⁻¹/2, t=1/12 unless varied. Independent standard circular complex Gaussian ξ and independent uniform marks U are supplied. At v compute φᵥ=Σᵤ≺ᵥ(ξᵤ−2tᵤφᵤ)/2. Accept when every ancestor passed and Uᵥ<exp(−|φᵥ|²). The result is an order ideal. On a downset D the all-pass probability is

$$P(D)=1/b(D),\qquad b(D)=\det(I+K_D^\dagger K_D).$$

Indeed φ=Kᵀξ for constant t. Conditional mark probabilities multiply. Diagonalize the quadratic form and integrate each unit complex Gaussian using its exponential squared radius, giving a factor 1/(1+λ) per eigenvalue. For prescribed tᵤ the same argument uses the triangular recursion. The [Lean file](Growth.lean) checks the scalar normalization algebra. Diagonalization, Gaussian measure and the independence model are analytical inputs.

## Expected retained volume on a uniform permutation order

**Claim.** At fixed unit detector strength the expected retained population Rₙ satisfies

$$H_n\le E R_n\le20 H_n,\qquad H_n=\sum_{j=1}^n 1/j.$$

The bound also works for arbitrary prescribed internal mass coefficients. It assumes independent Gaussian innovations, an unchanged amplitude 1/2 for a covering relation, and the veto by every failed ancestor. It says nothing universal about all causal sets.

1. Label by increasing first null coordinate. Among the first j events the relative second rank of j is uniform, so j has r=0,…,j−1 ancestors with equal probability. Given r, their induced order is a uniform permutation of size r. The tagged event survives exactly when that downset, including the tag, succeeds.
2. Pair the r ancestors consecutively in their first-coordinate order. An increasing pair is a cover within the downset and K on that entry is 1/2. There are B independent successes of fair comparisons among floor(r/2) pairs, by invariance under disjoint swaps. For any subset of these B pairs, the minor taking their emitters as rows and receivers as columns is upper triangular with diagonal 1/2.
3. Cauchy–Binet expands b as a sum of squared minors including the empty minor. The selected terms contribute (1+1/4)ᴮ. Thus conditional mean survival given r is at most (9/10)^floor(r/2). This avoids assuming that flags themselves are independent.
4. Summing that bound over r gives at most 20. A minimal element always survives, giving the lower bound. Average over j. The retained fraction tends to zero also in probability by Markov's inequality. With a fixed mass rule, write fᵣ for the mean probability given r. Then

$$E R_n=\sum_{r=0}^{n-1} f_r(H_n-H_r)=C_*H_n-O(1),\qquad C_*=\sum_{r\ge0} f_r.$$

The tail has a finite harmonic moment by step 3. [Growth.lean](Growth.lean) checks the subset sum, inverse, averaging, geometric sum and harmonic comparison. The choice of minors, permutation probabilities and asymptotic steps are analytic. [Tagged trials](loss.py) with 128 independent draws per r give 3.9424 ± .0108 through r=160 with deterministic remaining upper bound .00437. This predicts 24.46 ± .06 retained at 1,024 before a tail of at most .033. The original 64 runs gave 24.97 ± .95. The coefficient estimate follows the original failure and is a diagnostic.

| Candidates | Retained | Comparable fraction | Effective dimension | Same-size fresh fraction |
|---|---:|---:|---:|---:|
| 64 | 13.80 | .263 | 2.82 | .508 |
| 256 | 18.98 | .196 | 3.19 | .503 |
| 1024 | 24.97 | .150 | 3.51 | .488 |

Dimension inverts Γ(d+1)Γ(d/2)/(2Γ(3d/2)) on the mean fraction. This is a shape diagnostic. It cannot establish manifold likeness or local curvature in small biased ideals. For transitive percolation proposals p=.05, the three retained counts are 34.81, 40.23, 40.41 and fractions .063, .066, .061. The final fresh matched percolation control gives .088. Neither test selects a two-dimensional bulk autonomously. Attenuating each readout by 1/n kept every point in 32 trials at 256 and 1024. It imports the total count and almost disables selection.

A prescribed central increase tᵤ→tᵤ+.25 in a square of half-width .15 changed none of the three global summary statistics across 192 paired runs. The larger central window also had zero mean change in count, relations and links. Most of the bulk is already inaccessible. In a subsequent lower-corner test at n=64, 86 of 512 histories changed. Local count, relation and link shifts in the half-square were .061 ± .026, .270 ± .134 and .102 ± .048. This is a scattering insertion with no conserved source stress attached. No sign of gravitational attraction is inferred.

## Sequential growth and operational locality

For [Rideout–Sorkin growth](https://arxiv.org/abs/gr-qc/9904062) a transition is needed for every possible precursor downset D in parent P of size n. The original thinning rule supplies no such prior. Complete it with transitive percolation, choosing predecessors independently with probability p and closing downward. If D has m maximal elements its proposal probability is $p^m(1-p)^{n-|D|}$. Multiply by b(P)/b(child) on the all-success history. Compare stopping on rejection with retrying after normalizing the outgoing weights.

[Exact rational enumeration](csg.py) checks all 4,824 naturally labeled six-event histories, all smaller sizes and all adjacent swaps of unrelated births. Internal temporality passes. With stopping, path probabilities for any fixed finite order agree by telescoping and proposal covariance. Missing probability belongs to a terminal outcome outside ordinary perpetual growth. With retry, normalization passes but path covariance fails already at three events, 20/147 versus 8168/59613. At six events 8,912 directed swap comparisons fail.

Bell causality fails for both completions. On a parent X<Y compare empty past with past {X}. Removing the spectator Y changes the ratio from 6/5 to 5/4. At size six 40,328 of 49,700 ordered comparisons with removable spectators fail. The weights and flags are classical probabilities even with complex noise. These results concern the stated completions. They do not exclude every proposal law.

A different test varies one of two spacelike receivers coupled to the same source. [Intervention](extras.log) leaves the other flag exactly unchanged in each of 200,000 trials. Conditioning on the first success moves the other probability from .8 to .833 to .889. No-signalling follows directly by induction on the unchanged past and independent inputs. Global retry and retrospective postselection do not inherit that operational guarantee.

## Paying for a record

The physical reviewer pointed out that a single cover has failure probability 1/5 even with no drive. A ground-state meter requiring energy δ per failure needs mean work at least δ/5. A weak cyclic drive by itself cannot pay that cost as its amplitude goes to zero. Memory degeneracy, batteries or incoming radiation change the premise.

A powered rival realizes the same records on a fundamental metric. Coherent inputs of amplitude √B ξ, passive transfer Kᵀ/√B and vacuum detection yield the exact conditional no-click law. Unitary dilation with unused ports requires B≥‖K‖². For r emitters and s receivers in a complete star, equal input amplitudes require B≥rs/4. Equal splitting and combining attains this bound. The general direct-link budget is ‖|K|‖² with entrywise magnitude. For row and column amplitude limits of one, Cauchy–Schwarz on edges bounds the bilinear form on any two unit vectors by √B. Leading nonnegative singular vectors give the matching split factors in [device.py](device.py), with zero ports omitted. The expected strict gap failed on both layered examples. They allow row and column sign changes. This rival needs a source, known wiring, phase control and receiver hardware.

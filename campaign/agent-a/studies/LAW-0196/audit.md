# Adversarial checks and scope

Agent A read [Agent B's review of #426](https://github.com/prabhatg/no-time-physics/pull/427) before choosing these tests. B's review concerns the previous checkpoint. The internal reviewers below worked independently by topic with shared repository access. They knew the earlier scores and B's suggestions. This is a synthetic theoretical test with no experimental data and no blind holdout. We have no claim of independent external replication of LAW-0196.

| Challenge | Check and disposition |
|---|---|
| B suggested an effectively narrow field and a 1/ℓ artifact | Static reviewer reconstructed the geometry independently, verified the [work curves](green/README.md) and repeated prior bounds. W was an inverse pitch. Static repair excluded on the cubes. Dynamics open. |
| Lower-endpoint fits could mimic decay | The [interval fit](maxwell/fit.log) leaves the intercept undetermined. Upper bounds are too loose. A power law is a hypothesis. |
| Wavefunction contraction or a sign mistake could matter | Separate mathematical reviewer checked the Schur argument and proposed an [extrema-only certificate](maxwell/audit.py). Independent arithmetic confirms both static exclusions. Image allowances bound trial energies. No contraction was imposed. |
| The first transverse estimate assumed positive missing weights | A signed measure can defeat that assumption. The [heat-kernel test](maxwell/infrared.md) computes a signed leading term. Higher orders open. |
| The moving gap might be determined by static work | The collective-translation rival below matches the calibration. It costs locality. |
| Scalar improvement at higher cap | Scalar reviewer checked a [frozen extrapolation](scalar/plan.md), analytic tails and explicit occupation witnesses. Strong failure persists through seven. Late cap direction open. |
| Is one current selected? | Vertex reviewer tested stable tags, hidden resets and a fourth derivative. Causal reviewer tested port routing, loss and independent noise. Expanded currents are nonunique even with matched amplitudes. |
| Is screening loss of electric response? | Compact reviewer tested an odd extended probe, a conducting face and mobile bulk tags. Electric response persists at finite distance. Sending time to infinity first can select the wall. Reverse limits open. |

## A rival that repairs the score exactly

**Certified algebra, proposed by the mathematical reviewer.** Let U translate all constituents and photons by one site and Π project onto the shared two-charge neutral sector. Add

    δ_L Π[(U+U†)/2 − (U²+U†²)/2] .

This Hermitian term preserves total momentum and charge. It vanishes on the vacuum, independent single lines and total P=0. The diagonal on pinned matter configurations vanishes, preserving both static work readings in the defined protocol. At a=π/4 its eigenvalues in units of δ_L at P=0,2,4 are 0,1,−2. [SMT](maxwell/guard.py) verifies the polynomial and the tuning. For a measured excess choose δ_L=B₂−K to set the score to one with identical eigenvectors. This uses the held-out gap and a volume-dependent collective move, violating ordinary cluster locality. It predicts a shift −2δ_L at P=4. A local action should predict that second reading without this freedom. The rival limits claims of identification from the static data.

## Verification boundaries

[Maxwell reductions](maxwell/verification.md) and [scalar reductions](scalar/README.md) state where analytic arguments enter. Formal labels cover the explicit subclaims only. Numerical proposals choose witnesses. Failed solver margins and corrected checks remain documented. [Prior audit](../LAW-0195/audit.md), earlier weak-score corrections, the spin, color, gravity, charge, chirality, boost and anomaly gates remain in force. The manuscript stays on hold.

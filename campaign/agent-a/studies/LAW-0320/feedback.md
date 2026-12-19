# Can the matter change the order?

[Deep review #679](https://github.com/prabhatg/no-time-physics/pull/679) · [Exploratory forecast](feedback-plan.md) · [Evaluator](feedback.py) · [Data](feedback.dat) · [Results](feedback.log)

## Finite positive ensemble

Use three marked patches associated with the links of a four-site open chain. Within each patch, rank points by the first null coordinate. The second is a permutation. The product order has n events, 3 through 7. Sum over all 5,910 permutations across these sizes for each patch. Equal permutation weight at fixed n does not mean equal unlabeled-order weight. Use a truncated Poisson prior with mean parameter 5. Write $I_k$ for comparable pairs containing k open-interval events and use the [two-dimensional discrete action](https://arxiv.org/abs/1309.3403) in the convention $S=n-2I_0+4I_1-2I_2$. The prior weight is multiplied by $\exp(-.05 S-\lambda n)$.

For each patch use $W=n/5$, link length $a=W^\alpha$ and local lapse $N=W^{1-\alpha}$. The three patches carry the [same centered electric Hamiltonian](response.md) with electric weight $Na=W$, N multiplying the dual-volume hopping and the mean incident lapse multiplying the site mass. A uniform species and action scale are assumed. Shift only the middle link by q. Multiply the product of geometric weights by

$$Z_q=\mathrm{Tr}_{\mathrm{Gauss}}\exp[-2(H_q+c_{\rm src} q^2 W_{\rm middle} I)].$$

The inverse temperature is supplied. There is no geometry-dependent subtraction of the neutral vacuum. Since the Hamiltonian depends only on three counts, permutations can be summed first and only 125 count triples require diagonalization per setting. This is a positive thermal ensemble on prescribed patches, not a Lorentzian quantum sum over a glued causal spacetime. Matter changes the marginal count distribution. At fixed n it cannot rearrange the internal interval structure. An independent frozen geometry would give zero response in every column below.

## Sign test

Report the average of q=1 and −1 expectations minus the q=0 expectation, separately normalizing each ensemble. No sampling errors arise from enumeration. Values are floating point. For m=1, α=.5, λ=0 and no contact term the neutral central count is 4.78283 with ensemble standard deviation 1.31745. It becomes 4.33770 at +1 and 4.60256 at −1.

| Change from baseline model | Central count response | Each outside count | Central lapse | Central length | Central cover count |
|---|---:|---:|---:|---:|---:|
| None | −.31270 | −.00573 | −.03240 | −.03240 | −.43524 |
| m=.02 | −.23177 | −.00448 | −.02405 | −.02405 | −.32205 |
| λ=.1 | −.29559 | −.00544 | −.03087 | −.03087 | −.40705 |
| Total count fixed at 15 | −.26795 | +.13397 | −.02754 | −.02754 | −.37675 |
| α=0 | −.32078 | −.01103 | −.06416 | 0 | −.44940 |
| α=1 | −.30332 | −.01050 | 0 | −.06066 | −.41788 |
| Source contact −1 | +.37133 | −.00423 | +.03776 | +.03776 | +.52998 |
| Source contact +1 | −.85964 | −.00714 | −.09024 | −.09024 | −1.17571 |

A smaller expected N means less local proper duration per chosen common coordinate interval **under this lapse ansatz**. At fixed coordinate volume an increase of n increases N for α below one and leaves it unchanged at one. Assigning the same volume to different clock and length factors is underdetermined by counting. Hopping normalization supplies no independent law for gravitational redshift. λ is a tunable volume weight, without an inferred cosmological constant.

**Why the sign is unresolved.** The contact energy is scalar at fixed geometry. It vanishes at zero source and leaves all fixed-geometry gaps, density matrices normalized at that geometry, and fixed-source transition probabilities unchanged. It changes absolute source work. For q=±1 the derivative of the mean central count with respect to the contact coefficient is exactly $-2\operatorname{Var}(n_{\rm middle})/5$. [Lean](Patch.lean) verifies the quotient numerator and sign algebra. Finite differences check the identity to 1e−8. The negative contact is a stress case on bounded counts and bounded applied sources. Stability for a dynamical unbounded source is not assumed. Fixing total count also forces a compensating exterior response without a long-range force.

**Next falsifier.** Build the endpoint charge and its work reservoir into the same physical state space. Compare two implementations delivering equal calibrated work and flux. Hold the neutral calibration fixed. Require a unique opposite-patch response that survives changing the volume cutoff, imposing fixed total count, and gluing adjacent orders. A freely adjustable contact or lapse at this point would leave the proposed gravity mechanism nonpredictive. No Einstein equation, dilaton dynamics, Newton constant or dark-sector inference has been obtained.

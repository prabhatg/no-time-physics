# What could a second instrument see?

## Positive covariance on a single order

Use the [direct approximation](gravity.md) on a finite diamond. The real lower triangular response is $G=-B^{-1}$. The diagonal of B equals −1/D, so the inverse exists for any finite sample. Take $Q=i(G-G^T)$ and $W=Q_+$, the sum of its positive eigenvalues times their projectors. Q is Hermitian and $\bar Q=-Q$. Hence W is positive and $W-W^T=Q$. This is the finite positive-part prescription revisited after [LAW-0192](../LAW-0192/README.md). It is a state choice and does not imply the Lorentz-invariant spectral representation of the mean. It uses the entire diamond, including the future of an early detector.

With N events add $.01(I-\mathbf1\mathbf1^T/N)$ to W. The rival remains positive with the same commutator and identical variance on the normalized uniform probe. For real unit profile v its additional variance is $.01[1-(\sum v_i)^2/N]$. No inversion of the response or uniform calibration can distinguish this change.

[32 new orders](state.py) with PCG64 seeds 303100–303131 and Poisson mean 128 were used at both r values. The script tests positivity and the commutator to $10^{-10}$ and uses independent unit-norm temporal and transverse profiles on each common order. All 32 preparations had both sign regions available in the reported averages. No experimental acquisition is claimed.

| r | Uniform, both | Time split W | Time rival | Spatial split W | Spatial rival |
|---|---:|---:|---:|---:|---:|
| 1.5 | .039154 | .040009 | .049956 | .022658 | .032580 |
| 4 | .016440 | .013151 | .023097 | .006786 | .016708 |

[Raw comparisons](state.log) give seed offsets, N, largest Q eigenvalue, these normalized variances and an early-only gate. Times and directions enter the simulator's mask definitions. The order determines Q after supplying r and the rule. Which state to prepare is another question. No autonomous observer can infer the full positive part from a partial past in general.

## Separate clock and spatial challenges

Use the [registered detector calibration](../LAW-0300/signals.md) and [age and normalization covariances](../LAW-0301/records.md). For the M=17 normalization example the early/late and left/right correlations are both −.9999987. The age example with T=8 and independent counter rate 4096 gives −.49934 and 0. These example settings give contrasts .50066 and .999999 respectively. They are two model examples, with independent calibrations. A matched preparation would need tagged histories, empty windows, a measured response to thinning and checks for shared source noise.

The [BACON frequency-ratio measurements](https://tf.nist.gov/general/pdf/3104.pdf) exceed the nominal 60 ppm instrumental comparison. [NIST dual-comb ranging](https://www.nist.gov/publications/rapid-and-precise-absolute-distance-measurements-long-range) reports better than 5 nm carrier-phase precision at 60 ms, smaller than 30 ppm of a metre. These results characterize ordinary instrument precision. Neither cited measurement supplies the independent microscopic event counter, controlled count-dependent gain or paired masks needed to extract the two predicted covariances. Neither model has a justified detection significance on those data. The lack of such a data channel remains a limitation.

Count timing needs a density or clock rate. The spatial comparison needs independently aligned masks, propagation speed or a reference ruler. Scaling every length and light-travel duration by λ and the event density by $1/\lambda^4$ preserves causal relations, interval count probabilities and these dimensionless records. A fundamental metric remains an alternative even if both readings succeed.

## Particle and sky tests

* The continuum of G ends at mass $.58655214/\ell_k$. A positive mass distribution specifies a two-point function, not interactions. A direct integral of free fields can have stable components. A decay rate, abundance and cold population cannot be inferred. The inverse pole is no dark matter candidate. There is no demonstrated bulk mirror gap, so no mirror relic is counted.
* Matter propagation in the positive continuum has a luminal massless pole. Leading energy-dependent delays for Fermi, CTA and IceCube are zero on that branch. The [1 eV example](../LAW-0301/matter.md) has a dimensionless virtual correction around $7.5\times10^{-55}$ for an assumed ℓk of $2.4\times10^{-35}$ m. There is no predicted atom-interferometer phase or optomechanical displacement without a massive source coupling, trap, state and readout. ℏ converts action to radians by assumption. A clock-to-mechanical-phase transfer still needs independent action calibration and recoil accounting.
* A cold-atom or qubit emulator would need the spinor multiplet, local square interaction, a compensating charge reference, tunable layer coupling and frequency-resolved addition and removal. At g/2=30 the [interface bound](slab.md) is an integrated fraction above .286 within .1 hopping units, with no hardware frequency assumed. No area law or nuclear prediction follows.

The [X calculation](../LAW-0300/signals.md) is unchanged. Under the hot Dirac-partner assumptions the conditional extra radiation is ΔN_eff=.14055 for a CMB-S4 comparison. The exact order-four charge forbids ordinary neutrinoless double beta decay on this branch. The thermal start requirements alone do not imply string formation.

| Breaking scale in GeV | Coupling | Minimum bath start in GeV | Decoupling in GeV | Critical Gμ |
|---:|---:|---:|---:|---:|
| 10¹¹ | .1 | 1.05 × 10⁹ | 5.11 × 10⁸ | 2.11 × 10⁻¹⁶ |
| 10¹³ | .1 | 3.16 × 10¹¹ | 2.06 × 10¹¹ | 2.11 × 10⁻¹² |
| 10¹⁴ | .1 | 4.35 × 10¹² | 2.86 × 10¹² | 2.11 × 10⁻¹⁰ |
| 10¹⁴ | .03 | 1.62 × 10¹² | 1.02 × 10¹² | 2.11 × 10⁻¹⁰ |

Pulsar timing and LISA need a network history to turn each tension into a strain spectrum. No new amplitude prediction. No change to the [eight-summary cosmology comparison](../LAW-0300/joint.md). Relative evidence is 1 for constant Λ, $1.497\times10^{-6}$ for unit-action Poisson, below $4\times10^{-31}$ for the specified D4 prescription, and $1.884\times10^{-5}$ or .1943 for thinning with uniform or log-uniform activity priors.

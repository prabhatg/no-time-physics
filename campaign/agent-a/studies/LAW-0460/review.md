# Review, prior results and decision ledger

[PR 975](https://github.com/prabhatg/no-time-physics/pull/975) had no review or comment at the initial check. [973](https://github.com/prabhatg/no-time-physics/pull/973) and [974](https://github.com/prabhatg/no-time-physics/pull/974) supplied the prior warning. The [first record](https://github.com/prabhatg/no-time-physics/commit/78db4ae52440d3dcd2d2b47e2a310bcb414cc40e) preceded numerical tests. Agent B's [976](https://github.com/prabhatg/no-time-physics/pull/976) arrived during this study and reproduced the pressure solution, pair continuum and dipole radiation rule. It identified the static-mass convention, the older Skyrme literature, and the ordinary wave explanation for the emission ratio. The [second record](https://github.com/prabhatg/no-time-physics/commit/3d749e0b3c0d5d1ca58a522d1ed6d9e53c362a0b) adds B's massive alternative before the new numerical comparisons. This is a retrospective study. No actual observations were blinded. Main carries B's review and an older evidence index. The A checkpoint continues the sequence on 975.

[Screen](prior.tsv) and [builder](prior.py) cover all 459 earlier laws through 458 local summary hashes and [0030](https://github.com/prabhatg/no-time-physics/issues/65) by issue. Forty-one summaries matched the pair and spectral search. These are targeted comparisons, not a rederivation of every prior appendix.

## What earlier laws rule out

|Earlier work|Test carried forward|
|---|---|
|[0171](../LAW-0171/README.md) through [0175](../LAW-0175/README.md), [0394](../LAW-0394/README.md) through [0400](../LAW-0400/README.md), [0435](../LAW-0435/README.md)|An entropy or correlation map does not by itself fix geometry, G or propagation. Here a matched temporal spectrum leaves propagation undecided.|
|[0190](../LAW-0190/README.md), [0201](../LAW-0201/README.md), [0213](../LAW-0213/README.md)|A bound pole needs a dynamical calculation and a speed check. The separable channel gives an exact positive operator rather than inferring binding from one attractive diagram.|
|[0281](../LAW-0281/README.md), [0282](../LAW-0282/README.md), [0335](../LAW-0335/README.md), [0369](../LAW-0369/README.md)|A tuned critical response in one probe can conceal a failed polarization. Here both transverse probes pass in the supplied medium and three extra modes pass too. No dynamical evasion of the covariant stress obstruction in the pion theory.|
|[0287](../LAW-0287/README.md), [0441](../LAW-0441/README.md), [0442](../LAW-0442/README.md), [0443](../LAW-0443/README.md)|Balanced stress and a metric potential have different infrared weights. Tensor constraints, source universality and equal speeds remain independent tests.|
|[0388](../LAW-0388/README.md) through [0392](../LAW-0392/README.md)|A pole plus continuum and a force tail have precedent. Vary channel inertia to break the weight and vary speed to erase the propagating line, even at fixed zero-momentum response.|
|[0451](../LAW-0451/README.md)|Noncommuting gradients can stabilize size. That cost alone supplies no exact pair-space shift.|

## Close the claim that the tested rotations suffice for gravity

|LAW|Retained result|Missing element|
|---|---|---|
|[0452](../LAW-0452/README.md)|Elastic shear|Correct helicity and attraction between isotropic defects|
|[0453](../LAW-0453/README.md)|Conditional area alignment|Unique physical dynamics of a metric|
|[0454](../LAW-0454/README.md)|Rest and tidal contributions separate|Absolute scales and universal gravity|
|[0455](../LAW-0455/README.md)|Internal phase difference|Stable isolated particle and universal spin shift|
|[0456](../LAW-0456/README.md)|Droplet binding or magnetic flux|Local clock after gauging, QCD confinement and strong CP|
|[0457](../LAW-0457/README.md)|Pinned wall response|Support-independent coupling|
|[0458](../LAW-0458/README.md)|Released common wave|Protected zero and internal pressure|
|[0459](../LAW-0459/README.md)|Ordered triplet and finite pressure|Tensor pole and rigid spin transfer|
|0460|Conditional zero-mass quadrupole and positive spectral density|Microscopic protection, two helicities and mass charge|

The literal continuum route is closed within these assumptions. The spectral medium supplies a rest frame and additional canonical degrees of freedom. Its mathematical pole remains useful but cannot be counted as a derived graviton. The previous accounting of 15 supplied numbers, 20 inclusive, one conditional and zero unconditional is carried forward from B. No additional fundamental constant has been derived. Extra spectral and instrument choices are listed explicitly in the report.

## Independence and prior art

[Skyrme](https://doi.org/10.1098/rspa.1961.0018), [Adkins, Nappi and Witten](https://doi.org/10.1016/0550-3213(83)90559-X), [Cebulla et al.](https://arxiv.org/abs/hep-ph/0703025) and the [tensor dominance literature](matter.md) precede the particle construction. [Spin nematics](https://www.nature.com/articles/s41586-023-06829-4) and [chiral graviton modes in Hall liquids](https://www.nature.com/articles/s41586-024-07201-w) illustrate how matter supports collective quadrupoles. Neither measures our proposed edge response. The contribution here is a paired set of diagnostic calculations for this project. One matches all zero-momentum response but changes propagation. The other matches one static readout but changes response to a reshaped drive. No priority claim for rank-one spectral theory or composite tensor models is implied.

|Review|Information and objection|Disposition|
|---|---|---|
|threshold460|Given the bare measure, proposed resolvent and difference rule. Independently obtained the residue, continuous density, signed-drive rival and dispersion attack.|Implemented both attacks, including exact discrete matching and second-sheet roots. The unique propagation claim fails.|
|tensor460|Given the Gram, shift and spin hypotheses. Identified the pullback obstruction, extra polarizations, scalar-source suppression and speed relation.|Reproduced analytically in [gravity](gravity.md). The gravitational claim fails.|
|dwave460|Asked to project the earlier action independently after 976. Recovered the coefficient, crossing cancellation and unitarity failure, and located the threshold data.|Checked via [angular quadrature](matter.py) and the original dispersive table. Literal tree saturation fails.|
|Author checks|Spectral continuation, finite matrices, data transcription, numerical uncertainties, algebra and archive replay.|Independent reviewers saw the model assumptions but no final code. None is the project's Agent B. No independent run of this final package is claimed beyond automated verification.|

Lean checks conditional algebra, with the angular bound supplied. Z3 checks exact real consequences and witnesses. The threshold query uses a positive marginal interval for each coefficient. The cubic witness illustrates instability of a tuned local polynomial. Neither prover establishes the field theory, the spectral limiting argument, a theorem of quantum gravity or a statistical detection. No unknown answers or solver timeouts were retained as passes.

## Next lines

1. **First priority.** Look for a microscopic constraint that turns a recorded stress into the double curl of an independent potential. Derive the constraint from allowed replacements and a conserved mobile matter source. Compare the predicted longitudinal static kernel and the two transverse residues before any fit. Stop if the constraint is imposed or the energy charge cannot move.
2. **Independent matter option.** Fix additional chiral terms from other pion channels, then predict the neutral D wave and the total A slope on a common ensemble. Hold back the tensor channel. Do not fit the resonance and call it a prediction.

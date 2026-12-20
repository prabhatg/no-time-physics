# Recovering a conversion probability from a delayed return

[Design](blockplan.md) · [Implementation](block.py) · [Results](block.log) · [Earlier scalar limit](../LAW-0359/independent.md)

**Independent mathematical challenge.** I received the LAW-0359 handoff and its scalar scores, then tested an independent family of scattering matrices. The strongest positive result is a way to infer the desired probability even with other open channels, known unequal ranks and nonreciprocal propagation. It costs a second, bias-reversed interaction and the ability to route the relevant outgoing modes coherently. A detector only reads P, but the routing itself carries channel information. No evidence of a new fundamental interaction follows.

## A trace measurement changes the target

Write $S_{ji}$ for the map from incident block i to outgoing block j in orthonormal flux modes. A uniform input over the $n_i$ modes gives the same-block deficit $d_i=1-\|S_{ii}\|_F^2/n_i$. Test all outgoing modes in i and count every incident preparation. Assume the complete scattering, including any auxiliary loss channels, is unitary. For a fixed input density matrix with trace one, the average over the $n_i^2$ unitary shifts and phases $W_{kl}|a\rangle=\exp(2\pi ila/n_i)|a+k\bmod n_i\rangle$ gives $I/n_i$. Summing over l removes off-diagonal entries and shifting over k averages the diagonal. Coherent or incoherent input populations need not be known to achieve this result, provided they are independent of the settings.

For reciprocal scattering without hidden flux, the Frobenius squares are symmetric. The three measured values $D_i=n_i d_i$ are the sums of the incident edges of a triangle with those weights. Hence
$$
 B_{\rm uniform}=\frac{D_P+D_M-D_L}{2D_P}
$$
if $D_P>0$. With extra channels subtract each input's total hidden outgoing trace weight from its D before applying the formula. A preparation error bounded by trace distance $\epsilon_i$ contributes at most $n_i\epsilon_i$ to the measured trace deficit, by applying the defining measurement bound to the same-block effect. These costs increase with rank. In a bias, averaging the two transposed bias settings symmetrizes the edges. This determines the branch for a pooled experiment with equal exposure, not the directed branch at a chosen bias.

For ranks (2,3,4) the naive scalar formula gives .547483. Rank weighting gives .761242 as does direct uniform illumination. The original pure pump instead gives .816161. In an exact reciprocal rival pair, swap the first pump mode with L and the second with M, or exchange the assignments. Every elastic block is the zero matrix in both devices. Under uniform P both give one half. For the first pump mode one gives zero and the other one. No set of experiments limited to these elastic blocks, even including phases and arbitrary input preparations, can resolve the difference. Another pair of reciprocal permutations, (PL)(M4) and (PM)(L4), gives identical same-mode returns but opposite mixed fractions with one hidden port.

## Changing the measurement to retain the original input

Let $\rho$ denote the actual P preparation, possibly mixed, and let $T=S_{AP}(+b)$ be the map into an accessible block A of rank m. The target is $x_A=\mathrm{tr}(T\rho T^\dagger)$ per incident P. Do the following in independent trials.

1. Isolate the first passage into A. Route it through a fresh random shift and phase W on the m modes. Dump all other outgoing components into orthogonal reservoirs. No postselection on arrival. Use one routed bounce only.
2. Send this amplitude through a reciprocal copy with all time-odd bias reversed. Choose channel coordinates in time-reversed pairs so that the map back to P is $T^t$. This premise includes reversing any relevant pump phases and mode labels. If a stationary device does not satisfy this microreversibility relation the test must price or measure the discrepancy.
3. Record the late P signal through a matched analyzer with effect $\rho^t$. Terminate in all other cases with a zero. A supplied pure mode f requires a matched projection onto $\bar f$. A mixed state prepared as a classical ensemble of pure modes can use a fresh **independent** draw from the same ensemble to set the analyzer to the corresponding conjugate projection. This realizes the average effect even if the mixing probabilities are unknown. An arbitrary hidden quantum state does not come with an apparatus able to transpose it.

The same average over W sends $T\rho T^\dagger$ to $(x_A/m)I$. The mean per-preparation echo is therefore
$$
 e_A=\mathbb E_W\,\mathrm{tr}[\rho^t T^t W T\rho T^\dagger W^\dagger\bar T]
 =\frac{x_A}{m}\mathrm{tr}(\rho^t T^t\bar T)=\frac{x_A^2}{m}.
$$
The last trace equals $x_A$ by transpose and cyclicity. The positive square root of $m e_A$ gives $x_A$. Apply this twice to L and M to obtain $x_M/(x_L+x_M)$ when the sum is positive. No assumption about how much **other** flux is lost on the first scattering is needed. Unobserved loss inside A or an unfaithful return path does matter. The derivation only uses linear amplitudes and matched mode preparations. A passive classical wave network with square-law detection gives the same identity.

The rule uses a single-excitation subspace with an empty apparatus apart from the prescribed preparation, or linear classical fields. The charged modes must be routable without measuring their occupation, including any partner radiation needed to preserve coherence. The selected modes must belong to a common superselection sector. The return delay, absolute gain, path isolation and directional mode convention are independent inputs. A fully destructive output species measurement could make the routing itself an unnecessary cost. This test predicts its result on separate trials without reading individual conversion labels.

## What defeats the reconstruction?

* **Unknown populations correlated with readout.** For the two-mode swap, P labels of equal weight give $x_M=.5$. Independent analyzer settings give $e_M=.25$. Reusing the incident label gives $e_M=.5$ at identical input and analyzer marginals. At $x_M=.1$ the same substitution gives .1 instead of .01. With an independent but imperfect analyzer differing by operator norm at most $\epsilon$, the error in $e_A$ is at most $x_A\epsilon\|T\|_F^2/m$.
* **Wrong bias or omitted randomization.** Without reversal, let U be the actual return map. The echo measures $x_A\mathrm{tr}(\rho^t U U^\dagger)/m$. The first (2,3,4) example gives true x=.156041 but reconstructed .272529 with unchanged bias, .200632 with no mixing, and .171075 with an unpolarized analyzer. Across 192 synthetic unitaries the predicted twirl, mixed-state echo and wrong-bias product all pass $10^{-10}$. The closed trace rule was tested separately on 128 reciprocal maps made by $S=UU^t$.
* **Bandwidth.** A broadband coherent return with a shared constant reflector can interfere destructively. Two equal amplitudes with a relative phase $\pi/2$ have unit incident conversion and zero echo because the round trip doubles that phase. For energy-incoherent averaging with equal weights, probabilities (.2,.8) and $(\sqrt{.34},\sqrt{.34})$ have the same mean square .34 but different means .5 and .583095. To avoid a driven frequency converter, resolve sufficiently narrow energy bins, repeat the experiment separately, take square roots **before** integration, then combine with independently measured incident weights. At fixed m the excess of the root-mean-square over the mean is the within-bin variance divided by their sum when positive. A sub-bin pole requires finer resolution or an independent variation bound. General mixing of distinct energies requires work and phase standards. No unlimited energy support is assumed.
* **Mode count and access.** A dark sector outside the two selected outputs drops out of their conditional ratio. A dark direction **within** a nominal output or unknown rank spoils the conversion estimate. The first-pass species filter must be certified independently. A device only returning an unclassified mixture of L and M cannot implement this rule.

## Statistical price

For a design point use the earlier effective reference $x_L=.434251859564,x_M=.355288683409$ and m equal to 3 and 4. These are illustrative input strengths, not predictions of the test device. A passive unitary embedding exists by choosing one unit-norm P column with these two squared projections and a remainder in P, and completing an orthonormal basis. Assume each delayed click is Bernoulli, gated independently with gain in [.94,.98]. Allow a shared additive error of .0005 and total contamination of at most .001 in click probability, including thermally occupied trials. This is a bound on contaminated records. It needs a separate occupancy or dark-run calibration. It cannot be deduced merely from a mean bath temperature.

For N trials per output use the joint 95% Hoeffding allowance $\sqrt{\log(80)/(2N)}$. Subtract or add that amount and .0015 to a nominal click probability $.96x_A^2/m$. Divide respectively by .98 or .94, clip to [0,1], and take the square root. To allow an additional coherent perturbation of RMS amplitude at most .01 before inefficiency, enlarge that square-root interval by .01 on both sides by the triangle inequality. Multiply by $\sqrt m$, clip to [0,1], then propagate the adverse corners into the branch. The following are planning intervals with frequencies at their means. No synthetic random counts were selected.

|Trials per arm|Ordinary errors|Including coherent error|
|---:|---:|---:|
|10,000|.32579–.54807|.29962–.57080|
|100,000|.40507–.49175|.38057–.51499|
|1,000,000|.42619–.47312|.40204–.49659|

At 1,000,000 trials per arm, ranks 300 and 400 or the [earlier loaded weak pair rates](../LAW-0359/bubble.md) give the uninformative interval [0,1]. When no conversion is possible the branch is undefined. This method exchanges a closure assumption for coherence, routing, independent preparation and rare-return statistics. It does not derive the unit of time, length, interaction strengths or an actual detector response.

# A detectable clock axis without a selected future

**One interacting Euclidean ensemble permits two different assignments of temporal response.** After a choice of continuation, the retarded signal is bounded away from zero at one step. The same two labels taken on an equal-time slice have zero commutator. The equilibrium data do not select which algebra describes interventions. A separate clock-free test recovers grid lengths from neutral free correlations. The improved sprinkling reader passes 90% return but fails the precision gate.

[Design](design.md) · [Arrow extension](arrow-design.md) · [Axial comparison](axis.log) · [Original transfer](response.log) · [Independent geometry](geometry.log) · [Sprinkled test](ruler.log)

## What an active experiment could distinguish

Use the nearest comparator U(1) Wilson action at β=2 and unit-charge scalar at m=.1, h=.25. All claims about continued dynamics here assume a positive physical transfer, one of its thermal traces and a Hermitian field operator. They exclude any improved measure that fails this condition. Gauge projection preserves the commutativity of invariant multiplicative observables on the same slice. Use real and imaginary quadratures of Fourier observables as a sum of Hermitian autocorrelations.

For a transfer with period T≥4 the equilibrium spectral decomposition gives

$$
K_j(E)=\frac{e^{-jE}+e^{-(T-j)E}}{1+e^{-TE}},\qquad
C_j=\int K_j\,dw,\qquad R(t)=2\int\tanh(TE/2)\sin(Et)\,dw,\quad t>0.
$$

Here w≥0 totals C₀. Pair opposite transitions in the trace, with the sum of their populations in w and their difference in R. Static components at E=0 contribute no commutator. The source couples as −fO. Integrate R with the normalized delay distribution κ exp(−κt). Its sine factor becomes κE/(κ²+E²), so

$$
2\min(\kappa,1/\kappa)(C_1-C_2)\le\chi_\kappa\le C_0 .
$$

Indeed, with x=exp(−E), K₁−K₂=x(1−x)(1−x^(T−3))/(1+x^T)≤E exp(−E)tanh(TE/2), and exp(E)≥1+E² by the cubic Taylor lower bound. The rate-dependent fraction is at least min(κ,1/κ) times E/(1+E²). A nonzero contrast therefore forces a response even if the probe rate is unknown. The sign is robust to changing the rate, but the apparatus still has to implement a waiting law.

On the shared 8³×12 histories, the first star (1,1,0) of transverse sine curls gives κ=1 lower estimates .09120 and .09280. At three nominal errors down both stay above .086 and each start stays above .083. The (1,2,3) polarization pair gives .07419 and .07515. We use the maximum standard error from contiguous blocks of 16, 32 and 64 samples, combining starts with no block crossing the boundary. Neither equilibration nor joint coverage follows.

### Instantaneous impulse, a follow-up after scoring

For a one-step impulse the sine can change sign. After inspecting early moments I searched for linear envelopes. [Arb](response.py) verifies the following for all E≥0 by adaptive intervals on [0,8]. Beyond 8, K₁≤2 exp(−8) and the left side is at least −1.

$$
\tanh(TE/2)\sin E \ge a K_1-b K_2-c .
$$

At T=12 the triples (8,10,1.08) and (26,84,1.29) give lower estimates for R(1) by integrating and multiplying by two. For the first pair of modes the pooled estimates minus three block errors are .1353 and .1532. On the second star both pooled lower estimates stay positive, but one cold-start lower endpoint is −.01635. Retain this failure. Arb certifies only the spectral inequalities. Statistical uncertainty, bias and transfer assumptions are separate. These are inferences from imaginary-time moments, not pulses observed in real time.

### Same labels, incompatible responses

The previous Fourier observables extend in three directions. For a clean comparison of axes, use a source restricted to the common z,t plane. Here t is the name of the period-12 coordinate. Select the sine of the zt plaquette, Fourier transformed only in that plane with normalization 1/√96 and labels (±1,±1). Average conjugate quadratures and the two signs. Keep x,y fixed before averaging over translated copies. In this test **either x or y can be the transfer axis**. Both have period 8. The compact action, measure, boundary and source are the same under their exchange.

The (8,10,1.08) envelope holds also at T=8. For a pair of planes one label apart, [the estimates](axis.log) are

| Choice of continued axis | C₀ | C₁ | C₂ | Lower estimate of R(1) | After three errors |
|---|---:|---:|---:|---:|---:|
| x | .10209 | .02790 | .00872 | .05145 | .03516 |
| y | .10209 | .02747 | .00852 | .04865 | .03085 |

Both starts separately retain positive lower endpoints. The paired difference between the two lower estimates is .00280 ± .00766. When comparing the **same displacement in x**, the x reconstruction interprets it as one unit of real delay after continuation. In the y reconstruction those planes are simultaneous and their equal-time commutator vanishes exactly. A fixed physical source and detector could distinguish these protocols only once a map from Euclidean labels to physical interventions is supplied. The alternatives exchange which operations are simultaneous. These are not contradictory predictions for one already specified protocol. A period, probe state or background clock could break the symmetry. This example constrains an inference of time from passive records; it does not reconstruct a clock or a unique real history.

### Arrow in unaveraged interacting records

A two-point autocorrelation would build in reversal symmetry. Instead take the signed cubic J=mean[(Aₜ−Aₜ₊₁)³] of A=cos F on each spatial plaquette at fixed spatial site. Average over sites, T=12 and the three planes. Reversal negates each history's J exactly. A change of integration variables reverses the equilibrium field records while leaving their measure invariant. A nonzero sample asymmetry tests preparation and sampling.

[Observed](arrow.log) J is −2.98×10⁻⁵ cold, +2.40×10⁻⁵ hot and −2.89×10⁻⁶ pooled, respectively −1.51, +.92 and −.17 nominal errors. Neither orientation is picked. Monte Carlo sweep number does not count physical duration. A recording device starting with available blank memory can break the symmetry. Its preparation, work and reset have not been derived. A pre-existing metric and time orientation remain compatible.

## A separate spatial test from neutral data

In the trivial connection take one complex Gaussian scalar, nearest and improved free kernels of LAW-0185 on a side-five four-torus. Hide all point labels by random permutation. Wick factorization gives normalized connected intensity correlations Nᵢⱼ=|Gᵢⱼ|²/(GᵢᵢGⱼⱼ). The inverse of either massive kernel has positive entries by its hopping series. Taking the **entrywise** positive square root and then the matrix inverse recovers the precision up to constant normalization by translation invariance.

[The decoder](geometry.py) knows dimension four. It takes the eight strongest off-diagonal couplings at each vertex. The improved free symbol has factors 2/3+(1/3)cos p, so each additional off-axis step replacing a zero multiplies the coupling by 1/4. Both graphs recover all 2,500 undirected edges. Opposite edges of every elementary square and opposite neighbors of a vertex identify a common direction. Deleting one direction leaves layers; their quotient is a cycle. Sum the four squared shortest cycle offsets. Both decoders recover all 390,625 ordered squared distances including the coincident ones.

This is a **relative Euclidean metric inside a specified model class**. It can be restricted to spatial layers after selecting an axis. Unknown positive gains G→DGD preserve every normalized reading. An unused shear g₁₂=.5 preserves unit edges while assigning squared lengths 3 and 1 to (1,±1). The reader assigns 2 to both and sees equal intensity correlations. Requiring that the metric govern an isotropic action would expose that shear. Exact free neutral moments, a single-channel Gaussian rule, a topology and an orthogonality postulate do real work here. Interacting gauge phases, a connected four-point cumulant or measurement noise can spoil the inversion. This test does not fix an absolute spacing or decide whether the recovered lengths were fundamental.

## Sprinkled ruler and a problem with relative loss

Use the [LAW-0185 lens](../../LAW-0185/meters/README.md) on unrestricted incomparable pairs in the same 3+1 diamonds. For each tip use the four counts shared, X-only, Y-only, neither. Add 1/2 per cell. Invert the normalized lens for each side. Combine the two lengths by inverse estimated variance using a multinomial delta method and a centered difference of 10⁻⁷ per cell probability. This weighting neglects covariance between sides. Clip to [0,1] in units of tip duration. The smoothing removes empty-cell failures but produces catastrophic relative errors for some short lengths.

**Why full return can be ill posed.** Write u=(L/T)². In an interior patch near a nonzero null separation the pair density in u has a positive finite limit. At fixed count there is positive probability that every other point is unrelated to both marks. This persists as u→0. Any count-only reader reporting a fixed positive length on that record pays squared relative error of order 1/u. Its population mean diverges logarithmically. This applies to the smoothed all-return reader, even if a finite test misses the tail. A zero report avoids this particular divergence but is an uninformative failure. Selecting uniformly among incomparable pairs in a finite history reweights the pair law by a bounded factor for fixed size.

**Veto.** Reject records compatible with either timelike ordering. X preceding Y would imply no X-only past and no Y-only future. Require at least one counterexample to this inclusion and at least one to its reverse. This is an order operation. Near the light cone, moving the later mark to null separation requires a displacement ≤T√u. A witness against this orientation must lie within a thin cone shell of volume O(√u) in the bounded diamond. A union bound gives at most O(N√u) acceptance at fixed count. In 3+1 the pair density in u is bounded also near coincidence by the radial Jacobian r²dr=(r/2)du in T units. Bounded output then has finite accepted relative risk. Poisson averaging preserves this bound because count moments are finite. No 10% guarantee follows.

| Test on 1,536 pairs each | Old return / RMS relative | Smoothed return / RMS | Veto return / RMS |
|---|---|---|---|
| Original 24 histories | 85.29% / 22.11% | 100% / 54.23% | 93.03% / 20.78% |
| New 24 histories | 83.46% / 21.24% | 100% / 44.35% | 91.73% / 23.12% |

The [veto](ruler.log) passes the return target but misses precision. On new histories with neither overlap count positive it returns 96 of 122 with 47.27% RMS. With at least five common marks on either side it returns 1,076 of 1,136 with 17.35% RMS. For L/T below .1 it returns 23 of 50. Median relative error on all veto returns is 10.52%. Absolute RMS worsens from .0864 to .1192. The 64 draws per history share a geometry. These are descriptive scores. No physical drive enters the estimator, though the dimension, flat preparation and reference interval remain inputs. An absolute length unit and an emergent origin remain unidentified.

## Verification

Run `bash replay.sh` in this directory with parent dependencies. The script regenerates the 8³×12 subset from the field team's sampler and magnetic projection. To reuse generated data pass their absolute directory containing the two .obs, .bin and .magnet triplets. [Lean](Reading.lean) checks eight reductions. [Z3](guard.py) checks algebraic implications and witnesses. The spectral assumption, equilibrium and incidence-tail arguments remain outside the proofs. The sampler, projected fields and prior marked pairs are shared. The axis probe, interval envelopes, neutral geometry inversion and veto are separate implementations. The impulse and axis extension followed the original scores.

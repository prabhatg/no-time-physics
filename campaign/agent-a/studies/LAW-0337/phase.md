# A changing order without an embedding

[Registration](phase-plan.md) · [Sampler](phase.cpp) · [Chains](chains.dat) · [Blocks](blocks.dat) · [Summary](phase_stats.log) · [1,800 hosts](orders.dat) · [Field response](induce.md)

## What is sampled

Intersect two permutations. Relabel by the first rank, leaving a permutation p. Relations are i<j with p(i)<p(j). The discrete base measure is uniform on those permutations because every p has N! labeled lifts. Abstract posets with different numbers of realizers need not have the same weight. No coordinates or metric enter the simulation. The restriction to two orders is itself the assumption of a two-dimensional causal class. The Monte Carlo step number has no interpretation as the age of a universe.

Use [Glaser, O'Connor and Surya, equations 1, 2, 17 and 18](https://arxiv.org/pdf/1706.06432). Their action for interval multiplicities $N_k$ is

$$S=4εN-8ε^2\sum_k N_k[(1-ε)^k-2kε(1-ε)^{k-1}+\binom{k}{2}ε^2(1-ε)^{k-2}].$$

Terms with zero combinatorial coefficient are omitted, including at ε=1. Use the real measure $\exp(-β S)$. At one temperature the random-swap and adjacent-swap proposals have symmetric forward and reverse probabilities. An adjacent exchange can change an interval size only for a comparable pair touching the two neighboring ranks. If both swapped points are interior or exterior to the first-coordinate range, the total interior count is unchanged. In the increasing orientation, count the link between them and one extra interior element on intervals from shared predecessors to the upper member or from the lower member to shared successors. The implementation uses this difference and checks the complete action, relation count, inverse permutation and links by cubic enumeration every 200 rounds. A change in one rank can be performed in either realization.

A Metropolis step transports unnormalized mass proposal × min(old weight,new weight), equal both ways. The same holds for adjacent temperature exchanges of two configurations with product weights. Alternating exchange parity preserves the product target, with no reversibility claim for the composite sweep. Lean checks these balance identities. Adjacent transpositions generate every permutation by removal of inversions. Finite β has strictly positive mathematical acceptance probability and the kernel has self-loops. Z3 rules out a nonconstant invariant Boolean marking for N=3,4,5 and constructs one if the last slot is frozen. Connectivity does not imply good finite mixing.

## Calibration and failure

x denotes $βNε^2$. The forecast uses the two-term empirical expansion, with quoted parameter errors combined in quadrature assuming zero covariance. It is not a direct error bar on each published data point. The simulated peak maximizes the chain-mean of $β^2\mathrm{Var}(S)$ with a local three-point interpolation. The lowest ESS refers to action at the common peak. SE is across three individual peak positions. Entries with trapping are diagnostics.

|N|ε|Forecast x|Measured x ± SE|Peak heat capacity|Min ESS|Full ladder round trips|
|---:|---:|---:|---:|---:|---:|---:|
|30|.5|1.007 ± .093|1.127 ± .002|101|38|46|
|50|.5|1.268 ± .061|1.266 ± .045|435|17|0|
|80|.5|1.415 ± .045|1.746 ± .182|933|4|0|
|50|.25|1.432 ± .070|1.416 ± .023|583|26|0|
|50|1|1.186 ± .058|1.184 ± .076|232|8|0|

The control reproduces ordering fraction .498–.501. For ε=.5 the link fraction rises from .147 to .450 at N=30 and .077 to .450 at 80. All five end actions decrease. The peak sharpens with size, but the **strict calibration fails**. At 30 the forecast misses by 1.29 nominal σ even though the three runs agree. The fit omits higher powers and its covariance is unavailable. At 80 the random, bilayer and mixed starts peak at 1.747, 1.119 and 1.407. The spread, low ESS and absent round trips diagnose metastability. Even at 50 the central agreement is insufficient to claim convergence. Extending the equilibrium prediction to a new theory would be premature.

Uniform weight gives no transition. At the four smeared calibration points the frozen heuristic scores are 56.58 for the published curve and 1706.45 for using ε=1 at the same β. Fitting one extra overall scale gives 1.123 and penalized 28.58. This is a sensitivity analysis dominated by the failed N=80 point. No evidence for changing the published parameters follows. The unsmeared scan at its own β is an extrapolation. For the next test, require overlap of both energy basins via multicanonical sampling with independently frozen weights. Exclude a shift in the peak unless ladders cross repeatedly and the separate initializations converge.

The warm .4 ladder position has action ESS above 1,400 per run for ε=.5. The [field test](induce.md) is reported as a conditional diagnostic after these mixing checks. Poor support under reweighting gives a second, independent failure. The algebraic normalization counterexample needs no equilibration. An added constant cosmological energy λN drops out of every normalized fixed-N measurement. Supplying .294 or .233 Planck lengths changes no such ratio. A volume-changing move and an independently specified prior on N would be required.

## Time and distance

Null rank midpoints in [−1,1] give t=(u+v)/2 and x=(u−v)/2. The generator supplies both rankings. For a synthetic comparison assign independent uniform order statistics on [0,1] to both rankings, then normalize. This is the conditional metric assignment of a uniform sprinkling at β=0. For β positive it is a chosen rival. The exact average uniform-axis variance is $1/[6(N+1)]$. Add the squared sum or difference of the two midpoint biases, each midpoint minus its expected order statistic. This gives the exact conditional prediction used in [rank.dat](rank.dat), refining the rough leading estimate in [the protocol](rank-plan.md).

At N=80, uniform RMS timing and spatial errors are .06457 and .06441. At the warm point they are .06256 and .06486 versus conditional .06435 each. All six paired RMS tests pass the 10% finite-size check. Neither improves the earlier .0260 and .0193 on larger hosts. Squaring both [0,1] coordinates preserves every relation and raises warm errors to .3590 and .1241. Counts and two orderings give dimensionless rankings. Marginal uniformity, normalization, axes and physical units are supplied. No unique duration or distance follows. A fundamental metric is compatible.

## Data layout

The [sampler](phase.cpp) makes 38.4 million local proposals including burn-in. Every production observation contributes to 100-round block summaries. The individual sequences are not retained. The first 2000 rounds are discarded. blocks.dat has five successive groups in table order, then chain 0–2, block 0–59 and increasing temperature index (increasing β). Columns are mean S, S², links, links² and relations. chains.dat gives N, ε, chain, index, β, local and upward swap acceptance, ladder round trips, integrated autocorrelation and ESS for S and squared centered S. Autocorrelation here is one plus twice the sum of consecutive lag pairs until the first nonpositive pair or lag 1500. [phase.dat](phase.dat) gives N, ε, β, x, S, heat capacity, link fraction, link susceptibility Var(links)/N², ordering fraction and five independent-chain SEs. orders.dat gives N, β, ε, chain, sample and zero-based p. The [analysis](phase_stats.py) also retains N, β, chain, sample and the two squared errors each for uniform, warped and analytically expected assignments.

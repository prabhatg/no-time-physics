# Shared arrival noise in the mixed order

[Protocol](plan.md) · [Mass extension](mass.md) · [Lean](Shared.lean) · [Checks](check.py) · [Log](check.log) · [Replay](replay.sh)

**Independent audit.** A single Poisson bulk can be reused at all timelike steps. The first moment survives overlap of alternative histories, and the second moment has an explicit compact-window bound accounting for their shared events. The result is for chart-rooted launches and smeared readout. A universal propagator available at an arbitrary site would have a stronger requirement.

## Mean and noise

**A/P.** Use the [mixed proposal](../hybrid-plan.md), the hard chart and independent Poisson bulk of intensity ρ>0. Fix a chart launch and condition on the chart. Let C bound both regular interior kernels P and E in modulus up to laboratory depth T. Assume gate and test moduli at most one for the entire history. Each regular transfer terminates on a subsequent bulk point with a factor 1/ρ. A launch branch either starts directly with the regular P kernel, or first uses a calibrated chart null arrow and continues via regular −E kernels. Write B for one plus the sum of absolute null weights out of the launch through depth T. It is uniformly bounded at fixed T by the [saturated packing estimate](../../LAW-0217/chart.md). All kernel and insertion factors for each path must be functions of its own sites and externally prescribed fields. Adjusting any weight to the realized number of bulk neighbors would need a different proof.

For a chain of j regular arrivals the available integration volume is

    Vⱼ(T)=(8π)ʲ T⁴ʲ/(4j)!.

Indeed one future increment of time t supplies ball volume 4πt³/3, and iteration against Vⱼ₋₁(T−t) gives the formula by elementary beta integration. In one bounded cone the number N of Poisson points is Poisson with mean ρV₁. Given N they are independent uniform points. Summing over ordered distinct j-tuples multiplies their uniform integration by E[N(N−1)…(N−j+1)]=(ρV₁)ʲ, by direct summation. Strict causal times ensure no repeated vertex. Thus each regular factor's 1/ρ cancels its integration density exactly. Finally average over chart launches using the calibrated Palm sheet. This proves the intended joint means for the prescribed path sectors. Factorization of arbitrary observations of other bulk points was never assumed.

Define

    F(C,T)=Σ Cʲ Vⱼ(T)=(cosh x+cos x)/2,   x=(8πC)^(1/4) T.

The absolute transfer sum V has conditional mean ≤B F(C,T), by summing the nonnegative majorant. For two histories, sort their r common bulk events by time. No inconsistent ordering or common-event permutation survives. Each common arrival in the joint factorial expansion costs at most C²/ρ, as it carries two weights but one intensity. Between these shared events each private history is a causally ordered chain. Its volume after summing over all possible lengths costs at most F(C,Δt), dropping the terminal restriction that it must reach the next common event. For the first gap one may enlarge the available duration to start at the original launch even if a chart arrow came first. The final gap ends at T. Private chains factor after the shared vertices are fixed, as coincidences in their continuum integral have measure zero. Their interleavings are already integrated over both time variables, with no extra binomial coefficient.

[Shared.combine and gapProduct](Shared.lean) prove Π F(C,Δt) ≤ F(C,T) by the trigonometric addition laws when the gaps total T. Integrating the shared chain now gives

    E[V² | chart] ≤ B² F(C,T)² F(C²/ρ,T).
    Var(Y | chart) ≤ B² F(C,T)² [F(C²/ρ,T)−1].

Here Y is the signed or complex path sum and variance uses squared modulus. In the second line the r=0 term cancels against the squared conditional mean. Absolute convergence follows from the first bound by nonnegative expansion, then licenses the signed calculation. This accounts even for paths with a common prefix, common suffix, or repeated splits and reunions. The bulk variance falls at least as fast as 1/ρ at fixed C,T. Variation of the conditional chart mean remains in the full variance.

**C.** For independent fresh bulk realizations at one fixed chart, Chebyshev gives 95% confidence for error ≤.01 B F(C,T) with ceil(200000 [F(C²/ρ,T)−1]) launches. This is an envelope tolerance, which can dwarf the true signal. For C=1, T=1 and ρ=1 the bound gives 212580. For T=2 it gives 4180535. Reusing one bulk for every launch does not give this guarantee. No trials were conducted.

## Exact overlap control

**A/C.** Take just the regular paths with one or two arrivals and constant positive gain c per leg before dividing by ρ. A single shared site y=(t,x) can be the sole arrival or have a private predecessor or successor. These private volumes are a=π(t²−|x|²)²/24 and b=π(T−t)⁴/3. Over the launch cone their integrals both equal V₂. Two shared arrivals force identical pairs. Therefore the raw variance is

    c²/ρ ∫ [1+c(a+b)]² d⁴y + c⁴ V₂/ρ²,
    ∫ (a+b)² d⁴y = 46π³ T¹²/467775.

[Exact radial integrations](check.py) verify these constants. At c=T=ρ=1 the variance rises from 1.04720 for one arrival to 1.12858 for the sum. Counting independent histories would lose shared-site terms. The 1/ρ law alone is only a large-density statement for this two-step channel.

## A physical noise control and a failed extension

**A/C.** At zero field and unit squared mass take the exact free P and E=0. Use only the timelike interior integrated up to T. Its signed kernel is −g(σ)/(8π), g(σ)=Σ(−σ/4)ʲ/[j!(j+1)!]. The mean is 1−cos T−T²/2 by spatial integration, equivalently integrating the retarded zero-momentum response sin t minus the null term t. Its variance is ∫g²/(64π²ρ) over the same cone. The [Arb calculation](check.log) uses the moments Iⱼ=∫σʲ, I₀=V₁ and Iⱼ₊₁/Iⱼ=T²(j+1)(j+2)/[(j+5/2)(j+3)] by radial beta integration. For T≤2 the order-20 alternating series error is ≤1/(21!22!), with at most three times this bound on its square.

| T | Mean | Variance × ρ | Relative variance × ρ |
|---:|---:|---:|---:|
| 1 | −.04030231 | .00155212 | .955579 |
| 2 | −.58385316 | .02057157 | .060348 |

Deleting an independent half of bulk points and recalibrating doubles these variances, also checked algebraically with Z3. A gate deleting only selected timelike contributions biases the mean. A detector vetoing all timelike arrivals sees zero in this control. Even at infinite density, accepting only the direct Wilson sheet cannot produce the negative number above.

An independent bulk source almost surely has no exact null partner in either population by diffuse product intensity and countable exhaustion. Hence a rule restricted to actual null edges for the light-cone term **fails after swapping the source type**. A bulk-to-bulk version that keeps just the interior can still pass the last table. A test of the causal delta separately, or gating the first edge versus later ones, distinguishes the roles. Neither a positive quantum state on the order nor a source-independent microscopic action follows. Duration, lengths and density use supplied laboratory geometry. A fundamental metric remains possible.

Six Lean declarations use Mathlib 4.19.0. The continuum path expansion, factorial reduction, physical identification and sampling assumptions are analytical outside Lean. An initial redundant tactic and algebraic simplification were corrected before replay.

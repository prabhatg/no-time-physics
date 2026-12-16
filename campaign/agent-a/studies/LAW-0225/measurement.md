# When coherence survives a hidden copy

[Protocol](plan.md) · [Additional tests](followup.md) · [Matrix evaluator](quantum.py) · [Scores](quantum.log) · [Lean](Pulse.lean) · [Solver checks](certify.py)

## The observable

Label the central and exterior source paths by Zₛ=±1 and the two meter rails by Zₘ=±1. Choose signs so that local phase corrections leave U=exp(−iχ ZₛZₘ/4). This Ising interaction is an assumed coherent extension of the [null pulse](pulse.md). Local rotations and basis calibration are explicit resources. In the initial product of positive X eigenstates the ordered moments XX, ZY, YZ, XI, IX are 1, sin(χ/2), sin(χ/2), cos(χ/2), cos(χ/2). These predictions refer to separate measurement settings.

Every separable state satisfies |XX|+|ZY|≤1 by the two local Bloch disk constraints, Cauchy and convexity. [Pulse.separable](Pulse.lean) checks the product inequality. At χ=π/3 the coherent value is 1.5. A fixed symmetric mean metric gives a product state with zero mixed signal after the stated calibration. Dephasing the source in Z preserves ZY but gives XX=0. Nonzero ZY alone fails to certify entanglement. A different coherent interaction could also give 1.5. For comparison see the earlier gravity-mediated entanglement proposal of [Marletto and Vedral](https://arxiv.org/abs/1707.06036). Our distinction concerns a specific null-source response and a reversible rival.

## A private intervention and a lower bound that survives erasure

Run a separate trial with the meter prepared on one of the two rails m. The source is balanced. The incident source and hidden system may be correlated. Draw the rail privately after incident preparation, or make a secret fair interchange before the crossing and label data by the **physical** rail. In a Z-preserving meter interaction, dephasing the initial meter in Z does not affect the conditional Z statistics. The private interchange makes both input diagonal blocks half their sum. Without it a pre-correlated input at half coupling exactly spoofs the source quadrature. The explicit [controls](quantum.log) give .5 before and .25 after the interchange at χ=π/3. Random assignment protects the incoming state only. It does not prevent later communication.

Allow the source plus hidden system any common trace-preserving recovery independent of m. This includes an inverse controlled operation. Purify the common input. Relative evolution for the two meter choices has eigenphases in an arc of width

    W = gχ(1+B/E).

Indeed, the operator for the angularly integrated null momentum has spectrum in [0,E+B] by [positivity of the annular weight](pulse.md), and the relative interaction exponent is gχ times this operator divided by E. This requires commuting source-profile branches or an equivalent relative spectral constraint. There is no bound here on arbitrary meter-dependent interactions. Added rail-only phases do not change the arc width.

For W≤π center the arc. The real part of the overlap is at least cos(W/2). For any binary output with conditional positive probabilities a,b, Cauchy bounds this overlap above by √(ab)+√[(1−a)(1−b)]. The associated classical fidelity squared plus (a−b)² is at most one. A common recovery followed by readout is just one binary effect on the input to that recovery. Hence

    |S| = |a−b| ≤ sin(W/2),       S=E[m Yₛ].

[Pulse.arc, contraction, distinguish, exclude and budget](Pulse.lean) check the finite spectral and scalar steps. For W>π use the trivial bound one. Inverting on the principal branch, a positive lower bound s on |S| requires B/E≥2 asin(s)/(gχ)−1. Negative limits are vacuous. This implication holds also when W>π. If the rail bit is communicated to the recorder, an ordinary conditional rotation can produce any S. The proof specifically requires a single recovery and measurement independent of that bit.

### A full visible-channel rival

Prepare an extra carrier in an exterior rail. A controlled permutation maps |s,0⟩ to |s,s⟩, route both through the crossing, then apply the inverse permutation. At g=1/2 and B=E the two phase factors on this code multiply to exactly the original controlled phase. The spare carrier returns to its initial rail. The [matrix check](quantum.py) compares the complete isometry on all four input basis columns, hence also arbitrary inputs entangled with references. It is a copy of an orthogonal path label, not a duplication of an arbitrary quantum state. The peak hidden-resource bound is saturated. All private gains and final measurement bases leave this rival intact. A local phase adjustment can compensate a rail-independent offset if the parked mode is given another convention.

In flat exterior coordinates the return gate can only operate after the two alternatives can reach a common event. Visible recombination usually requires the same causal access. Neither delaying the basis choice nor checking final visibility excludes this route. The rival adds interactions at preparation and return beyond a strictly decoupled invisible Maxwell field. A remote irreversible record, or a proved absence of the return interaction, is a stronger physical constraint.

## What the reverse measurement adds

With no source-controlled recovery and a fresh meter, the source off-diagonal conditioned on m is multiplied by exp(−im gχ/2). A unitary on hidden systems alone cancels by invariance of the partial trace even for an initially correlated source. This is checked on 30 mixed examples. For nonzero coherence the ratio of the two off-diagonals has phase −gχ modulo 2π. An external phase range is needed. Vanishing visibility gives no ratio.

Allow instead a common recovery controlled by the source path, leaving its Z label unchanged. The following additional result assumes a *pure conditional phase representation* after purification, a fresh coherent meter, and calibrated local phases. Write α for half the discrepancy between the target and candidate χ. Let x,y be unit conditional hidden vectors. In a sign convention related by complex conjugation, put xₘ=exp(imH)x and yₘ=exp(imH)y. Let W₀ be the relative recovery between the two source paths, with spectrum up to an overall phase in ±β, 0≤β≤π/2. The target conditional coherences after removing the candidate visible phase are

    ⟨xₘ|W₀|yₘ⟩ = V exp(imα),
    ⟨x|exp(2iH)|x⟩ = U exp(−iα),   ⟨y|exp(2iH)|y⟩ = U exp(iα).

Here V and U are source and meter visibility, respectively. Subtract the centered scalar cos β times the common phase from W₀. The residual operator norm is at most sin β. The scalar cancels in the difference of the first two m readings. Expand their difference using half the sum of the two cross products of sums and differences of xₘ,yₘ. Their vector norms are √(2±2U cos α). Cauchy gives

    V |sin α| ≤ sin β √(1−U² cos²α).

In particular perfect reverse visibility forces sin β≥V at any nonzero sine discrepancy. If the spectrum of H is centered in ±h with h≤π/4, subtracting the centers from both factors in the commutator of W₀ and exp(2iH) also gives V|sin α|≤sin β sin(2h). These are necessary joint restrictions. The separate energy and recovery thresholds alone need not be jointly sufficient for any given physical implementation.

**Sharpness for the stated conditional contrasts when H is free.** Let c=cos α, s=sin α, L=√(1−U²c²)>0. Take H=hZ with cos(2h)=Uc and sin(2h)=L. Set W₀=exp(i b X), sin b=Vs/L. Choose y with Bloch z=Us/L and second component Vc(1−U²)/(L² cos b), using zero for that component when cos b=0. Choose x=Yy. The remaining squared component is (1−U²)(1−V²)/(L² cos² b) in the nonsingular case. [Pulse.feasibility](Pulse.lean) checks the identity. Direct matrix multiplication verifies all 100 prescribed cells to 10⁻¹¹. This construction fixes the listed contrasts and balanced populations. The reversible copy above is the stronger full-channel result. It does not require that an initial pure source survive at the intermediate cut.

## Finite readout

For independent repetitions measure the source X average C and the signed mY average S in separate samples of N. Take C=V cos x and S=V sin x, x=χ/2, after a calibrated source rotation. With independent known efficiency η, assign silence zero and divide the sum by Nη. Except with probability .05, both absolute errors are at most e=√[2 log(80)/N]/η by bounded-variable concentration. The observed lower limit is max(0,|Ŝ|−e). In a planning calculation it exceeds or equals max(0,|S|−2e) on the same event. Angle recovery by atan2 has error at most asin(√2 e/V) if the disk misses zero. This estimate requires the no-recovery phase model. Its absolute scale still depends on the independently calibrated gain.

At χ=π/3, V=.99, η=.8 and N=10⁶ the lower bound on B/E for the half-strength rival is .945526. The relative angle error guarantee is 1.0096%. At 10⁸ shots it is .10096%. With V=.5 the signed signal does not exclude B=0 by itself. The [log](quantum.log) retains all 24 designs, with negative energy limits before truncation.

Per X,Y pair, the Fisher matrix for (x,V) is Jᵀ diag(η/(1−C²),η/(1−S²)) J, J the derivative of (C,S). The reciprocal xx entry of its inverse at V=.99,η=.8 is 1.23973 per pair. At V=0 there is no phase information. Along the exact copy family where all probabilities stay fixed there is no information about the decomposition. No gain in precision can cure that. Outcome-selective retention .953274 and .539679 can fake the signed .5 result from sin(π/12) at total efficiency .8. This spoof covers the signed marginal. An independent calibration is required before using that statistic alone. Unknown systematic error is outside the confidence intervals.

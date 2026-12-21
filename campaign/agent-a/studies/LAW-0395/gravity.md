# The first law and the missing gravitational response

**Result.** The entropy derivative is the modular-energy derivative on every region with fixed support. A nonzero derivative is visible on 32 of 64 regions. All single-port energy readings are exactly blind to it. Even granting a two-port energy and calibrating one physical transition, the next response remains arbitrary. This is a lower bound on the interaction order needed to represent the generator in this code.

## What was already known

[LAW-0175](../LAW-0175/equilibrium.md) needed a spatial-volume constraint and smooth conformal stress to recover the Einstein response. [0176](../LAW-0176/gravity.md) found that a real modular first law on a cut did not identify the required stress. In a small smooth diamond with signature −+++, write $J=4\pi R^4/15$. The earlier fixed four-volume equations were

$$-\delta A/J=\delta G_{uu}+\delta{\cal R}/6,\qquad \delta S_m/J=2\pi\delta T_{uu}.$$

With fixed spatial volume the extra curvature term drops out at leading order. Alternatively, frame differences remove that term and require conservation for the scalar completion. Stationarity $\eta\delta A+\delta S_m=0$ then gives $M^2=\eta/(2\pi)$ for the appropriate modes, in natural units. Neither the ball weighting of stress nor the geometric area variation follows from finite quantum mechanics.

[Lashkari, McDermott and Van Raamsdonk](https://arxiv.org/abs/1308.3716) and [Faulkner et al.](https://arxiv.org/abs/1312.7856) use a CFT vacuum, ball modular generators and a bulk gravitational dictionary. [Dong, Harlow and Marolf](https://arxiv.org/abs/1811.05382) analyze flat spectra in fixed-area sectors. [Hayden et al.](https://arxiv.org/abs/1601.01694) motivate tensor-network models. We use one deterministic finite code, with no continuum or duality limit. [LAW-0173](../LAW-0173/induction.md) already matched the two coefficients by varying a common action. Its 1.326% minimal SM result in the specified reduced-cell prescription is unchanged.

## State and intervention, before using any area rule

Use the [LAW-0394](../LAW-0394/gravity.md) two-branch isometry $V|s\rangle=3^{-1/2}\sum_r |r,r+s,r-s\rangle$ over the ternary field. Encode $\sum_s\sqrt{p_s}|s,s\rangle$ with $p=(3,2,1)/6$. Only the central Schmidt bond is tilted. Keep the leaf code and physical port algebras fixed. No spectral projection is chosen to improve a fit.

A local two-port filter reads $s=x_2-x_1$ coherently. For $v=e_j-e_0$, $j=1,2$, use the diagonal success Kraus operator $F_s=\sqrt{.9(1+t v_s/p_s)}$ and the complementary square root on failure. For $|t|\le.01$ these are contractions, total success .9, and the successful state has Schmidt probabilities $q=p+tv$. Retain the failure flag. On failure the probabilities are $p-9tv$. Discarding the flag leaves the far marginal unchanged. This is a conditional state update with an apparatus and external work. A unitary confined inside a region preserves its entropy. A classical signal is required before using a success-conditioned remote reading.

Let i,j count retained leaves on each side. Any pair recovers the logical label and an independent uniform missing-coordinate register. Any single leaf is depolarized even with a reference. Write $m_i=1$ for i=1,2 and zero otherwise. Decode both sides, trace the environment and count the maximally mixed factors. The resulting spectrum has $3^{m_i+m_j}$ identical degeneracy copies, normalized by this degeneracy, of the indicated logical part.

|Retained majorities|Subsets|Logical part|First-law status for the filter|
|---|---:|---|---|
|Neither|16|Scalar 1|Unchanged, both variations zero|
|Exactly one|32|Diagonal q|Fixed support, generically nonzero slope|
|Both|16|Pure logical pair|Entropy constant but support rotates|

Set $K_0=-\log\rho_0$ on the initial support and measure entropy in nats. On the active regions the exact responses are

$$\Delta S=H(q)-H(p),\quad \Delta\langle K_0\rangle=-\sum_s(q_s-p_s)\log p_s,\quad \Delta\langle K_0\rangle-\Delta S=D(q\Vert p).$$

For positive eigenvalues on a fixed support, differentiating and using $\sum\dot\lambda=0$ gives $\dot S=-\sum\dot\lambda\log\lambda$. The basis-independent trace derivative follows by cyclicity for polynomial functions and approximation of the derivative on a compact positive interval. For degeneracies, diagonalize the perturbation within the block. The [Lean proof](Work.lean) covers the finite differentiable eigenvalue version. On the rotating supports the lost weight is $1-(\sum\sqrt{p_s q_s})^2>0$ for nonzero t. Relative entropy to the reference is infinite there. Assigning zero modular energy to null states would manufacture a pass. No such test is counted.

### Measured in the simulated record algebra

[Direct six-port SVD and reference projections](response.py) · [Results](response.log). For each allowed region the centered derivative at step $10^{-5}$ agrees to $10^{-8}$. No min-cut computation enters these readings.

|Source and transfer, t=.01|Derivative|ΔS|Δ⟨K₀⟩|Difference|
|---|---:|---:|---:|---:|
|Tilt, 0→1|.40546511|.003805456|.004054651|.000249196|
|Tilt, 0→2|1.09861229|.010591276|.010986123|.000394847|
|Flat, either|0|−.000300045|0|.000300045|

Pair 12 measures t from the population shift in sector j. Without refitting, pair 13 reads $s=x_1-x_3$ and gives the same entropy change for both transfers, numerical discrepancy below $10^{-12}$. This prediction relies on the specified operation. With hidden routing, random $X_2$ versus $X_1^{-1}$ jumps with probability ε give identical full pair-12 states for every ε and identical slope .250679566. Pair 13 instead gives slopes zero and .298626578. These mixed channels are a follow-up rival, distinct from the frozen heralded filter.

## Attempt to extract the gravitational coefficient

The leaf capacity measured in the reference model is $\eta_{\rm cap}=b\ln3/\ell^2$ with b independent copies per area cell. The tilted bridge contributes $bH(p)/\ell^2$ instead, only **.92061984** of that capacity. Fixed wire counts give $\delta A=0$ while the entropy changes. In that geometric interpretation there is no finite common response coefficient. Defining bridge area to be $4G H(p)$ recovers an identity with an arbitrary G. Adding a second copy of the same entropy as matter would double count.

**A second area attempt, exploratory.** Use the earlier information ruler to make an explicit dimensionless strain reading. Same-branch conditional information maximized over one other port is $\ln3+H(p)$, cross-branch zero. Indeed, a whole triple has entropy H, a mixed triple $2\ln3+H$, a same-branch pair $\ln3+H$, and an opposite pair $2\ln3$. Therefore $d=3-(\ln3+H)/(2\ln3)=2.03969008$ within a branch and 3 across it. The two within-branch derivatives are −.18453512 and −.50000000. The [direct calculation](response.log) uses reduced states. For a trial area $A=\ell^2(d/d_0)^2$ and one copy, the coefficient required by $\eta_{\rm resp}\delta A+\delta H=0$ is

$$\eta_{\rm resp}=d_0\ln3/\ell^2=2.24082859/\ell^2,\qquad
\eta_{\rm resp}/\eta_{\rm cap}=2.03969008.$$

Both transfers give that ratio. This area convention fails equality, and it shares entropy inputs with the numerator. Replacing the square by an arbitrary exponent γ changes the ratio to $2d_0/\gamma$. The sheet, transverse dimensions and geometric rule are supplied. This test is no independent curvature measurement.

**A stronger obstruction.** For any one-port operator O, $V^\dagger O_i V=(\mathrm{tr}\,O/3)I$. Thus every additive one-port energy, with arbitrary lapse weights, has zero derivative under either successful redistribution. A two-port diagonal function of the recovered s is sufficient for a nonconstant K. This proves necessity and sufficiency of interaction order two for this logical generator. It does not exclude couplings to a source, support, hidden matter, gravity or a different code. In particular a phase reference, filter flag and reset apparatus are outside the measured stress.

Grant a physical pair energy $E=(0,1,\alpha)$ in calibrated units. The first response is $\beta_1=\ln(3/2)$, the second $\beta_2=\ln3/\alpha$. They coincide precisely at $\alpha=2.7095112914$. At equal spacing the second is .54930614. Even the equal-energy direction $(1,-2,1)$ gives entropy slope $\ln(4/3)$ at equal spacing. The finite dual statement is exact. Matching all transfers is equivalent to $K=\beta H_{\rm phys}+\mathrm{const}$ on the diagonal algebra, and on all Hermitian directions if those are also tested. This is the Gibbs condition on that support. A physical temperature conversion has been inserted if one assumes it.

The first law can predict the second entropy response. The coefficient multiplying a physical stress cannot be extracted without additional dynamics. One still needs an independently measured area, conserved stress, a ball kernel and a backreaction law. No Einstein equation or independent Newton measurement follows. The [GW150914 area comparison](https://arxiv.org/abs/2012.04486), 97% with overtones or 95% without, tests area nondecrease under its ringdown assumptions. A positive constant multiplier leaves that test unchanged.

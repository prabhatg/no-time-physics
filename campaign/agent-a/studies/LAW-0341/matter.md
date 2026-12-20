# One mixing matrix across matter, gravity and measurement

[Forecast](matter-plan.md) · [Finite calculation](matter.py) · [Output](matter.log) · [Reciprocal block](reciprocal.md)

We use the same mass block K, two readouts X,Y and mixing $\lambda^2=6/A$ as the source test. The following conditional consequences require a prescribed background kinetic operator. The weak projection gives a common scalar argument for a finite observation. It does not derive this background field theory at every momentum.

## What the relative determinant fixes

Compare with disconnected $K_0=T\oplus6$. Truncate at the same N Gauss–Laguerre nodes in both systems. With the first four moments exact,
$$
\operatorname{tr}(K-K_0)=0,\qquad
\operatorname{tr}(K^2-K_0^2)=2\lambda^2\|b\|^2=48/A.
$$
Thus the difference in internal heat traces begins at $24u^2/A$ for dimensionless heat parameter u. The next moment is finite. The same leading coefficient follows in the continuum by expanding two mixing insertions in the heat semigroup. The first-order term is off-diagonal, the two-insertion term tends after division by $u^2$ to half the trace of the squared finite-rank perturbation by strong continuity, and the trace-norm remainder is $O(u^3)$ by the bounded perturbation series. The corresponding relative determinant is $1-H(s)/A$. In particular its log is $-24/(A s^2)+o(s^{-2})$ for positive large s.

For one real scalar multiplet the flat Euclidean relative vacuum integral with dimensionless momentum cutoff Q is
$$
\Delta V(Q)=\frac1{32\pi^2 k^4}\int_0^{Q^2}s\log[1-H(s)/A]\,ds
=-\frac{3}{2\pi^2 A k^4}\log Q+O(k^{-4}).
$$
The remainder estimate uses the next inverse power from the exponentially decaying target integral. **The common mixing removes two power divergences in this difference but leaves a logarithm.** A bare volume counterterm is still free. For a smooth common spacetime kinetic operator with the ordinary four-dimensional heat expansion, the curvature coefficient carries one extra u and the squared gauge curvature two. Thus the relative contributions are ultraviolet finite. They are conditional on that heat expansion, representation, infrared prescription and subtraction. They cannot determine absolute G or Λ. In particular the link normalization involves event density and the continuum retarded impulse convention. Rescaling the gravitational action leaves that flat source test unchanged.

There is a more basic species problem. The absolute continuum heat trace of a multiplication operator on a non-atomic interval diverges for every finite positive u. Choose infinitely many orthonormal vectors supported where the multiplier is bounded away from zero. Their diagonal expectations have a positive lower bound. A finite-rank mixing with trace-class relative heat difference cannot remove that divergence. Finite detector weight four in the bath does not count a finite number of gravitating species. Do not insert it as N in the older area calibration. That independent model retains its $N^{-4/11}$ conditional mass threshold.

## Gauge charge, thermal trace and static binding

A common unitary representation commutes with K. For diagonal charges and nonzero mixing, $b_i(q_i-q_y)=0$ forces every coupled component to carry the same charge as y. No quantized value is selected. For a complex charged version with a common dimensionless squared gap .25, the internal log threshold is $\operatorname{tr}\log[(K+.25)/(K_0+.25)]$ in determinant notation. It enters a gauge threshold with an independent charge and spin coefficient. It is nonzero. A flux test on the [link detector](detector.md) shows that gauge covariance still needs a transport law.

At zero spatial momentum the thermal contribution per mode is $T\log(1-e^{-\sqrt{x+.25}/T})$ for squared mass x. This function is strictly concave in x because its positive derivative is strictly decreasing. Diagonal entries of K are weighted averages of eigenvalues by an orthostochastic matrix. Summing Jensen's inequality therefore gives a strictly negative change in total thermal free energy for nonzero mixing. The result is for this gapped oscillator block. Absolute cosmic occupation needs the [additional production law](dark.md).

|A at N=64|Relative log determinant at .25|Thermal change T=1|Static XX at r=1|Static XY at r=1|
|---:|---:|---:|---:|---:|
|1|−1.73838|−.56745|1.29470|1.24202|
|2|−.53119|−.14978|.15057|.15415|
|4|−.23073|−.06212|.03067|.03277|

Static entries give the dimensionless factor multiplying $1/(4\pi r)$ at unit couplings, before the potential's sign. Distances are in k units. The ungapped XX channel has $\int e^{-\sqrt t r}\,d\nu_X(t)$ between zero and $4/A^2$, decreasing with r. At short range XY has vanishing total signed residue because its two sources are orthogonal. At long range no finite positive XX spectral measure in this scalar exchange can produce a linearly rising potential. A charge-conjugate pair can attract, but neither a hadronic spectrum nor non-Abelian confinement follows. The [1 fm link calculation](link.md) is a separate coherence test. In the hidden channel $X+.01Y$ the isolated t=6 line has weight $.0001\cdot6/(A+2)$, with zero weight for X alone. This prediction requires the exact zero in the form factor and a specified coupling to Y.

The [finite script](matter.py) checks the trace identities, nonzero threshold, all three finite-temperature signs, direct Schur determinants and perturbation residues at each of 4,8,16,32,64 nodes. It treats eigenvalues with absolute near-zero scale below $10^{-11}$ as zero for the static sum. This is a finite-order illustration. It cannot certify an infinite-bath binding energy.

## Does the two-bank cost determine horizon entropy?

[LAW-0340](../LAW-0340/split.md) bounds the product of port standard deviations for bank-separable inputs by 1/960 in the limit. Its two observables have opposing bank commutators. This is a circuit witness with a specified partition. An entanglement-area coefficient requires a cut algebra and a state for the other modes.

For an explicit ambiguity bring the two local noncommuting pairs into canonical coordinates and leave unused modes orthogonal to them. In the balanced limit a two-mode squeezed pair with parameter r gives normalized EPR product $e^{-2r}$ relative to the separable floor and marginal occupation $\sinh^2r$. This is one implementation of a small noise product. The entropy of one arm is $(1+n)\log(1+n)-n\log n$, growing as $2r+O(1)$ while occupation grows exponentially. Here r denotes squeezing, distinct from the density parameter of the earlier proof. Even this relation is not compulsory.

Put two additional spectator oscillators on opposite sides of the cut. Prepare either a two-mode squeezed vacuum with mean n per arm, or a classically correlated mixture $\sum_j p_j|j,j\rangle\langle j,j|$ with the same geometric probabilities. Each side has exactly the same energy distribution. Both leave the tested readings unchanged. Their distillable entanglement differs. Even restricting to pure inputs, choose two spectator modes per side and pair across the cut or within each side. The same single-site marginals, total number statistics and measured two-probe covariance then allow zero or twice the pair entropy across the cut. Replicating per area cell changes the area coefficient. Conversely, local unitaries can increase energy without changing cut entanglement. **No identification of the 1/960 cost with the Newton area coefficient follows.** The spectator test presumes only these measured records. An independently fixed complete global state could remove that freedom.

The earlier [energy-conserving Bell preparation](../LAW-0339/physical.md) remains a different apparatus. Its four-copy CHSH prediction is 2.42837 at ideal efficiency, 2.29174 at .95 under the registered loss assignment. Use heralding before independent spacelike settings, include no-clicks and all failures, and calibrate stations, propagation and the work supply. A violation would discriminate local classical mechanisms under the loophole controls. A metric quantum apparatus is an equal-record rival.

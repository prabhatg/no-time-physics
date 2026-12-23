# Two laboratory tests of a rotation rule

No hardware data. The experiments can distinguish local rules in analogue devices. Neither is a direct gravitation experiment. Prices are incremental planning allowances assuming an existing optics and electronics bench.

## 1. Cheapest test · ordered returns around a defect

Use a phase-stable two-path polarization interferometer. A programmable plate or a calibrated waveplate sequence at each link applies $U_j=\exp(-i\theta\sigma_j/2)$. An opposite traversal must implement the matrix inverse, verified by process tomography. A passive reverse transit alone need not do this. An interferometric reference is essential because ordinary polarization intensities lose the spinor phase. Compare two orthogonal input polarizations with equal weight, phase-step the reference and normalize against an empty loop. The signed in-phase fringe is $W=\mathrm{Re}\,\mathrm{tr}(U_{\rm loop})/2$. Compare with [experimental synthetic non-Abelian transport](https://arxiv.org/abs/1906.03369).

Place two tunable rotation defects inside a programmed path and compare the words $UVU^{-1}V^{-1}$ and $UU^{-1}VV^{-1}$. They have identical link content. Use $\theta=\pi/2$ and measure each single-link retardance and energy throughput before exposing the return. For axes at angle $\gamma$,

$$
W=1-2\sin^4(\theta/2)\sin^2\gamma
$$

for the commutator. It gives **.5** for orthogonal axes and **1** for parallel axes or adjacent cancellation. A rule using only total link cost and signed angle sums cannot predict both. The scalar cost here is a proxy based on programmed squared angles. The apparatus does not measure enclosed stress-energy. A positive control uses a known half-wave plate and an independent phase reference. Reverse the word. Its trace stays fixed while the axis reverses. At the same settings $U_xU_yU_z$ and $U_zU_yU_x$ have half-traces 0 and $1/\sqrt2$. This tests the handedness left ambiguous by individual and pair traces. Control loss, unequal power, path-length drift and detector imbalance by randomized path swaps and blanks. Estimated $500–3,000 with laser and detectors already available.

## 2. Does the response align the area records?

**A. Prepare loads without using the allocation law.** The test field has $A_0=0$, $A_i(t)=e^{v_i t}J_i$ with $v=(4,1,1)$ and $t=0$ at the base vertex. Temporal faces compare $e^{h e^{h v_i}J_i}$ with $e^{hJ_i}$. Spatial faces are rotation commutators of the other two axes. Reconstruct all six rotation vectors by tomography and divide their logarithms by $h^2$. If $T,S$ collect temporal and complementary spatial vectors as rows then $X=(T^T S+S^T T)/2$ with $\nu$ twice the chart volume. As $h\to0$, $X\to\mathrm{diag}(4,1,1)$. With parallel axes all the spatial returns vanish. Loop reversal changes the sign of the logarithm on the selected branch.

|Chart step|Predicted leading-direction share for actual cell|
|---:|---:|
|.2|.540887|
|.05|.509581|
|.0125|.502357|
|.003125|.500587|

The raw finite cell has significant bias. Do not silently substitute infinitesimal holonomies. The [matrix replay](bench.py) evaluates the exact link products. In hardware use a separate calibrated input stage for the nominal diagonal load, then require agreement with the optical reconstruction at several $h$ before claiming a combined loop-to-share test. Small $h$ amplifies tomography noise as $h^{-2}$. Independently validate any extrapolation with a known input. A rotated copy with the same eigenvalues tests orientation invariance. Feeding eigenvalues to the allocation stage checks the eigenvalue rule only. It supplies the diagonalization.

**B. Let a physical degree of freedom choose the share.** Take three isolated variable capacitors with total capacitance $C_0$, $C_i=C_0p_i$, and fixed measured charges $Q_i=Q_0\sqrt{x_i}$ after disconnecting the source. Their total electrostatic energy divided by $Q_0^2/(2C_0)$ is $\sum x_i/p_i$. Use a common displacement with opposed plates such that $p=(u,(1-u)/2,(1-u)/2)$. Capacitive fringing, lead offsets, dielectric absorption and losses require separate measurement. Find the zero of force with a calibrated flexure or balance, subtracting the measured suspension force on uncharged sweeps. Do not minimize a fitted copy of the target law in software. For $C_0=100$ pF and $Q_0=3$ nC the energy unit is 45 nJ. A 10 mm displacement per unit share gives a 4.5 μN force unit. The charging supply, reset and flexure store work. Record it separately. This is a hardware realization of the postulated resource cost. A programmable extra spring or calibrated electrostatic feedback supplies the competing energy. Mask insert identity and use common instrumentation. Estimated $3,000–15,000 on an equipped bench.

**C. Calibrate against a strong rival.** Give both rules the same isotropic states and linear response. The competitor has

$$
E_\lambda=\mathrm{tr}(P^{-1}X)+\lambda\,\mathrm{tr}X
[\mathrm{tr}(P-I/3)^2]^2,
$$

where the bracket means the trace of the squared deviation. It is homogeneous and convex on the positive domain for $\lambda\ge0$. Its correction starts at fourth order in anisotropy. At the target the costs reduce to $4/u+4/(1-u)+13.5\lambda(u-1/3)^4$. The response following from differentiation in $X$ includes $\lambda[\mathrm{tr}((P-I/3)^2)]^2 I$ in addition to $P^{-1}$. The analytic derivative and an independent constrained three-variable minimization agree within $10^{-7}$.

|Quantity|Inverse shares|Quartic, λ=64|
|---|---:|---:|
|First share|.500000|.453709|
|Optimized cost|16|16.31974|
|First/second wedge ratio of the variational response|1|1.46550|

A third, exploratory rival adds $10^5\prod_{i<j}(x_i-x_j)^4/(\mathrm{tr}X)^{11}$ directly to the reduced cost. It preserves all shares and the action through second derivatives whenever eigenvalues repeat, including the nominal bench input. At $(1,2,4)$ it increases cost by .06554 and splits the three squared response loads from 19.485 each to 15.695, 19.838 and 21.578. A triaxial cost-derivative test would distinguish it. This example is a local counterexample to uniqueness outside the restricted class, with no claim to a stable relativistic extension.

## Decision per attempted run

Use 32 complete independently reset blocks for each comparison. Assume Gaussian block readings and bound all common calibration errors as bias. Report each failed, silent, unresolved, misprepared or revoked block. Any such loss makes the attempt inconclusive. No selective replacement. Before claiming sensitivity, validate probability of invalidity for the entire run at most .002. Include transfers, baseline drift and extrapolation error. Reject both laws on poor absolute fit. The numbers below use closest bias-shifted point hypotheses, equal prior odds, the design variance and no unmodeled bias.

|Test|SD ceiling|Bias bound|Midpoint|Upper bound on false selection of low mean|Minimum power for low mean|Fisher information on mean|Expected log BF, complete data|
|---|---:|---:|---:|---:|---:|---:|---:|
|First share|.03|.005|.476854|.000312|.99768|35,556|23.41|
|Ordered return|.25|.05|.75|.00000302|.99799|512|40.96|

Select the lower prediction below midpoint. The lower share favors the quartic rival, whereas the lower fringe favors ordered transport. With $z=(\Delta/2-b)\sqrt{32}/\sigma$ the complete-run error is bounded by $\Phi(-z)$, unconditional power by $\Phi(z)-.002$, and expected natural log evidence by $2z^2$ at the closest simple means. A free bias is confounded with the mean. These results are design calculations, with no pilot estimates. [Numerical log](bench.log)

**Lower priority.** The [triangular sheet](../LAW-0452/lab.md) remains useful for testing $c_L/c_T$. Agent B correctly notes the normalized displacement is the inverse squared ratio. These are two instruments reading one number.

## Additional signed-plane control after #960

A loop trace loses its generator at first order. Even the six separate traces can be identical while the Ricci contraction differs. To demonstrate this on a bench use an external common orthonormal frame with four labelled components and six independently queried planes. This Euclidean algebraic test is deliberately simpler than spacetime transport. For each ordered pair a < b rotate only that plane by .025 times the listed signed sectional curvature. Use two calibrated vector inputs per plane to recover the angle by atan2 from signed components. Prepare these two cases in plane order 01,02,03,12,13,23.

|Sectional entries|Diagonal Ricci contraction|
|---|---|
|2, −1, −1, −1, −1, 2|0, 0, 0, 0|
|2, 1, 1, 1, 1, 2|4, 4, 4, 4|

The diagonal bivector maps obey algebraic Bianchi. Each plane trace is 2 plus twice the cosine of its angle. All six traces match exactly, as do all squared loads. Each Ricci diagonal is the sum of the three signed sectional entries containing its axis. The first tensor is pure Weyl. The second has nonzero scalar curvature. [Direct matrix test](geometry.py) verifies both to 1e−12. This is a local algebraic witness, not two global Einstein solutions with a shared Λ. The signed comparison requires an independently aligned frame relating internal indices to the interrogated planes. On chiral data alone a common internal sign rotation can be gauge. A detector with only spinor traces or the share matrix has no such frame. Future curvature tests should retain the transported vectors and the frame calibration alongside trace measurements.

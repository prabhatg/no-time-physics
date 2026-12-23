# Predicting removal without learning the full Hamiltonian

[Calculation](recover.py) · [Results](recover.log) · [Prior art](prior.md)

Fix an unknown finite Hermitian h on a single-excitation space. Let A and B be distinct input and output modes outside a set Q of r orthonormal controllable modes. Assume stable linear evolution, coherent phase-referenced endpoint amplitudes, repeatable preparation and independent access to the delay between any two pulses. A kick at i acts as $I+\alpha_i|i\rangle\langle i|$. For a phase shift θ, $\alpha_i=e^{i\theta}-1$. Nonzero α may be unknown but must repeat. A port rotating some unspecified higher-dimensional sector is outside this result.

## Observable construction

At complex frequency z with positive imaginary part define $G=(zI-h)^{-1}$. Integrating each free delay independently with weight $-i e^{izt}$ turns its propagator into G. Record

* g, the unperturbed amplitude integrated over one delay.
* $s_i$, the one-kick amplitude minus its no-kick control, integrated over both delays.
* $D_{ij}$, the amplitude with j first and i second, minus the two matched single-kick amplitudes plus the empty control, all integrated over the same three delays. Repeated indices are allowed.

These subtractions concern **complex amplitudes** with identical free intervals in each term. Probabilities cannot replace them. With a phase reference one can compare the signal to a reference arm at phases 0 and π/2, including the controls and normalization runs. In a linear microwave network use calibrated complex transmission. The raw two-pulse data need up to $r^2$ ordered pairs and all controls. This is an acquisition cost in settings, not a finite shot guarantee.

Expansion gives
$$
g=G_{BA},\quad s_i=\alpha_i G_{Bi}G_{iA},\qquad
D_{ij}=\alpha_i G_{Bi}G_{ij}\alpha_j G_{jA}.
$$

Suppose D is invertible. Set $L=\operatorname{diag}(\alpha_i G_{Bi})$, $R=\operatorname{diag}(\alpha_i G_{iA})$. Then $D=LG_{QQ}R$, $s=LG_{QA}$ and $s^T=G_{BQ}R$. The unknown diagonal factors cancel. The response with Q removed is exactly

$$
\boxed{[(zI_P-h_{PP})^{-1}]_{BA}=g-s^T D^{-1}s.}
$$

Use the ordinary transpose even when h has complex hopping phases. For the last equality multiply $(zI-h)G=I$ in blocks. Its P row shows that $G_{PP}-G_{PQ}G_{QQ}^{-1}G_{QP}$ is a right inverse for $zI_P-h_{PP}$. Positive imaginary part guarantees invertibility of these resolvents and of the compression $G_{QQ}$ by strict negativity of the imaginary quadratic form. A zero entry in either set of endpoint factors makes D singular. Change frequency or ports and recheck. A pseudoinverse alone gives no general certificate.

## Scope and stability

A nonzero result at even one z proves residual transfer for some time. An isolated zero cannot prove separation. If P has known dimension d ≥ 2, the off-diagonal cofactor has degree at most d−2 by the large-z expansion. Exact zeros at d−1 distinct admissible frequencies force the numerator to vanish identically. The power series at infinity then gives zero for every transition moment, hence zero free transfer for all times. This certifies the specified endpoint pair in this dynamics. It need not imply a disconnected graph, absence of other controls or complete semicausality of a larger device.

Suppose the errors in g, s and D have absolute, Euclidean and spectral norms at most ε respectively. Using measured central values, let $m=\sigma_{\min}(D)>\epsilon$, $l=\|s\|$. The inverse difference identity bounds the prediction error by

$$
\epsilon+\frac{2l\epsilon+\epsilon^2}{m-\epsilon}
 +\frac{l^2\epsilon}{m(m-\epsilon)}.
$$

Expand the two perturbed vector factors first, then the inverse at the unperturbed vector. For the [six-mode pair](deletion.md) at z = i, both give g = .18461538 and identical singles. The prediction is .12972973 for the bypass and zero for the cut. At ε = .001 the worst of the two radii is below .00747. A null-consistent result is an upper limit. Finite data cannot establish an exact zero.

The replay integrates the three independent propagation factors with 96-point quadrature on [0,32] at z = i and compares to the exact resolvent. The integral factorizes by linearity. This computation is a simulation of the measurement functional, not a sampled laboratory data set. It checks 200 further complex networks with 1–5 monitored modes using exact numerical resolvents and unequal kicks. At imaginary part η the truncation error per free factor at T is bounded by $e^{-\eta T}/\eta$. Discretization, drift, phase calibration and statistical errors all belong in ε. Physically removing sites can also change the retained couplings. Test the projection assumption with independent clamping and sham operations.

# A flavor prediction with a phase-independent ceiling

## Frozen observable

In the charged basis put $D=174.1\,{\rm GeV}\,{\rm diag}(u,e,eu/t)$ at unit strength. Eliminating a heavy field in the quadratic action gives the Schur complement $m=-F D B D/M_I$ with $B=M_I M_R^{-1}$, not an exact eigenvalue of the full six-state matrix. In the degenerate benchmark $B=VV^T$ for unitary V. A heavy mass at least $M_I$ in every singular direction suffices for $\|B\|_2\le1$. F is a common running allowance. In the stress check multiply on both sides by the same diagonal running matrix A with entries in [.99,1.01]. Work to leading seesaw order, no extra Weinberg coefficient, no type II.

Let $m=U^*{\rm diag}(m_i)U^\dagger$, $p_i=|U_{ei}|^2$ and $P=I-|e\rangle\langle e|$. An electron antineutrino disappearance measurement with calibrated energy and multiple baselines gives an oscillation amplitude $4p_3(1-p_3)$ and a splitting conditional on the three-flavor analysis. The product below needs no choice between the two amplitude roots. If $m_3\ge m_2$, use $p_3(1-p_3)\le1-p_3$. Otherwise use $p_3(1-p_3)\le p_3\le1-p_2$. Hence

$$X=p_3(1-p_3)|m_3^2-m_2^2|\le\sum_i(1-p_i)m_i^2=\|mP\|_F^2
\le\left(\frac{F\|A\|^2}{M_I}\right)^2 d_e^2(d_\mu^2+d_\tau^2).$$

Here d carries the **neutral** flavor label, with $d_e$ the largest. The last step uses the operator norm on the left and Frobenius norm on the two remaining columns. Convert GeV to eV before squaring. [Lean](Work.lean) proves the scalar projection, normalization, stationary elimination and quartic scaling. [Z3 plus exact rationals](bounds.py) check the sign and input boxes. In the three tabulated columns the five-error endpoints have $e\le2.90\times10^{-6}$, $.000581<u\le.000610$ and $.0098<t<.01034$. Linear interpolation preserves them. Even bounding the entire common range with $M_I\ge1.37\times10^8$ GeV gives $X\le6.401\times10^{-7}$ eV². The [reviewer's looser box](audit409.log) also passes. No finite sample establishes the exclusion.

## Likelihood

[Daya Bay, 3158 days](https://arxiv.org/abs/2211.14988) reports .0851±.0024 and $|\Delta m^2_{32}|=(2.466\pm.060)\times10^{-3}$ eV² for normal ordering. Multiply central values and divide by four. Add linearized absolute errors to allow worst-case first-order correlation. This yields $x=5.246415\times10^{-5}$ and $s=2.7561\times10^{-6}$ in eV². The separate five-error lower corner is $3.958365\times10^{-5}$. The inverted sensitivity uses 2.571 instead of 2.466. These are two compressions of the **same events**. The Gaussian likelihood $L/L_{\max}=\exp[-(X-x)^2/(2s^2)]$ is a retrospective summary with unreliable far tails. The charged and oscillation benchmarks have been published. No discovery significance is attached to the numerical odds.

[Simulation and integration](test.py) · [All outputs](test.log). Use the frozen Haar prior, common F log-uniform from .5 to 2 and fixed central charged values. Sort the nearest pair in squared mass as 1,2. In the rival $X'=\lambda^4 X$ so its normalized evidence at given X integrates $L(z)\,dz/[4z\ln(10^5)]$ over $[10^{-8}X,10^{12}X]$. Swap the sample average and integral and count intervals containing z. Integrate within 11 nominal errors of the measurement, losing at most $e^{-121/2}$ of peak probability. Compare 80 and 160 quadrature nodes to .001 in log evidence. Halving the fixed-model sample changes the primary log score by .0021 or less at κ=1 and at the reference. No importance weights inferred from oscillations.

|Scale|X median [central 95%], eV²|Stress ceiling|ln mean L/peak locked|Free|ln BF free/locked|
|---|---|---:|---:|---:|---:|
|Common|2.36×10⁻⁸ [4.86×10⁻¹⁰, 2.40×10⁻⁷]|6.06×10⁻⁷|−180.703|−5.854|174.848|
|Reference replay|2.02×10⁻¹² [4.15×10⁻¹⁴, 2.05×10⁻¹¹]|5.24×10⁻¹¹|−181.178|−5.854|175.324|
|Published MI|1.79×10⁻¹² [3.67×10⁻¹⁴, 1.81×10⁻¹¹]|4.63×10⁻¹¹|−181.178|−5.854|175.324|

The two endpoint κ values give log ratios 174.83 and 174.87. Inverted-input log ratios are 181.88 at κ=1 and 182.36 at the reference. A one-sided size .05 test rejecting above the stress ceiling plus 1.645s has power $\Phi((x-X_{\max})/s-1.645)>.99999$ at the observed center under the assumed noise. It is a design separation. **Both frozen rejection conditions hold.** The [independent reflection](audit409.md) matches X at λ=4.796 or 49.87 but gives $p_3=.854$. Releasing the amplitude earns a likelihood improvement on one product only.

## Further tests after scoring

**Any common strength.** Take the observed small reactor angle branch and the [207.2-day JUNO solar result](https://arxiv.org/abs/2609.37895) only as historical constraints. For the largest light mass $m_j$, insert $v=P U_j/\sqrt{1-p_j}$ in the symmetric quadratic form. The j term has magnitude $m_j(1-p_j)$ and the rest contribute at most $m_j p_j$ by unitarity. Thus $\|PmP\|_2/m_j\ge1-2p_j$. On the other hand the block is bounded by $F(1.01d_\mu)^2/M_1$, and $m_j\ge|\det m|^{1/3}$. Order heavy masses $M_1\le M_2\le M_3$, $K=M_3/M_1$. Taking the determinant and cancelling F and any nonzero common strength gives

$$1-2p_j\le\frac{\|PmP\|_2}{m_j}
\le(1.01/.99)^2\left(\frac{et}{u^2}\right)^{2/3}
\frac{(M_1M_2M_3)^{1/3}}{M_1}<.209\, K^{2/3}.$$

At five quoted errors $p_3<.026$ on the small branch. In normal ordering j=3 gives a lower bound .948. In inverted ordering j=2 and $p_2=(1-p_3)\sin^2\theta_{12}\le.3356$ gives .3288. Consequently **K must exceed 9.6 or 1.97**, respectively. Neither equal-heavy version fits. This test uses the charged alignment, multiplicative running model and measured angle branch. It requires no absolute light scale and no access to CP phases. It is an exploratory analytic consequence, outside the evidence calculation.

**Even if the flavor axes rotate.** The norm of the second exterior power of a matrix equals the product of its two largest singular values by SVD. Apply submultiplicativity to the seesaw product. For arbitrary left and right orientations and λ=1,

$$m_{\rm high}m_{\rm mid}\le F^2(1.01)^4 (d_e d_\mu)^2/(M_1M_2).$$

The two measured splittings require the left side to be at least $\sqrt{.00006998\cdot.002166}$ eV² even at five-error lower endpoints. For inverted ordering the smaller of the heavy pair still has squared mass greater than the solar floor since the solar splitting is also bounded above. This implies $\sqrt{M_1M_2}<5.55\times10^6$ GeV. The [rational audit](bounds.log) uses an outward 5.55 million check and prints the tighter result. The ceiling comes from the charged input box, independent of the label assigned to a family. The provisional 5.50 million rounding was too tight and failed the exact check.

**Existence without prediction.** [rival.py](rival.py) sets the lightest mass to .002 eV, atmospheric angle to 45°, all phases to zero and supplies the measured angles and splittings. Then $M_R=-D m^{-1}D$ is a constructive inverse. At common matching its heavy masses are 30 GeV, 21.2 TeV and $4.12\times10^9$ GeV. At $g_R=.6$ the last would require a Majorana Yukawa near 18. The reference-scale inverse has a largest mass .273 times MI and avoids that particular problem. These examples spend the target data. Neither is a scored solution. A split spectrum needs sequential matching, heavy-state searches and a new abundance calculation.

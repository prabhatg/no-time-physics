# Detector response and the price of stability

## Finite detector

Use a totally ordered eight-record worldline at density 2 in L units and base density 1. This is a finite detector benchmark, with a supplied mapping from event labels to phases. It is not a typical 4D sprinkling. On any retained mask M use the six weights in [spectrum.md](spectrum.md), strict lower matrix $A_{ij}=w_{i-j-1}$ after relabeling the chain and zero for a missing layer, and
$$ G_M=\ell[(I-A_M)^{-1}-I],\quad H_M=i(G_M-G_M^\top).$$
Empty and singleton masks contribute zero. Use the weighted prescription of [0382](../LAW-0382/state.md) and [0383](../LAW-0383/state.py). With endpoint probability e=.5 and restriction $P_M$,
$$ W=e^{-2}\sum_M {\Pr}(M)P_M^\dagger(H_M)_+P_M.$$
All 256 masks are summed exactly in combinatorics, with floating eigendecompositions. The antisymmetric part is the commutator of the smeared inverse because pinned endpoints cancel the two survival factors. On every internal chain successive open intervals are disjoint. Thinning gives the binomial mean of each weight and each internal path vertex survives independently. A coincident pair retains a factor 1/e. Omitting it can destroy positivity.

For every finite sequence of real switching weights (signed pulses allowed), arbitrary finite record phases, or more generally any complex vector $v_i=b_i e^{i\Omega t_i}$ with quadrature weights absorbed into b, the leading Unruh–DeWitt response is
$$ {\cal F}=v^\dagger Wv=e^{-2}\sum_{M,j}\Pr(M)\max(0,\lambda_{Mj})|\langle u_{Mj},P_M v\rangle|^2\ge0 .$$
This is independent of the discontinuity of the continuum propagator. It is a finite-state positivity theorem for the stipulated prescription. It requires neither a thermal state nor a positive particle spectrum. [Lean](Work.lean) checks the real finite-sum identities behind the squared moduli. The spectral theorem is used analytically.

[Code](detector.py) · [Numerical controls](detector.log). Take $t_i=i$, $b_i=\sin^2(\pi(i+1)/9)$ for i=0 to 7. Compare rebuilding the positive part after averaging the retarded kernel.

|Gap per tick|Weighted state|Rebuilt state|
|---:|---:|---:|
|0|35.10971|1.68261|
|π/2|77.80619|37.02776|
|−π/2|67.05731|26.27888|
|1.1|47.42430|4.59037|

The weighted matrix has minimum eigenvalue 4.65518. The single-endpoint variance changes from 179.1658 to 22.2856 on rebuilding. On a two-record control with both switching weights one at gap −π/2 the incorrect diagonal gives −.347215 while the weighted response vanishes. On the eight-chain the difference of opposite-gap responses is shared because the commutator agrees.

**Noise test.** Randomize isolated preparation of the two state prescriptions in a finite Gaussian simulator. Fix the phase and measure both vacuum excitation and de-excitation to test the common commutator. With coupling .005 and gap 1.1 the leading predicted excitation probabilities are .001186 and .000115. Independent Bernoulli noise, equal shots and the normal approximation $(3+1.28155)^2\sum p_i(1-p_i)/(p_1-p_2)^2$ give roughly 20,766 per arm. A [conditional Fisher calculation](challenges.md) gives 94.67% power at 20,766 per arm without background and 55.95% with an added .0005 per shot. Vary coupling, include dark counts, losses, state preparation and drive work. A departure from the quadratic scaling would invalidate this forecast. The experiment distinguishes state prescriptions, with no claim that the pulses select the continuum theory.

## Bayesian comparison

[Protocol](protocol.md) · [Integration](six.py) · [Checks and all scrambles](six.log). The binary observation required of the model is absence of a growing physical-sheet mean mode. For m free coefficients in $F=d+\sum_{j=1}^m a_jD^jd$ take independent standard Normals conditioned on $1+\sum a_j>0$. The slope conditioning costs $\Phi(1/\sqrt m)$ as a normalizing denominator. Stability enters **once** as a hard likelihood. The resulting evidences are prior volumes, without laboratory observations.

|Highest degree|m|Stability evidence|Weight among these degrees at equal model prior|
|---|---:|---:|---:|
|3, original or fixed-s smearing|0|0|0|
|5|2|.0006417 ± .00000004 certified in [0385](../LAW-0385/measure.log)|about .9942|
|6|3|.00000374783 numerical|about .0058|

Five to six is about **171.2 to one**. Both use small prior volumes. A narrow distribution fitted around a stable witness would change the comparison. Requiring positive particle spectral weight as well gives zero for all ordinary finite degrees by 0303, so that ratio would be undefined. Clipping is a structural rule with no probability assigned to its adoption. We do not reward it by applying the small prior volume of the original stable subset a second time.

### Why first exits are insufficient

Take $p=(.02,.03,0)$, $v=(-.13626743,-.00423061,-.00348854)$. At $p+t v$ for t=2,3.5,4,4.5 the numbers of off-cut zeros are **0,2,0,2**, respectively. This proves a return to stability, strictly inside the positive-slope region. The solution class is not star-shaped about p. It also proves strictly positive six-degree prior mass by continuity at t=4.

[Arb check](six.py) uses the 0385 shifted log series. To control the exterior for all coefficients with magnitude ≤10 in three directions, rotate as in [0385](../LAW-0385/selection.md), and let $x=(\pi/24)y^2$. Moving the dilation derivatives to the integration density gives multipliers
$$1,\quad -2+2x,\quad4-12x+4x^2,\quad -8+56x-48x^2+8x^3$$
on $e^{-x}$. Their products with the exponential have constant and linear coefficients $(-2)^j,-(-4)^j$. The remaining magnitudes on the rotated ray are bounded by $(.5,3,18,108)_j |x|^2$ plus $8|x|^3$ in the last case. Use the first-order Taylor integral remainder in the right half-plane and bound the other terms separately. With $c=\pi/24,\ m_0=\sin(\pi/8)$ put
$$Y_j=2c^{1+j}4^{2+2j}(1+2j)!(3+2j)!/R^{2+2j}.$$
The positive-axis k integral of a monomial has modulus $Y_j$ at radius R by scaling and analytic continuation, while the absolute integral costs $Y_j/m_0^{6+4j}$. Therefore $|F-1|\le141Y_0+841Y_1+1290.5Y_2/m_0^{14}+80Y_3/m_0^{18}<.604$ at and beyond R=512. Inside $10^{-24}$ the log series gives remainder divided by radius below $3\,10^{-21}$ for slope factor above $10^{-12}$. Use $n+2\le2\cdot2^n$ and bound the log term times its radial power at the outer endpoint. For the four specific witnesses the inner radius can be .001 with remainder divided by radius below .011.

On both circles the ratio to the anchor lies in the right half-plane for those four witnesses (angular deviations from the common leading term add to less than π/2). Cover the upper bank by 815 half-plane intervals for $F\overline{F_p}$. From .001 to 512 the changes in quarter turns are 0,−4,0,−4. Reverse orientation and double with the conjugate bank. By the argument principle and the zero-free anchor this is the count stated above. Only the witness counts are certified in degree six.

### Numerical integral

For a direction v form $H_v(x)=v\cdot(Dd,D^2d,D^3d)/F_p$ on the upper bank. Solve $\Im H_v=0$, retaining $\Re H_v<0$. Each gives $t=-1/\Re H_v$. The derivative of the root in z has imaginary part $\Im H_v'(x)/(t^2|H_v'(x)|^2)$, which determines the direction of crossing. Accumulate entries and exits and integrate every interval where the count is zero. A double event or a missed close pair is a numerical risk.

Eight independently scrambled Sobol sets of $2^{17}$ directions use $v=uM$, u uniform on the sphere and the pilot matrix M printed in the code. The Jacobian is $|\det M|t^2$. Integrate the actual Gaussian density on each retained radial segment with 24 nodes. Truncating at coefficient norm 10 and slope factor $10^{-12}$ loses less than $4\,10^{-13}$ conditional prior mass by the Gaussian tails. Replicate SE $4.30\,10^{-11}$ omits systematic error from angular sampling, interpolation, missed roots and radial quadrature. The 2D slice recovers .00064172038. The same 16,384 rays at three grid steps give 3.74722219, 3.74722183 and 3.74722181 in units of $10^{-6}$. The small replicate error is not a rigorous bound.

## Separate score under the frozen complexity convention

Keep nonlocal length as a common calibration. Count freely adjustable D coefficients and charge two units each, then one per applicable failed test. The signed two-count rule uses the fixed weights (3,−4) and its previously fixed density ratio r=4 for this comparison. Its stability criterion refers to the prior matter and inverse poles, with a different kernel. See [0302](../LAW-0302/spectrum.md).

|Model|Shape cost|Growth miss|Spectrum miss|Total|
|---|---:|---:|---:|---:|
|Original sharp or smeared BD|0|1|1|2|
|Signed two-count, r=4|0|0|1|1|
|Same signed list at r=1.5|0|1|1|2|
|Five, inside stable loop|4|0|1|5|
|Five, outside stable loop|4|1|1|6|
|Five and exact compact 0303 addition|4|unscored|1|≥5|
|Five and truncated cone/cusp, fixed added coefficients|4|unscored|1|≥5|
|Five and minimal full correction|4|0|0|4|
|Six, stable segment|6|0|1|7|
|Original BD with its own minimal full correction|0|0|0|0|

The signed inverse pole disappears beyond r=1.690195607746. Freeing r, κ or any other shape coefficient costs another two each. The structural cost of prescribing a full spectral operation is unpriced, including in the last row. These scores track complexity, without overriding hard physical vetoes. The last row follows by applying the dispersion construction to the original equation before inversion. This removes a special preference for five unless another observable selects its positive part. An experimental comparison between repaired degrees is a more meaningful next test than adding layers.

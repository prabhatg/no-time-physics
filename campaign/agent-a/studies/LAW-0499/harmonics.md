# A test insensitive to the phase on the first exit

This extension follows the [gate](gate.md). It is exploratory. The proposed measurement needs an identical record process for two energy gaps and a control verifying that each record acts on both. It can be done without time tagging the exits.

## One clock versus two copies

For an exit count N write $C(z)=E z^N$ with $z=e^{i\theta}$. A single real quadrature reads $\Re C$. Two independent identical clocks in a difference comparison give $|C|^2$. On a directed geometric chain

$$
\Re C-|C|^2=\frac{1-s}{1+s}(1-\Re C).
$$

Thus equality away from unity rules out that specific start convention. A continuous exponential law gives equality at every gap. Does that force continuous time? **No.**

For integer N the equality at **all** angles means that N and $|N_1-N_2|$ have the same distribution, by uniqueness of cosine coefficients. This is the absolute-difference characterization problem of [Puri and Rubin (1970)](https://doi.org/10.1214/aoms/1177696709). Here is a proof for the nonnegative lattice case.

* The constant equation is $p_0=\sum p_n^2$, so $p_0>0$. If the law is not concentrated at zero, for k>0, $p_k=2\sum_{n\ge0}p_n p_{n+k}$ implies $p_0\le1/2$. The positive support is closed under positive differences. Divide by its least element to work in steps of one. Equality $p_0=1/2$ forces just one positive support point.
* Otherwise put $s=1-2p_0\in(0,1)$ and $B(z)=2C(z)-1$. Its constant coefficient is −s, every other coefficient is nonnegative, and it is continuous on the closed disk by absolute summability. The equality under test is exactly $|B|=1$ on the circle. There can be only finitely many zeros since the outer annulus is free of zeros. Divide out the finite Blaschke factors and apply the maximum principle to the quotient and its reciprocal. Thus B is a finite Blaschke product.
* There is one simple positive zero r in (0,1) by strict monotonicity. Every zero has modulus at least r by the triangle inequality, with equality only at r since the coefficient of z is positive. The nearest pole of B has radius the reciprocal of the **largest** zero modulus. The pole on this radius must include a positive real one, by Pringsheim's theorem applied to $B+s$ with nonnegative coefficients. To see this directly, if regular at that positive radius, the derivatives there are the monotone limits of the positive Taylor sums, and re-expansion a little further would extend the original convergence radius. Hence the largest-modulus zero must include a positive zero. All zeros therefore coincide at r, and simplicity leaves just one.
* Since $B(1)=1$, $B=(z-s)/(1-sz)$. Undo the stride by replacing z by $z^d$ for the original minimum positive count d. In the reduced units the only nontrivial solutions are
  $$p_0=(1-s)/2,\qquad p_n=(1-s^2)s^{n-1}/2,\quad n\ge1,\quad 0\le s<1.$$

We call this the prompt mixture. It can be realized by exiting immediately with probability $(1-s)/2$ and otherwise entering a geometric chain one step later. It is a different boundary law, not a fitted repair of the original prediction. For $s=1/2$ the initial exit probability is 1/4. Its response

$$
C_P=\frac{(1-s)(1+z)}{2(1-sz)}=\frac{1}{1-i\frac{1+s}{1-s}\tan(\theta/2)}
$$

exactly mimics a pole at one gap after angle calibration. Nonlinear angle tuning can mimic the entire continuous family if one is allowed to reprogram each gap separately.

## A three-level discriminator

Use the **same** phase transfer on two equally spaced adjacent transitions of a three-level probe. One physical record acts by a diagonal unitary with phases $0,\theta,2\theta$. Contrast V is normalized to the zero-splitting preparation, with matched losses. Arbitrary deterministic initial phases cancel in its modulus. Let $D=V_1^{-2}-1$ for an adjacent coherence and $D_2=V_2^{-2}-1$ for the outside coherence. For the fair geometric rule $D=4(1-\cos\theta)$, whereas the fair prompt mixture has $D=9\tan^2(\theta/2)$. Eliminate θ instead of relying on a lifetime.

| Rule | $D_2$ from D | $V_2$ after $V_1=1/\sqrt5$ |
|---|---|---:|
| Geometric, fair | $4D-D^2/2$ | .333333 |
| Ordinary exponential, additive gap | $4D$ | .242536 |
| Prompt mixture, fair tail | $4D/(1-D/9)^2$ | .137568 |

The geometric formula uses $0\le D\le8$. At the pole of the prompt expression take $V_2=0$. More generally the first rule uses $4D(1-D/K)$ for $K=4s/(1-s)^2$, and the last uses $4D/(1-D/L^2)^2$ for $L=(1+s)/(1-s)$. As $s\to1$ both can approach the continuum on any bounded range. A test needs finite sensitivity or an independently bounded return probability. An arbitrary distribution of counts can match finite harmonics. No conclusion about all discrete clocks follows.

**Implementation and controls.** Prepare a balanced superposition of three distinguishable paths at the same total energy, using compensating reference levels for any internal gaps. Couple all three to one unobserved counter, then read both quadratures of the three pair coherences with calibrated recombination and retained loss outcomes. A population-only measurement on an uncoupled reference cannot expose these relative phases. Verify equal adjacent gain, orientation and additive per-record phases with single-record runs. An opposite-signed step on the second transition can give unity instead of the stated outside contrast. Verify no extra spectral filtering, detector imbalance, differential spin reset or variable entrance mixture. Randomize phase settings and include reversed transfer, the zero-gap reading and deliberately correlated launches. Fit the full joint probabilities to account for boundary bias in the modulus. A different return law for each gap, or a classical program varying with the chosen gap, defeats the test.

At the table's calibration the [calculation](clock.py) gives about 2,854 and 2,977 trials per quadrature per gap for the geometric and prompt alternatives in a first-order normal design with family size .01, two two-sided tests and 90% power. Assume ideal ±1 outcomes with per-trial variance bounded by one, independent equal-sized measurements, two quadratures per gap, and include uncertainty of $V_1$ by the larger slope of the candidate and exponential transfer curves. This excludes normalization runs and the second adjacent-gap check. It is a planning estimate. [Results](clock.log).

**Different predictions need different constraints.** LAW-0491/0492 varied harmonics of a compound Poisson phase rate and bounded incident flux. Here the observable is the coherence **at exit** and no flux or elapsed time appears. LAW-0494 needs fixed signed routing, LAW-0495 needs a load derivative and independent sources, LAW-0497 needs a specific uniform transport chain, and LAW-0498 needs product preparation and energy-sector access. Positivity alone supplies none of these assumptions. For example a fully coherent fixed-shell exchange can violate the product-reference inference, and a nonuniform chain violates the uniform-chain coefficient. The single and double record theorem above is a genuine common test for the specified family. The [projection theorem](projection.md) gives five conditional corollaries. A derivation from conservation and finite information alone remains unavailable. Their independent assumptions should not be hidden inside a restatement of Cauchy–Schwarz.

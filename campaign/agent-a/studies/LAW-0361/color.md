# A gauge-covariant probe of ordered transport

[Design](colorplan.md) · [Independent rail evaluator](color.py) · [Numerical checks](color.log)

**An imaginary difference of −.04237 is possible with oriented SU(3) transport.** Neither commuting path phases nor the fundamental SU(2) singlet trace can give this difference in the fixed apparatus. Neutral three-level systems can copy it exactly. Moreover, measurements on each generator separately cannot predict its sign. The test measures a property of the implemented transformations. It supplies neither a gauge group nor the dynamics of a gauge field.

## Including charge without postselecting on survival

Use a rank d internal fiber on each of four rails. One particle is in the defining representation and a spectator in its conjugate. Prepare the normalized singlet at the origin. Each forward shift from rail j to j+1 has link $L_j$. Include a return line $R_j$ from each output to the origin. The closed transport on that output is $W_j=R_j L_{j-1}\cdots L_0$. Local frame changes $G_j$ conjugate the forward map at its ends and change the returns to $G_0 R_j G_j^\dagger$. Thus each $W_j$ changes by conjugation at 0 and the singlet overlap is $u_j=\operatorname{tr}(W_j)/d$. A bare chain with the return lines omitted has no such closed invariant. One can set its forward links to identity recursively. The extra closed paths are a physical resource.

Let S be the linked forward shift, $T=(1-e)I+e S$, $e=\xi/64$. Complete each collision with fresh degenerate dump modes via
$$
 D=\begin{pmatrix}T&\sqrt{I-TT^\dagger}\\
 \sqrt{I-T^\dagger T}&-T^\dagger\end{pmatrix}.
$$
This is unitary by singular value decomposition. The dump transforms in the same representation, so this completion is covariant. D acts on a single excitation and preserves a common bare energy and total Abelian particle number. The clock rotation can be diagonal in its energy basis. Neither argument accounts for preparing the background links, transporting flux between charges, the reference clock, or resetting the sinks. The square-root blocks need not be local on a spatial lattice. This test does not implement a dynamical Gauss law.

The return row has entries $c_j R_j/\sqrt{402}$ for $c=(1,-9,16,-8)$. It is a coisometry, so a lossless analyzer can include it as one output. Interfere the signal with an undisturbed copy on the other branch of a path qubit. Read X or Y of that qubit with the usual phase choice. An amplitude in a dump or any orthogonal final mode contributes zero to the mean and retains its shot noise. All launches remain in the denominator. With $N\sim\mathrm{Pois}(64)$ the complex mean and its joint value with an independent clock qubit sharing N are
$$
 F_W(t)=\frac{e^{-t}}{\sqrt{402}}\sum_{j=0}^3 c_j u_j t^j/j!,\qquad
 E[\text{probe}]=F_W(\xi),\quad
 E[\text{clock}\cdot\text{probe}]=e^{64(q-1)}F_W(\xi q),
$$
where $q=\exp(i\arcsin(3/64))$. These follow by binomial expansion of $T^N$ and Poisson averaging. Each complex product requires several independent Pauli settings. The quoted sample size below covers only the two single-probe Y means. An independent block iteration with random local frames checks the formulas, total dump plus surviving norm, and unitarity to 1e−10. At ξ=1 the loss probability in the probe branch is .68882 regardless of the displayed transport.

## Which comparison survives?

Fix the first three words to $I,A,B$ and reverse only the last word $K=ABA^\dagger B^\dagger$ to $K^\dagger$. The oriented difference in Y means is
$$
 \Delta_Y=-\frac{8 e^{-\xi}\xi^3}{3\sqrt{402}}\Im\frac{\operatorname{tr}K}{d}.
$$
All commuting labels give $K=I$. Every SU(2) fundamental matrix has real trace, even for anticommuting $i\sigma_x,i\sigma_z$ which give $K=-I$. In SU(3) put $A=\mathrm{diag}(1,\omega,\omega^2)$, $B|j\rangle=|j+1\bmod 3\rangle$, $\omega=e^{2\pi i/3}$. Then $K=\omega I$. The center phase is visible relative to the bypass. The two SU(3) generators both have trace zero. Taking $A^*$ instead of A preserves the individual spectra and reverses the sign. Taking B=A keeps the spectra and removes the contrast. Hence the joint orientation must be stipulated or calibrated through an additional reading.

|Case at ξ=1|Mean Y for K|Mean Y for reversed K|Imaginary part of joint / product of means, forward|
|---|---:|---:|---:|
|Scalar identity|0|0|−.152597|
|Anticommuting SU(2)|0|0|+.033477|
|SU(3) clock and shift|−.021187|+.021187|+.037663|
|SU(3) commuting, same spectra|0|0|+.515796|

The large last ratio has a small denominator, with mean probe −.006116. It is sensitive to readout bias. At 200,000 independent ±1 starts per orientation, Hoeffding and a union bound give simultaneous coverage at least .95 for the difference with total error $2[\sqrt{2\ln(80)/200000}+.0025]=.01824$. This budget separates −.04237 from zero even allowing one margin on each. At ξ=.25 the predicted difference −.001402 is too small. Independent calibration of relative path phases is essential. A programmed return phase on the fourth rail alone can fake a center element.

**Review correction.** The first evaluation swapped A and B everywhere for the zero-trace SU(3) control. This leaves the recorded numbers unchanged for that pair but would contaminate the comparison for unequal generator traces. The replay explicitly keeps rails 1 and 2 fixed. An extra unequal-phase U(1) control checks that correction. The two rank-three rivals share the same single-generator spectra. This challenges extrapolation from scalar delay to charged matter without a measured choice of closed transport.

## What strong scrambling does and does not imply

For independent Haar SU(d) generators with d≥2 and exactly reused inverses, averaging A sends $ABA^\dagger$ to $I\operatorname{tr}B/d$. Irreducibility gives $E|\operatorname{tr}B|^2=1$, hence $E u_3=1/d^2$. If both return operations instead use fresh independent matrices, the result is zero. At ranks two and three the 40,000-sample frozen means are .25536 and .10934 in real part, versus refreshed −.00298 and .00079. In particular a residual commutator signal can arise from repeated transport even when each separate trace averages to zero. Frozen center factors also cancel in the word. No area law, string tension, pion radius, weak chiral coupling, or nuclear binding follows from this test. Deducing confinement would require a dynamical measure and loops over independently varied areas and contours.

Durations use the supplied clock angle and exposure. Lengths and loop geometry are supplied. A metric with matched records and even a neutral interferometer with the same matrices survive. A stronger experiment would monitor the electric flux and its energy while changing the path of an independently prepared charged singlet.

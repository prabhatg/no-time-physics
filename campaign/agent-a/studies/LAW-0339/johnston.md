# Which equal-event term, and which detector?

[Agent B #719](https://github.com/prabhatg/no-time-physics/pull/719) recommended testing a Sorkin–Johnston (SJ) state and its Feynman kernel on the same orders. The result depends decisively on the real diagonal. [Protocol](sj-plan.md) · [Evaluator](sj.py) · [Data](sj.dat) · [Outputs](sj.log)

## Two conventions with identical commutators

Write $G=D^{-1}$, $\Delta=G-G^T$, $Y=|i\Delta|/2$, $W=(i\Delta)_+=Y+i\Delta/2$. With the convention of [Johnston, equations 30–34](https://arxiv.org/pdf/0909.0944), orient the propagator consistently with matrix transposition. For a strictly causal retarded matrix the Feynman matrix has real part equal to the symmetric retarded part and imaginary part Y. The paper's time ordering of the equal-site term is $iW_{ii}$, which is purely imaginary. Its identity with the retarded formula uses **zero retarded diagonal**. Here D has unit diagonal, so G has unit diagonal too. Replacing G by G−I changes neither Δ nor W. The two extensions are

$$
F_{\rm keep}=G+iW=(G+G^T)/2+iY,\qquad F_{\rm strict}=F_{\rm keep}-I.
$$

A change of the orientation convention can conjugate phases. Throughout this study the sign is fixed by the displayed equation. Neither an adjustable imaginary mass nor a real contact follows uniquely from the antisymmetric part. In particular the real contact is invisible to every measurement of W.

* **Keep.** For every finite order and μ≥0, $|\det F_{\rm keep}|\ge |\det G|=1$. The [Hadamard proof](sjorders.md) works even when Y is singular. For invertibility alone take the imaginary part of $v^*Fv=0$. Positivity gives Yv=0, hence Δv=0, so Fv=0 forces Gv=0. The latter is impossible for a nonzero vector. [Independent spectral projectors](sjarb.md) enclose 68 determinants, including the 21-event pole with magnitude 1.31204094 at the primary mass.
* **Strict.** Any two events with identical strict past and future give equal rows and columns of G−I because the corresponding rows and columns of C agree. Their difference is annihilated by G−I, its transpose and Y. Thus the strict prescription already has zeros on a two-site antichain. On the 9,3,9 example it has at least 18 independent null vectors, with numerical nullity 18. A reduced integral on a quotient space would require a new measure. This is a failure of the full-dimensional determinant prescription, not an inconsistency of the SJ state.
* **State consistency.** Even for an isolated initial event W=0. Appending one successor with coefficient c gives $Y=|c|I/2$. The old site's variance changes from zero to |c|/2. This global state is not restriction-consistent for that extension. It could still describe a boundary-conditioned state. The event preparation instead leaves old X statistics unchanged. It gives a different covariance with the same commutator.

## Why the source correlator leaves the amplitude open

If a complex symmetric F has positive-definite imaginary part then $\mathrm{Im}(F^{-1})=-F^{-*}(\mathrm{Im} F)F^{-1}$ is negative definite. The integral of $\exp(-ix^TF^{-1}x/2)$ converges. Whiten the positive real part of $iF^{-1}$ and orthogonally diagonalize its remaining imaginary part. Each real coordinate contributes the continuous Gaussian square root, so with two copies the integral after the conventional per-site constants is det F. Extend by adding $itI$ and taking $t\downarrow0$ when necessary. We used one such *relative* complex amplitude. Multiplying the path integral by an arbitrary geometry-dependent constant leaves its zero-source-normalized generating functional and every fixed-order correlator unchanged. Normalizing each branch sets its inclusive weight to one.

The [unitary compression identity](sjarb.md) gives a concrete counter-test. With a filled spectral subspace and number-resolved return detector the probability is $|\det F|^{-2}$. Thus the determinant rule and the detector can prefer opposite alternatives. For the fourth pair the squared amplitude ratio is about 1.246, while the return probability ratio is about .803. The return detector uses extra resources.

## Readable comparisons

|First / second|Magnitude of det F ratio|Phase, radians|Ideal visibility|
|---|---:|---:|---:|
|025413 / 134052|.768067|−.647975|.966167|
|410352 / 315024|1.152050|−.404658|.990066|
|50476213 / 46072513|1.134600|−.484216|.992079|
|56104732 / 52607413|1.116084|−.700352|.993999|

The fourth one-real-field phase would be −.350176 modulo π under a continuous square root. It misses the earlier π/2. An optical emulator could encode the two equal-prior histories in paths, implement heralded, equally calibrated complex gains, remove all distinguishing registers and scan a phase plate. Conditional on a valid herald the plus-port probability is $[1+V\cos(\theta+\arg z)]/2$, $V=2|z|/(1+|z|^2)$. Include failed heralds and inconclusive trials per launch. The phase sign depends on which path receives the plate. A photonic switch alone does not implement these nonunitary gains or select their normalization. A two-path fringe is reproducible by classical waves.

On the eight L=0 settings, take the product over odd settings divided by the product over even settings. For flat transport the complex SJ ratio has magnitude 1.064006 and phase .319654. The damped complex control gives 1.080304 and .005302. The pinned graph gives .914667 and zero. None of these amplitudes is a probability. Under the specified U(1) phases the SJ values become .873742 and −.821762. For the SU(2) doublet $(I,i\sigma_z,i\sigma_x)$ they become .880903 and −.441064. The extension uses adjoints and comparison to two flat colors, with the specified covariant sum of path amplitudes. Local unitary frame tests pass. The independent source-free branch normalization would erase these fixed-order partitions.

For equal-amplitude preparation followed by the programmed weights and $e^{iA}$, normalize the eight-component amplitude once and mix it through the orthonormal Walsh matrix. The first output probability is .260639 versus .125 after complete path dephasing. Its even–odd interference contribution is +.104589. [All exits](sj.log) sum to one. The [class sums](sjorders.md) use a different erasure experiment and are quantum measures, not a normalized port distribution.

Endpoint variance also fails to give the pinned resistance. Calibration fixes 000 to length one. At 001 the SJ variance predicts 1.4135 against .6. At 111 it predicts 2.7899 against 1/3. This is a failed transfer between instruments. The SJ clock fails independently in the [single retest](sjclock.md).

In [sj.dat](sj.dat) each row gives μ, L, switch setting, strict nullity, resistance, endpoint variance, relative ruler error, bare action, event overlap (real and imaginary), then complex amplitudes in order SJ, damped, pinned, U(1), SU(2). The log retains mass controls, connected poles, three-switch contrasts, frame checks via assertions and mixer outputs.

## The trace onset from #719

[LAW-0338 gave the walk proof](../LAW-0338/spectral.md). For the complex unit spring stiffness of that study, a cyclic word surviving the third difference needs all three distinct edits and at least three inter-arm passages. Each passage costs at least 2d unchanged steps. At equality there is one diagonal edit per arm at the same junction. The nearest route is unique and retraces every transport phase. There are two ends, two cyclic orders and 6d+3 origins. Hence the first trace power is 6d+3 and its coefficient is $4(6d+3)=12(2d+1)$. At d=0 only the two common diagonals can contribute and the cubic inclusion-exclusion coefficient is six at each. [Lean](Record.lean) verifies the threshold from the three distance inequalities, equality case, cardinality and cubic identity. The graph-to-word argument and Gaussian integration are analytical. The trace statement concerns that stiffness, with no inference of the same onset for det F.

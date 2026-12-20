# Independent mathematical review of coherent feedback

[Initial design](audit-plan.md) · [Four-arm extension](phase-plan.md) · [Independent evaluator](audit.py) · [Outputs](audit.log)

I used the frozen [event rule](plan.md) and the earlier four rank pairs, without importing the main calculations or numerical predictions. The independent script builds each past using direct interval counts. Run `python -B audit.py > audit.log`. The quadrature units, initial vacuum, supplied rank identities, isolated branch and external phase reference are common calibration. The review attacks identification under changes that preserve parts of that calibration.

## A failed transfer and a repair

At the final event write d for the difference of translations $h_Q-h_P$ and t for their sum. Multiplying the two conditional wavefunctions gives a Gaussian centered at t/2 with variance 1/2, times $\exp(-d^2/4-i x d/2)$. Integrating over x gives $\exp(-5d^2/16-i d t/4)$. If the shared old record is centered Gaussian, let $v=\mathrm{Var}(d)$, $w=\mathrm{Var}(t)$, $c=\mathrm{Cov}(d,t)$. A second Gaussian integral yields

$$
\langle P|Q\rangle^{-2}=1+5v/8+i c/2+(vw-c^2)/16.
$$

The square root is continuous from coincident histories. With two old incomparable sites, insert a final event into the second ranking at the three possible slots. The resulting words are 210, 201, 102, with respective translations 0, 8y/9, 8(x+y)/9. The first and second adjacent comparisons both have $v=c=32/81$. Their Gram terms $vw-c^2$ are 0 and 4096/6561. The visibilities are **.89000149 and .87671588**. Difference variance alone fails, even with the covariance c retained. Recording the joint second moments of both controls repairs this transfer under the stated preparation.

## Matched-order comparison

For $H_P=D_P^TD_P-i(D_P+D_P^T)/2$, integrate the complex Gaussian with matrix $(\bar H_P+H_Q)/2$ by successive Schur complements. Each pivot has positive real part, so its individual square root uses the positive-real-part branch. The product of pivots gives the exact rational complex inverse squared overlap. A second evaluation whitens the real part and diagonalizes the imaginary part by real congruence. They agree to absolute 1e−10. The overlap phase must be tracked through these steps because a single square root of the determinant may select the wrong sign.

|Pair P / Q|One-field overlap|Visibility across alignments|Triangle phase, radians|
|---|---:|---:|---:|
|025413 / 134052|.454457 + .026560i|.284949–.585815|.120645|
|410352 / 315024|.363821 − .041676i|.271430–.787895|−.071422|
|50476213 / 46072513|.335563 − .059733i|.181445–.672426|−.132925|
|56104732 / 52607413|.367672 + .002301i|.174934–.604537|.086135|

The first rank supplies the common register labels. The range enumerates all permutations of Q's registers only, using floating determinants and independently recomputing the selected extrema by exact pivots. Simultaneous relabeling preserves the answer. A separately switched alignment represents physical routing, an extra operation. Unmarked order statistics do not determine its cost or choice.

A scalar gate contributes π/2 at each event for each unordered pair of strict predecessors. This uses information within the event past and vanishes on isolated registers. It is invisible to all fixed-order field tomography, response and ideal oscillator energies. The controller must supply a relative phase. With 13 versus 11 predecessor pairs in the fourth comparison, its dark probability shifts from .316164 to .683836. An empty-control calibration alone is inadequate. A zero-field bypass applying this same phase would detect it. A per-field phase evades that bypass.

Let Ω denote the isolated order. The triangle product $\langle\Omega|P\rangle\langle P|Q\rangle\langle Q|\Omega\rangle$ cancels any arm phase shared between scans. Each recorded inverse squared product has nonzero imaginary part by exact arithmetic. The output table reports its phase. A different apparatus phase for each pair would defeat this cancellation.

## What a calibration tree fixes

When the observed branch state is exactly pure, an additional unobserved marker must factor from it. Let the markers in arms Ω,P,Q be respectively $(1,0),(1/2,\sqrt3/2),(1/2,\pm\sqrt3/2)$. Both Ω edges of the triangle have identical complete scans in these two rivals, with half their ideal visibility. The P,Q coherence factors are 1 and −1/2. The fourth dark probability is .316164 or .591918. Preparing an extra marker and coherently controlling it are the new costs.

More generally if $a=\langle\Omega_m|P_m\rangle$ and $b=\langle\Omega_m|Q_m\rangle$, the remaining factor is within radius $\sqrt{(1-|a|^2)(1-|b|^2)}$ of $\bar a b$, by resolving parallel and orthogonal components. The bound is sharp with a sufficiently large marker space. A connected tree of exactly saturated visibilities forces all markers collinear. If its full complex fringes are calibrated, their relative phases are then fixed too.

## Three arms admit a classical random-phase model

This additional test followed the triangle calculation. Every three-arm positive semidefinite coherence matrix with diagonal 1 is a mixture of phase matrices. Indeed write it $V^*V$ of rank r. For $r\ge2$, Hermitian r by r matrices have real dimension $r^2>3$. A nonzero H therefore solves $\mathrm{diag}(V^*HV)=0$. It must be indefinite because the columns span. Varying $V^*(I+sH)V$ to each positivity endpoint decomposes the original into two lower-rank matrices with the same diagonal. At rank one each entry is a product of unit phases. The script reconstructs each tested triangle at S=0,1,2,4,8 to 1e−10 with at most four atoms. Thus a nonreal triangle phase alone cannot rule out a shared random phase process. This reproduces port statistics. It supplies no model of the full matter readouts.

## Four arms can reject this rival with an additional control

The [extra protocol](phase-plan.md) uses two events. Choose the isolated branch Ω, the single-link state, and two copies of that state with the child rotated by π and π/2 respectively. The rotation is $B e^{i\theta N} B^*$ with $B=e^{ix^2/2}$ and N the unit oscillator number operator. It preserves the isolated output and requires a coherent phase-space control. Each pair scan must address the same four paths and the same distribution of hidden variables, with no setting-dependent phase offsets.

For a common random phase realization divide all four unit scalars by the isolated one. Let X,Y,Z be the other three scalars minus 1. Then $\mathrm{Re}\,X=-|X|^2/2$ and likewise for Y. Hence $|\mathrm{Re}\,X|\le |X+Y|$. By comparing $|1+iX|^2$ to $|1+Z|^2=1$,

$$
|{-2\,\mathrm{Im}\,X+|X|^2}|\le 4|Z-iX| .
$$

Thus $|\mathrm{Im}\,X|\le |X+Y|+2|Z-iX|$ and after averaging

$$
M=\|X\|^2-3\|X+Y\|^2-8\|Z-iX\|^2\le0.
$$

Each term is a quadratic form of the coherence matrix, so two-port phase scans suffice. For the quantum calculation replace the scalars by branch vectors and form the same differences. Remove the common chirps B. Conditional on old position y with density $e^{-y^2}/\sqrt\pi$, the child is coherent with amplitude $\alpha=(1-i/2)\kappa y/\sqrt2$ and overall phase $-\kappa^2 y^2/4$, with $\kappa=\epsilon/(1/2+\mu)$. Rotation multiplies α by $e^{i\theta}$. Its overlap with Ω after averaging is $[1+(5+4i)\kappa^2/16]^{-1/2}$. Two rotated branches have overlap $[1+5\kappa^2(1-e^{i(\theta_j-\theta_i)})/8]^{-1/2}$. The leading excitation rotates with the first power of the phase, giving $M=5\kappa^2/16+O(\kappa^4)$.

|ε at μ=1/16|M from the supplied preparation|
|---:|---:|
|1/64|+.00023666949|
|1/32|+.00089333798|
|1/16|+.00272852210|
|1/8|−.00206925757|
|1/4|−.18570982845|
|1/2|−2.31628993880|

The [144-bit ball calculation](audit.log) certifies the signs. The primary ε=1/2 does **not** violate this inequality. Weak coupling does. Conservatively, an absolute error e per complex coherence perturbs M by at most $(4+3\cdot16+8(2+\sqrt2)^2)e$ by the triangle inequality. At ε=1/16 a common bound e below 1.8e−5 is sufficient. The test needs precise phase and visibility calibration and inclusive detection.

The exclusion concerns scalar unit-modulus random phases. Classical multimode waves with path-dependent vector amplitudes can reproduce any such Gram matrix by factorization. Loss, path-dependent preparation or context-dependent readout can invalidate the scalar restriction. The additional rotations, phase reference and matched physical wiring are external resources. No intrinsic duration or metric length has been selected.

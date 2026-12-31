# Independent mathematical challenge · How much geometry survives a change of instrument?

[Trial](gate.md) · [Independent check](mathcheck.py) · [Output](mathcheck.log)

I received the trial and the request to test the mathematical premises. The calculation uses no empirical inputs and no shared solver. **A common quadratic form follows for the response per calibrated operation.** Identifying that form with geometry in a material frame requires extra information. There are also exact restrictions on which sectors the argument can cover.

## A short proof of the dimension

Use the real space of Hermitian responses, with bracket $[X,Y]_h=-i(XY-YX)$ and inner product $\mathrm{tr}(XY)$. Closure under the bracket is a physical assumption on the control family. A generic commutator can generate a rotation unavailable as a transport kick. Cyclic trace gives a positive invariant inner product and skew adjoint action. Work in finite dimension.

1. Every nonzero H has centralizer of real dimension one inside the response space. Otherwise a commuting, linearly independent pair is simultaneously diagonalizable and some nontrivial linear combination vanishes on a common eigenvector. This violates the requirement that every nonzero response be invertible. In particular the algebra has rank one.
2. Pick H of unit norm. Noncommutation and the previous step guarantee a positive rotation frequency of its adjoint action. Take the smallest, λ, and an orthonormal plane X,Y on which $[H,X]_h=\lambda Y$ and $[H,Y]_h=-\lambda X$. The Jacobi identity puts $[X,Y]_h$ in the centralizer of H. Invariance fixes it to $\lambda H$. Dividing the three generators by λ gives the spin algebra.
3. The orthogonal complement of that triple is invariant under the triple. In its complexification the rotation frequencies divided by λ are the spin weights in absolute value. A nonempty complement would contain an integer-spin block with a zero weight or a half-odd-integer block with weight 1/2. The first violates the centralizer condition and the second contradicts minimal λ. So the response algebra has dimension three. Injectivity transfers this count to the infinitesimal characters. It says nothing yet about graph growth, extra silent phase directions or a continuum limit.

The only representation input above is the standard finite-dimensional [SU(2) weight decomposition](https://www.math.columbia.edu/~woit/notes10.pdf), with the weights here half the integer weights in the mathematics convention. This is a conditional proof with standard Lie theory. Imposing nonsingularity only on a selected occupied branch invalidates step 1.

## What the topology costs

Now use the original Hilbert space representation. Choose oriented spin coordinates so $A(k)=(Vk)\cdot J$, where $[J_x,J_y]_h=J_z$ cyclically. All blocks see the same coordinates since these are the images of a single Lie algebra basis. Integer spins are impossible by the zero weight. Positive slopes in a half-odd-integer block j are $m\|Vk\|$ for $m=1/2,3/2,\ldots,j$. Spin 3/2 gives a factor of three between its two positive slopes despite exact closure.

Choose the Berry sign for which the positive spinor has charge +1 on an outward sphere in spin coordinates. This follows directly from the local section $(\cos(\theta/2),e^{i\phi}\sin(\theta/2))$ with connection $-i\langle u|du\rangle$. The orthogonal spinor has charge −1. The spin-j weight-m line is the symmetrized tensor with $j+m$ positive spinors and $j-m$ negative spinors. Its phase on patch overlaps is the product, hence its charge is $2m$. The positive subspace has

$$
C_+=\mathrm{sgn}(\det V)\sum_{\rm blocks}(j+1/2)^2 .
$$

Degenerate copies are covered by the determinant line of the positive bundle. Smooth higher-order terms do not close the sign gap on a sufficiently small sphere when the remainder is uniformly sublinear. The [test](mathcheck.py) also computes Berry flux directly from neighboring eigenvector overlaps on two grids for each spin through 7/2 in the half-odd-integer sequence. It includes spin one as a dark-mode control.

Thus $|C_+|=1$ enforces one doublet. The value one is supplied. If only equal absolute speeds are required, several identical doublets also work. Opposite chiralities in one purported block family cannot cancel in this argument. The paired response $\mathrm{diag}(X,-X)$ has bracket $\mathrm{diag}([X,Y]_h,[X,Y]_h)$, outside its own family for noncommuting X,Y. Independent nodes or sectors can of course have opposite charges. A spin-one radiation model has a longitudinal zero weight and needs a separate constraint. Its two-dimensional transverse subspace varies with direction. The elementary-sector proof cannot simply be applied to that moving subspace.

## A quantitative check for two contacts

Let T be a nonsingular map between the two independently calibrated phase spaces. Use $M=V_B T V_A^{-1}$ in spin coordinates. Three calibrated commands alone do not determine whether the conversion preserves their commutators. Compare transferring an infinitesimal echo with making that echo after transfer. The latter gives

$$
(Mu)\times(Mv)=\operatorname{cof}(M)(u\times v).
$$

Transport back through M and allow a known common reversal of orientation. The resulting linear map on echo outputs is

$$
E=\mathrm{sgn}(\det M)\,M^{-1}\operatorname{cof}(M)
 =|\det M|(M^T M)^{-1},\qquad M^TM=\operatorname{adj}(E).
$$

A signed bracket-preserving contact without reversal requires positive orientation. Exact equality $E=I$ yields equality of the two spin-normalized forms under T. For imperfect transfer the squared singular value in eigen-direction i is the product of the other two echo eigenvalues. In particular if all three eigenvalues lie in $[1-\delta,1+\delta]$ with $\delta<1$, the singular values do too. This gives a test of the size, as well as the shape, of the distortion. A common unknown echo gain multiplies all three inferred singular values and preserves their ratios. The script verifies the matrices exactly for all 11,808 nonsingular ternary 3 by 3 arrays. Rank loss prevents inversion and leaves the unobserved complement free.

For a single doublet the centered frequency form is $V^TV/4$. A higher-spin sector can pass the echo test while having a different maximum slope. Comparing phase coordinates needs a coherent, reversible T known independently of speed matching. A contact exchanging one conserved scalar charge need not intertwine the echoes. A loop of contacts can also have rotational holonomy even if each is an isometry.

## Two rivals and the records needed to break them

**Different material embeddings.** Two graph devices have the same moves, spin response, programmed phases, echo law, local conversion at a common origin, and return probabilities after each designated word. Embed the second graph at $x=Bj$ for integer label j and $B=\mathrm{diag}(2,3,1)$ in the first device's units. Program its impulse reader to respond to $B^{-T}q$. Then $(B^{-T}q)\cdot Bj=q\cdot j$ for every label and command, including closed impulse phases. At twice the operation frequency its physical axial speeds differ by factors 4, 6 and 2 from those of the first. Even synchronizing the clocks leaves factors 2, 3 and 1. Longer links require a different medium or local relays. All speeds can be kept below an external causal limit. This uses independent gains, clock resources and embeddings. A single origin does not conserve a full translation character by itself. The identity map of phase commands in this example is a controller calibration. If reversible conversion is independently demonstrated to be strictly local at every matched site on a spanning set, co-location rules out this rescaling there. A physical momentum standard common to both devices also distinguishes the impulse gains. Relabeling a calibrated impulse as a graph command would discard precisely that information.

**Identical low-energy geometry with different finite transport.** Even on the same graph with common clock and pitch, take $h_A(k)=\sum_i\sigma_i\sin k_i$ and $h_B(k)=(1+\sin^2 k_x\sin^2 k_y)h_A(k)$. Both are finite-range Hermitian hopping models. They agree on the entire linear response, all eigenvectors, all axial dispersions and all infinitesimal echoes. A spatially uniform spin-preserving species coupling g conserves graph quasimomentum. On a common positive eigenvector an exchange pulse of duration $\pi/(2g)$ has transfer probability

$$
P=\frac{g^2}{g^2+\Delta^2/4}\sin^2\!\left(\frac{\pi}{2g}\sqrt{g^2+\Delta^2/4}\right)
$$

in units with $\hbar=1$, where Δ is the energy difference. For $g=1/4$ the two models both give one on the axes. For $k=(\pi/4,\pi/4,0)$ the deformed model has $\Delta=1/4$ and gives .772813 against one for equal dispersions. This prospective comparison uses an externally timed pulse whose source must budget the energy change. An alternative contact with a programmed detuning correction could erase the difference. Independent free spectroscopy at the oblique phase controls for that rival. Full phase-independent elastic conversion with no work or recoil reservoir would be a substantially stronger premise than linear echo compatibility.

The first rival limits material interpretation. The second limits extrapolation to finite frequency and fastest propagation. Neither contradicts the shared infinitesimal form in calibrated spin coordinates.

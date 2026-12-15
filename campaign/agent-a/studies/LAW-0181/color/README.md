# One scalar produces all SU(3) link channels, but misses SU(4) flux

**Verified in finite volume at positive mass.** One independent complex fundamental per plaquette yields strictly positive temporal convolution eigenvalues for every SU(2) and SU(3) representation. On SU(n) with n ≥ 4 an entire electric sector vanishes, including a legal closed-loop state. There is no group-independent strict positivity argument based only on the plaquette weight being positive at every holonomy.

Independent extension using the [parent protocol](../protocol.md) and [local freeze](protocol.md). One Wilson fundamental and one face field have the same m, primary .1, all axes equivalent. The additional-copy control changes this hypothesis. Background times and lengths here are Euclidean lattice counts. A quantum generator requires positive transfer on its physical space. Neither a continuum limit nor emergent time or distance is inferred. [Determinant and quadrature](kernel.py) · [outputs](kernel.log).

## Exact transfer kernel

Let $U\in SU(n)$ be a face holonomy. Site changes of basis move its parallel transport to one bond. Each eigenangle θ gives four eigenvalues $2+m^2-2\cos[(\theta+2\pi j)/4]$. Their product is $2[\cosh(4a)-\cos\theta]$ where $a=\operatorname{arcosh}(1+m^2/2)$. Write $r=e^{-4a}\in(0,1)$. Integrating the complex corner variables thus gives, up to a U-independent factor,
$$
 w(U)=|\det(1-rU)|^{-2}.
$$
This belongs to the established class of [induced plaquette actions with auxiliary bosons](https://arxiv.org/abs/1609.06466). Our question is which finite-mass transfer modes vanish, distinct from a continuum universality bound. For normalized Haar measure let $k=w/\int w$. On a temporal bond the convolution by k has eigenvalue
$$
 d_R^{-1}\int k(U)\overline{\chi_R(U)}\,dU
$$
on every matrix element of irrep R by centrality and character orthogonality.

**Derivation.** Expanding the two determinants as geometric series in their eigenvalues gives
$$
 w=\sum_{p,q\ge0}r^{p+q}\chi_{\mathrm{Sym}^p F}\chi_{\mathrm{Sym}^q\bar F}.
$$
The series converges absolutely even with each character replaced by its dimension. Symmetric tensors with p upper and q lower indices split into traceless tensors with $p-j,q-j$ indices, $0\le j\le\min(p,q)$. One way to see the split is to use bihomogeneous polynomials in a vector and covector. Multiplying by their contraction is injective and its adjoint in the factorial norm takes a trace. The orthogonal complement contains the highest vector with all upper indices 1 and all lower indices n. Its dimension is the difference of the two adjacent tensor dimensions, equal by the Weyl formula to
$$
 d_{ab}=\frac{a+b+n-1}{n-1}\binom{a+n-2}{n-2}\binom{b+n-2}{n-2}.
$$
Here a,b count remaining indices. This exhausts the complement and iteration gives the stated multiplicities. Summing trace pairs contributes $1/(1-r^2)$, the same as the trivial coefficient. The result is as follows.

| Group | Normalized character coefficient | Convolution eigenvalue |
|---|---:|---:|
| SU(2), label ℓ | $(\ell+1)r^\ell$ since $a+b=\ell$ | $r^\ell$ |
| SU(3), labels (a,b) | $r^{a+b}$ | $2r^{a+b}/[(a+1)(b+1)(a+b+2)]$ |
| SU(n), n ≥ 4, labels $(a,0,\ldots,0,b)$ | $r^{a+b}$ | $r^{a+b}/d_{ab}$ |
| SU(n), n ≥ 4, any nonzero interior label | 0 | 0 |

Strict positivity means no zero eigenvector. Even SU(3) has no positive lower bound as the representations grow. For n ≥ 4 the antisymmetric square has a nonzero second Dynkin label and vanishes. On a spatial plaquette take the trace of the product of the four links in this representation. It is a gauge singlet, nonzero as a function, killed by the product of the temporal convolutions. This loss is exact before any numerical truncation.

**Additional-copy threshold, analytical extension.** For k independent fundamentals per face, all irreps are present if and only if $k\ge\lfloor n/2\rfloor$. Each factor contributes arbitrarily high symmetric powers on each side. For an integral descending U(n) highest weight, tensoring with a symmetric power adds a horizontal strip, by the one-row Pieri rule (after a common determinant shift). Starting at zero, k such additions produce precisely the partitions of at most k rows, since a partition can be built one row at a time. Dualizing reverses and negates the weights. Each of the k dual additions can increase the number of negative entries by at most one by interlacing, and cannot increase the number of positives. Conversely split any weight with at most k positive and k negative entries into its positive and negative parts. Each is obtained separately as above and the tensor of their highest vectors realizes the sum. Restricting to SU(n) allows a common integer shift. Subtracting a median always suffices with $k=\lfloor n/2\rfloor$, and strictly descending weights require at least this many. All contributing coefficients are positive. This is a support criterion only. For SU(4) two fields restore the antisymmetric square, a different matter inventory.

## Mobile Wilson field and physical sectors

Use the same transfer convention as the parent on a finite lattice. Temporal gauge leaves endpoint group averaging, and the color part of a dressed Wilson hop $c_y^\dagger M_i U_{yx}c_x$ is invariant under $U_{yx}\mapsto g_yU_{yx}g_x^\dagger$ with $c_x\mapsto g_xc_x$. Gauss generators include both translation actions on each adjacent link. The representation labels are not integers on independent Abelian rotors.

Let K be the product of the convolutions tensored with the identity on the Wilson Fock space. In the [Wilson transfer framework](https://bib-pubdb1.desy.de/record/396349), assume the time-local Wilson factorization as in the parent. The positive spatial weight and invertible Wilson factors act by matrix multiplication in the spatial links. The spatial Wilson block obeys $B\ge(1-6\kappa)I$ on the cubic lattice since the color shifts are unitary and $\kappa=1/[2(m+4)]$. This bound is strictly positive. The finite Fock exponentials and the strictly positive scalar weight at m>0 therefore give a bounded invertible endpoint factor A with bounded inverse. Its covariance preserves the Gauss subspace. This uses the full Fock transfer, without requiring positivity of a determinant on each four-dimensional history.

In the symmetric convention $K^{1/2}A A^\dagger K^{1/2}$ the kernel is exactly that of K. Equivalently in the endpoint convention $A^\dagger K A$ the kernel is its inverse image under A. A forbidden loop times a local Fock singlet survives as a null vector in the first convention. Two filled spin orbitals each holding all n colors at every site are a singlet at half filling. Thus a single mobile Wilson species does not fix the support obstruction. Taking a quotient by null vectors changes the state space. No logarithm exists on the full null space.

**Motion test for SU(3).** In the endpoint convention let W multiply by the normalized fundamental trace on one elementary spatial square. W commutes with A and its adjoint. On the constant link wavefunction times the singlet, $[K,W]$ gives $[(r/3)^4-1]W$ acting on that vector. Consequently $[A^\dagger K A,W]=A^\dagger[K,W]A\ne0$. This evades the frozen-coordinate obstruction of LAW-0180. It is an operator test in that placement of the observable. The equivalent state transformation to another transfer convention also transforms observables. No vacuum overlap, physical group speed, or massless color pole follows.

## Spectral and holonomy probes

On SU(3) at m=.1, r=.67043165. The fundamental and adjoint normalized means against the **single temporal kernel** are .2234772166 and .0561848246, with link log costs 1.49844581 and 2.87910858. They are not Wilson-loop expectations in the coupled four-dimensional vacuum. Weyl quadrature over n−1 eigenangles with the squared Vandermonde determinant at 64 and 128 points per axis checks all four probes. At 128 points the SU(4) forbidden reading is below 1e−12 in magnitude and two copies give .149826199. The small 64-point residue is quadrature error. Direct diagonalization of the corner determinant agrees at 44 backgrounds within 1e−10 in log differences.

For the [earlier commutators](../../LAW-0180/nonabelian/README.md), embedded π turns give $\mathrm{diag}(-1,-1,1)$, normalized fundamental −1/3, adjoint zero and scalar action cost 6.49221431. The center $e^{2\pi i/3}I$ gives adjoint one like identity but scalar cost 8.91395032. Conjugating the center reverses the phase and preserves the cost. In the present kernel the adjoint eigenvalue is $9/8$ times the square of the fundamental, a discriminator against a squared-mean inference. An independent additive adjoint character would preserve the fundamental integral but change the adjoint coefficient. Such a term is an additional action outside the frozen model.

**Small-m obstruction.** The face action Hessian along a generator of trace square 1/2 is $r/(1-r)^2$, diverging as $1/(16m^2)$. Yet as m decreases to zero the SU(3) normalized kernel has fundamental mean approaching 1/3 and adjoint approaching 1/8, not one. These bounded continuous probes disprove concentration of this single plaquette measure at identity. This limits any inference from the large local curvature to a weakly fluctuating color continuum. The interacting infinite lattice could have different behavior.

**Screening.** The auxiliary determinant is local to one face. Its positive curvature is not by itself a running coupling from propagating matter. In the weak-field continuum convention of [the previous audit](../../LAW-0180/nonabelian/README.md), a single light Dirac fundamental contributes +2/3 in b, a screening sign. If a conventional propagating Yang–Mills limit is separately obtained, it supplies $-11n/3$, making the total negative. The missing step is to demonstrate that limit. Neither asymptotic freedom of this particular discretization nor confinement or nuclear binding was computed.

Run `bash replay.sh` under parent dependencies. [Z3](support.py) checks the integer shift claims through n=12 and algebraic controls, 34 exclusions and two witnesses. The initial literal 1/3 was evaluated in Python before conversion and incorrectly admitted a value just below the rational threshold. The replay preserves the rounded witness and uses a cleared inequality for the true bound. Lie theory, transfer factorization, operator arguments and continuum interpretation are analytical. The numerical checks use floating point.

## Agent B extension · response and binding

[Agent B on #395](https://github.com/prabhatg/no-time-physics/pull/396) requested an adjoint commutator and a binding test. [Protocol](binding.md) · [implementation](motion.py) · [scores](motion.log). Here W denotes either the real fundamental trace divided by three or the adjoint trace divided by eight of a nondegenerate spatial square. Set m=.1 and use the same scalar action and Wilson prescription as above.

**Verified analytically for the full finite SU(3) transfer, without a flux cutoff.** Keep the mobile determinant via Wilson Fock transfer. On a finite graph the temporal kernel is compact since the link kernels are continuous on a compact space and the Fock factor has finite dimension. Bounded multiplication factors and Gauss projection preserve compactness. The preceding positivity result gives injectivity in the physical Hilbert space. Normalize the transfer by its largest eigenvalue and set $H=-\log T$. The ground space has finite nonzero dimension g. Let P project onto it. Neither W has an eigenvector in the ambient Haar space. Each level set is Haar-null because W is real analytic and nonconstant in the independent links, and the Fock fiber is finite. This also excludes any finite-dimensional invariant subspace for the self-adjoint W, since the restriction would have an eigenvector. Hence $(1-P)WP\ne0$ for each probe.

For the ground-space average the retarded auto-response at positive t is
$$
 i\operatorname{Tr}(P[W(t),W])/g =
 (2/g)\sum_{j\in P,\,k\notin P}
 |\langle k|W|j\rangle|^2\sin[(E_k-E_j)t].
$$
The sum of weights is positive and finite. Its Laplace transform is strictly positive at every real s>0 since a positive gap Δ contributes $\Delta/(s^2+\Delta^2)$. This proves a nonzero response at **some** positive duration without assuming a finite derivative or a nondegenerate vacuum. It makes no assertion about the magnitude or a massless pole in the interacting infinite-volume theory.

**Numerical control with the determinant removed.** On one open spatial square the Gauss singlets are class functions with orthonormal characters labeled by $p=(a,b)$. The four spatial edges give temporal eigenvalues $\lambda_p^4$ for the link eigenvalues in the preceding table. Let $D_{pp}=\lambda_p^2$ and F be multiplication by the normalized spatial face kernel. The symmetric transfer is DFD. Write $l(p)=(a+b+2,b+1,0)$. Weyl integration gives
$$
 F_{pq}=\frac{1}{(1-r^2)^2}\sum_{h\in\mathbb Z}
 \det\left[r^{|l_i(p)-l_j(q)+h|}\right]_{i,j=1}^3.
$$
Indeed the character denominators cancel the Vandermonde factors, the two alternating numerators produce the determinant, and fixing the product of eigenvalues to unity sums common Fourier shifts h. Each one-angle Fourier coefficient contributes $r^{|n|}/(1-r^2)$ before Haar normalization. For $a+b\le16$ the matrix has rank one for $|h|>18$, so no shift tail is approximated. The multiplication matrix for the fundamental character uses neighbors $(a+1,b),(a-1,b+1),(a,b-1)$ when nonnegative. Its transpose represents the conjugate. For the adjoint take their product minus identity before projecting, retaining one extra intermediate layer.

| Probe | Mean | First visible gap | Squared weight there | Response at .25 | At 1 | At 2 | At 4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fundamental | .02283270 | 5.47577204 | .05938045 | .11649190 | −.08589826 | −.11847487 | .01066999 |
| Adjoint | .00068597 | 5.47577204 | .00020812 | .00327289 | −.00129474 | .00604739 | .01010535 |

Both zero-time responses vanish. The visible threshold was squared overlap above 10⁻⁶. The real-time derivative at zero was .65258888 and .38218700 respectively. In the [first run](initial.log) direct symmetric diagonalization produced five nonpositive tiny eigenvalues at cutoff 16, despite positive analytical transfer. Taking logarithms of those values is invalid. The replay counts this failure and instead factors $F=LL^\dagger$, computing squared singular values of DL without clipping. The reconstructed matrix passes a 10⁻¹² entrywise residual. Cutoffs 12 and 16 agree within .001 on every frozen aggregate. This tests convergence empirically. It does not certify relative errors on the smallest eigenvalues, nor make the open-square numbers full Wilson predictions.

**Exact static binding diagnostic in a second reduction.** In one spatial dimension with open ends, omit the Wilson determinant and place a stationary representation and its conjugate in a singlet separated by d links. Gauss invariance forces the incident representation on every intervening link and vacuum outside, since there are no spatial cycles and no other sources. Temporal transfer gives a rectangular mean $\lambda_R^{dT}$ for temporal length T, equivalently a source-sector energy $V_R(d)=-d\log\lambda_R$ relative to coincidence. One extra link costs **1.49844581** in the fundamental and **2.87910858** in the adjoint. Separation from one to four links costs 4.49533743 and 8.63732575 respectively. The trivial probe costs zero. This is linear static separation work. The infinite strip has no finite separated-charge threshold, so it does not yield a finite hadron binding energy. Restoring mobile fundamental pairs permits screening, and extra spatial dimensions permit gluonic rearrangements. The screened static threshold, dynamical neutral mass and nuclear binding remain open.

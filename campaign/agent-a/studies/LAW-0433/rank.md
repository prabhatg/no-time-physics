# Why a third independent positive direction fails

The [assumptions](algebra.md) concern settings, an invariant ground state, a nonconstant probe and a restriction on where an intervention can be felt. The result is a conditional consistency test.

## A positive spectrum cannot hide in the third direction

Choose orthogonal primitive settings $P_1,\ldots,P_r$ resolving the identity. Put $H=\sum x_j P_j$. Commuting translations have a joint spectral resolution. For a bounded Hermitian A the vacuum two-point function is

$$
W(x)=\langle\Omega,A A_H\Omega\rangle
=\int_{p_j\ge0}e^{i p\cdot x}\,d\mu(p),
\qquad \mu(\text{all})=\|A\Omega\|^2.
$$

Here the sign convention is $U(H)=\exp(iG(H))$. The measure is the joint spectral measure in $A\Omega$. The commutator expectation is $D(x)=W(x)-W(-x)$. In the matrix version, every nonzero positive semidefinite spectral matrix has positive trace and therefore at least one positive diagonal frequency in any frame. For r ≥ 3 put such a frequency in slot 3, relabeling the other two slots. Some positive band in $p_3$ has nonzero measure. Set all remaining shifts to zero.

Choose a nonnegative smooth compactly supported frequency filter φ strictly inside the positive half-line, or the triangular filter of [window.md](window.md). Its inverse kernel k is integrable and satisfies $\int k(t)e^{ipt}\,dt=\phi(p)$. Then

$$
F(x,y)=\int k(t)D(x,y,t)\,dt
=\int e^{i(p_1 x+p_2 y)}\phi(p_3)\,d\mu(p).
$$

The reflected term disappears because $\phi(-p_3)=0$. In particular $F(0,0)>0$. But the opposed shifts $x>b_A,\ y<-b_A$ require $D(x,y,t)=0$ for **every** t. Therefore F vanishes on that rectangle.

For fixed real y, F is continuous up to the real axis and holomorphic for Im x positive, by the nonnegative first frequency and finiteness of the measure. Vanishing on a real interval implies vanishing identically. Indeed reflection across that zero interval extends the analytic function through it, and the identity theorem applies. Apply this first for every $y<-b_A$, then in y at x = 0 using $p_2\ge0$. This forces $F(0,0)=0$. Contradiction.

**Consequences.** No third independent positive shift with a nonzero excitation can coexist with the two-sided exclusion rule. Every slot can be tested in this manner. For r ≥ 3 the spectral weight of such a probe must be concentrated at zero. The theorem already follows from vanishing of the vacuum commutator on the cylinder, a necessary consequence of all-state no influence. The converse from vacuum vanishing to all-state commutation is invalid. The proof needs neither a free field nor a special form of the spectrum. It also explains why testing only nonsingular displacements numerically can miss a distributional failure. The argument uses bounded localized probes from the start.

[Lean](Work.lean) proves the rectangle implication given the one-variable uniqueness property and obtains its contrapositive. The spectral theorem, Fourier filter and complex boundary uniqueness are analytic inputs. [Z3](solver433.py) checks the opposite signs, frequency selection, finite-window geometry and dimension reductions. Neither formal check verifies the physical assumptions.

## Two surviving directions and what they mean

Requiring at least one independent separation gives $r\ge2$. Hence $r=2$. One positive setting alone is consistent, for example a two-level oscillator with translation parameter along a single real line. It has no second direction to which the isolation test can apply.

For the **complex** calibration algebra write

$$
H=\begin{pmatrix} t+z & x-iy\\ x+iy & t-z\end{pmatrix}.
$$

The two eigenvalues are $t\pm\sqrt{x^2+y^2+z^2}$. Thus positive increments obey $t\ge\|\mathbf x\|$, the determinant is $t^2-\|\mathbf x\|^2$, and the traceless component has three real dimensions. This is the familiar Hermitian description of the Lorentz cone. The consistency step selecting rank two is separate from this standard identification.

The cone gives a conformal structure. Choosing the identity matrix as time direction and the trace normalization chooses a frame and relative units. A simultaneous positive rescaling preserves order, and determinant intervals rescale in length. A radar convention using two null readings $t-r,t+r$ recovers t and r in those units. No absolute duration, meter, rest frame of nature or energy calibration follows. Reversing all arrows and the spectrum convention gives the same commutation graph. The ground-state convention supplies the orientation. A dimensional speed in meters per second cannot be obtained from this argument.

### A consistent realization and a cost

After selecting the rank, one existence example is the usual 3+1 massive free scalar net on the reconstructed additive space. Use bounded functions of smeared fields with compact spacetime support, e.g. the sine of a smeared real field, translated with that support. Its excitation spectrum lies in the future cone, and nonconstant smearings can excite positive frequencies. Commutators vanish for spacelike-separated supports because the Pauli–Jordan distribution has causal support. For a bounded laboratory the difference of its supports has finite norm. Opposite diagonal shifts beyond that norm leave all points of the two supports spacelike. This realizes the hypotheses and has strictly local operations on all states with the standard causal implementation of localized detectors. It is a familiar fixed-spacetime realization. We have not derived the field, its mass, a preferred vacuum, composite matter or such a detector implementation from an abstract algebra.

A finite-dimensional **total** Hilbert space with continuous translations cannot supply that example. Its two-point function is a finite exponential sum, analytic in every direction. The opposed open rectangle would then imply zero commutator everywhere even at rank two. Positivity removes nonzero spectral response. The finite-dimensional calibration algebra must be distinguished from the generally infinite-dimensional dynamical representation. An exact bandwidth cutoff on the primitive generator spectrum gives the same analyticity problem.

## Which other dimensions survive?

The obstruction counts independently variable primitive settings, not spatial components. Replacing complex Hermitian matrices with real symmetric or quaternionic Hermitian ones preserves the rank-two proof but gives two or five spatial components. A rank-two spin factor can have a Lorentz cone in other dimensions. The corresponding ordinary causal field nets provide rivals. Thus no universal dimension theorem follows from positive frequency alone.

Here is an optional stronger assumption instead of specifying complex scalars. Allow the calibration cone to be a simple Euclidean Jordan algebra, assume the same primitive-frame positivity and require a simple Euclidean Jordan composite of two identical calibrators with multiplicative rank and local tomography (multiplicative real vector dimension). At rank two, let n denote the full real dimension. By the classification, simple rank-four algebras have dimensions 10, 16 or 28, coming from real, complex or quaternionic matrices. The exceptional algebra has rank three. Only $n^2=16$ is a square. Thus n = 4, giving three independent traceless coordinates. This counting argument is related to existing reconstruction results and depends on strong composition assumptions.

**Composition attack.** If that very same rank-four composite can also act as an irreducible displacement calibrator with four independent positive shift slots and the same locality rule, the first theorem forbids nonzero propagation. A viable theory must explain why two probes may form a composite system without creating new independent translation directions. Sharing a single translation group between probes works mathematically but is an input. This is a concrete unresolved obstacle to unification.

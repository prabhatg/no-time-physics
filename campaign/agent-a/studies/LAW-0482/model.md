# When can the same mixer generate a turn and an exchange?

This is a finite-mode version of the symmetry reconstruction problem studied by [Medina Sánchez and Dakić](https://arxiv.org/abs/2306.05919). It uses neither an assumed homotopy between rotation and exchange nor the hypotheses of a relativistic quantum field theory. We give a three-mode obstruction with a finite tolerance and an experiment to test the composition rule. No claim of mathematical priority.

## 1. Specify the local moves

Use unembedded labels for complete modes. A preparation is a finite occupation vector with nonnegative integral entries. A phase on one mode acts by $e^{in\phi}$ on occupancy n. Phases and reversible mixing of any linked pair generate ordinary complex unitary changes of mode basis. A mixer can be realized by a two-level generator with off-diagonal coupling and a calibrated relative phase. Allow arbitrary connected triples. Paths of elementary mixers that have the same single-particle matrix must induce **the same many-particle unitary**, including the phase relative to vacuum, after known dynamical phases have been removed. Equivalently require a continuous honest unitary representation of U(3) on each such triple with compatible lifts on larger connected sets. This is a physical assumption about spectators. Merely observing every one-particle transformation would not imply it.

Let the multiplicity of occupation n in one mode be $d_n$. Require $d_0=d_1=1$, finite maximum K and independent state counts, so the joint torus weight $(a,b,c)$ has dimension $d_a d_b d_c$. This is a Hilbert space count, not independent thermal populations. No anticommuting field, spin representation, spatial rotation group, locality radius, physical dimension or clock speed is in this algebra. Complex amplitudes, their positive norm, the integral phase generator, accessible triples and an order of operations are supplied.

## 2. Why three modes suffice

Write $E_{ij}$ for complexified infinitesimal transfers from j to i. The representation implies $E_{ij}^\dagger=E_{ji}$ and
$$
 [E_{ij},E_{kl}]=\delta_{jk}E_{il}-\delta_{il}E_{kj}.
$$
For a vector w at $(j,0,0)$ the raising operator $E_{12}$ kills it. Hence $\|E_{21}w\|^2=j\|w\|^2$. This injects the weight space into $(j-1,1,0)$, so $d_j\le d_{j-1}$ for positive j. There are no gaps and all weights through K have multiplicity one.

Suppose $K\ge2$. The normalized state w at $(K,1,0)$ is killed by $E_{12}$ and $E_{23}$ by the ceiling and the floor respectively. Let $F_1=E_{21}, F_2=E_{32}$. Both $u=F_2F_1w$ and $v=F_1F_2w$ end at $(K-1,1,1)$. The first steps have squared norms $K-1,1$. The opposite raising operator still kills each intermediate state because it commutes with the first step. The new weight differences are 2 and K. For the overlap commute $E_{23}$ through $F_1$ to evaluate $E_{23}F_2w=w$. Thus
$$
 G=\begin{pmatrix}2(K-1)&K-1\\K-1&K\end{pmatrix},\qquad
 \det G=K^2-1>0 .
$$
This demands two independent final vectors in a one-dimensional space. Therefore K=1. An [independent audit](math-audit.md) finds a negative representation multiplicity by a different method and proves why **two modes alone** allow every K.

**Finite tolerance.** Normalize the paths by the predicted norms. The predicted magnitude of the overlap is $\sqrt{(K-1)/(2K)}<1/\sqrt2$. Even with both diagonal entries off by at most .14 and the magnitude of the off-diagonal off by .14, a one-dimensional Gram matrix is impossible. Its off-diagonal magnitude would be at least .86 but the allowed value is below .85. This is a tolerance on path amplitudes in the algebra, not on raw counts. Density-dependent transfer strengths or extra final states can evade it.

## 3. One phase inversion used twice

With K=1 the character is $\prod_j(1+x_j)$, the sum of all exterior-power characters. Equality of characters on the diagonal torus gives equality on every unitary by diagonalization. Complete reducibility and compact-group character orthogonality therefore identify the lift up to a change of basis. One can obtain the sign more directly.

Take the balanced real mixer H and one phase inversion Z,
$$
 H=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
 \qquad Z=\mathrm{diag}(1,-1),\qquad X=HZH.
$$
X interchanges the two labels with positive single-particle transfer amplitudes. On the saturated pair the two-mode sector is a line. H preserves the line, acts by h there, and $h^2=1$. Z acts by −1. Therefore the exchange represented by the same word HZH acts by $h(-1)h=-1$. There is no particle label to which an extra minus was attached. This is a **calibrated** swap. An adiabatic trajectory carrying additional gauge or path phases need not have that raw phase.

Now interpret two alternative modes as the orientation of **one** excitation. Their internally measurable coordinates are the population difference Z and the two interference quadratures X and Y=iXZ. The commutator word
$$
 C=XZX^{-1}Z^{-1}=-I
$$
is unchanged by stable scalar phases on X and Z when the inverses are actual inverses. It restores all three readouts and reverses the amplitude relative to an untouched path. Both effects use the same H and Z law. For a continuous check use $U(t)=\exp(-itY/2)$, with t an angle parameter. Conjugation gives $Z\cos t+X\sin t$ and $X\cos t-Z\sin t$. At one winding the amplitude is −I, at two it is I. The half angle can also be obtained by starting with a real two-component mixer of angle u and **measuring** the quadrature angle 2u. The commutator of the two half-turns and one such winding agree on amplitudes. Their path histories are distinct.

The resulting three internal coordinates have the rotation action of the traceless Hermitian 2 by 2 matrices under conjugation. The normalized pure-state projector $(I+\mathbf r\cdot\boldsymbol\sigma)/2$ obeys $|\mathbf r|^2=1$ by idempotence. Trace products define the internal metric, and the only determinant-one matrices acting trivially on every projector are ±I. This realizes the usual double cover *internally*. The two-mode state space and ordinary complex unitary control enabled that reconstruction.

## 4. Composites and the physical gap

For two identical localized copies comprising n elementary excitations each, exchange the blocks without internal excitation and subtract transport phases. In the ordered exterior product there are $n^2$ adjacent crossings. A common internal full turn on all n constituents gives $(-1)^n=(-1)^{n^2}$. On any irreducible spin-s subspace of the tensor product the central element has eigenvalue $(-1)^{2s}$, since the magnetic weights differ from s by integers. Integer orbital contributions leave it unchanged. This construction covers the elementary doublet and such composites, assuming a common rotation action, separable blocks, no extra topological sector and identical final internal records. It does not construct binding, independent fundamental bosons or massless helicity states.

**Agent B's first physical gate remains open.** An internal commutator is observable without a spatial manifold. Calling it a physical full turn requires a link between those modes and rotating material axes. The same array can encode two hyperfine states unrelated to mechanical orientation. Even a spinless exterior mode can have a trivial mechanical full turn. Once that link is supplied we recover the rotation sign. We cannot prove it for every allowed excitation in space. No pregeometric spin-statistics theorem or likelihood credit for emergent spacetime follows.

**The dimension conjecture has an immediate counterexample.** The hub and three leaves in the [exchange experiment](laboratory.md) fit in a plane and in three-space, with the same edges, amplitudes and two signs. Connected linear chains can compile mode mixers too. The identity $X^2=I$ excludes fractional scalar phases at every dimension because the representation factors through permutations. A planar braid retains a history that the representation discards. Even in two dimensions the possible exchange phases include both ordinary signs. With externally supplied Euclidean geometry, scalar representations for point exchanges in dimension ≥3 reduce to signs, and planar exchanges admit braid phases. Neither that classification nor the topology of a supplied rotation group is inferred from our operations.

## 5. Local dynamics and the price of the claim

One realization after the algebraic result is $H=\sum h_{ij}c_i^\dagger c_j$ with Hermitian h, finite graph range. Coupling to a charge-two source r by $g\,c_\uparrow^\dagger c_\downarrow^\dagger r+$ its adjoint conserves $N+2N_r$. Alternatively transfer a prepared pair from two reservoir ports with the same mixers. Removal uses the adjoint. Do not infer a statistics phase from the existence of a singlet. The number current into i on a link is $2\,\mathrm{Im}(h_{ij}\langle c_i^\dagger c_j\rangle)/\hbar$. Opposite currents cancel. Include the reservoir in continuity, supply work $\int\langle\partial_t H\rangle dt$ to switch pulses and allow recoil of the trap. This is local in the even fermionic observable algebra. A strictly local realization from commuting site variables may require strings or gauge constraints. We have not derived such a medium or relativistic microcausality. The [commuting-site control](physical-audit.md) conserves charge too and gives the opposite exchange.

The strongest premise is that one-body composition remains exact on the occupied space. The experimentally accessible difference is $[E_{ab},E_{bc}]$ relative to $E_{ac}$ with b occupied. A contact phase on a spectator can change the ratio without disturbing any isolated mixer. Testing that assumption is more informative than measuring a spinor sign alone.

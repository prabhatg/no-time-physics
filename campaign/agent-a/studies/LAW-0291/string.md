# Vacuum-subtracted string energy at fourth order

**Exact rational calculation.** Continue the [LAW-0290 fixed link-parity string](../LAW-0290/string.md) with both axial copies, amplitude cutoff four and all nine [original magnetic templates](stencil.py). The two-dipole state on the interior has the alternating horizontal and diagonal tensions of an infinite width-one string. Work in J units with $r=h/J$. This is the coefficient per extra longitudinal cell in perturbation theory before continuing to large r. The long finite string has two opposite signs at zero field. Four moves cannot connect signs once the support is longer than the union of four stencils. Vacuum is nondegenerate. Take that limit coefficientwise away from boundaries and winding.

For a directed step i adding $2w_i$, put $d_i=2(\|w_i\|^2+m\cdot w_i)$, and $x_i=1/d_i$ if allowed, zero otherwise. The diagonal unperturbed energy is $\sum m_b^2/2$. Vacuum uses m=0. Define the coefficients by $E=E_0+r^2 E_2+r^4 E_4+\cdots$. The perturbation is minus the adjacency matrix. Eliminating intermediate states gives

$$E_2=-\sum_i x_i,\qquad E_4=\sum_{i,j} x_i^2 x_j-\sum_{n\ne0}\frac{\left(\sum_{i\to n}x_i\right)^2}{d_n}.$$

Here n runs over admissible states after two moves, the origin is the initial configuration and $d_n$ is its excitation cost. The inner sum runs over first steps reaching n in one more move. This term retains interference. A blocked first step can still allow a final state through the reversed order.

**Why enumeration is local.** The 12 by 9 Laurent symbol of the undoubled generators has column rank nine at the rational point (2,3,5), checked exactly. A nonzero minor there means the columns are independent over the rational function field. Thus no finitely supported linear combination of translates is zero except the trivial one. In particular a non-return two-step final state determines the unordered pair of directed moves with multiplicity. Odd closed paths of finite support are absent. This argument does not assert full rank at each physical momentum.

For i≠j split the non-return term equally between the two orderings. Each ordered pair then subtracts $(x_i+x_j)^2/(2d_{ij})$ if the final state is allowed. For i=j use $x_i^2/d_{ii}$ only once. Disjoint moves cancel in the sum of the two orderings by the [Lean disconnected identity](Stable.lean), since $d_{ij}=d_i+d_j$ and each cutoff acts independently. Identical and opposite steps are treated separately. Subtract the vacuum expression. Only overlapping pairs with at least one step touching the string remain. If only the first touches, include both orders explicitly. A longitudinal translation reverses the string sign, absorbed by reversing both directed moves, so an anchor at x=0 suffices. The padded string used by the code spans −9 to 9, beyond the span of two overlapping stencils.

[Exact output](magnetic.log) for all nine generators gives

$$\frac{\sigma_{\rm fixed}}{J}=2-\frac{2957}{18480}r^2
-\frac{1097616970321588693}{419526154584561024000}r^4+\cdots.$$

The fourth coefficient is about −0.0026163255. Restricting to the two square copies of a single open ladder gives $2-37r^2/240-168689r^4/13824000+\cdots$. The ladder fourth coefficient is about −0.01220262. The fourth-order ladder estimate at r=1 is 1.833631, compared with 1.837419 for the previous small R=4 minus R=3 diagonalization. Different lengths and neglected orders preclude treating that difference as a truncation bound.

**Independent check.** [Direct finite recurrence](boxes.py) stores each full two-step state, sums its path amplitudes before squaring and has no linked-pair reduction. It reproduces the pair algorithm in all six finite tests at lengths 6,7,8 with either two square moves per cell or all nine generators anchored along a line. The latter is a finite template subset, not a macroscopic three-dimensional volume. The two ladder length increments recover the exact fourth coefficient. An initial development run mistakenly included adjacent parallel rows in the ladder control. The frozen second coefficient caught that mismatch before fourth-order scoring. The open ladder now excludes those rows.

**Unresolved phase question.** There is no controlled convergence estimate at large h/J. The ladder truncation even becomes negative at 3. A zero of this polynomial cannot locate a physical transition. The compact model still lacks two equivalent soft axial polarizations in the earlier [harmonic test](../LAW-0288/compact.md), while Einstein propagation here comes from an independent term. No shared deconfinement point, color Polyakov-loop transition or nuclear scale has been demonstrated. Introducing SU(3) at this stage would be an additional postulate.

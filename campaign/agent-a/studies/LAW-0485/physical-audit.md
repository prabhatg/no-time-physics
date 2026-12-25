# Independent physical audit · A finite route through the frozen-contact bound

The reviewer received LAW-0484's static gate bound and a proposed contact cost of $5\pi/3$ from rapid averaging. No target measurements or primary calculation code were used. The arguments here are analytical. [Code](physicalcheck.py) and [output](physicalcheck.log) verify a finite exact construction and controls.

## Scope and necessary action

Identify the symmetric pairs of a Cartesian spin triplet with complex symmetric three-by-three matrices. A real rotation acts by $X\mapsto RXR^T$. The scalar line $I/\sqrt3$ is the singlet, the traceless space the quintet. A common scalar contact on the three equal-address pairs projects onto diagonal matrices. In the frame removing calibrated one-particle evolution this projector is one on the singlet and a rotated rank-two projector $D(t)$ on the quintet. Assume nonnegative angular frequency $g(t)$, no leakage and no other pair evolution. Set $A(t)=\int_0^t g(s)ds$.

The singlet accumulates $e^{-iA}$. The quintet evolution $U$ relative to this line is $W=e^{iA}U$, with $\dot W=i g(I-D)W$. The target is $W=-I_5$. The five continuous eigenphase lifts starting at zero increase with slopes between zero and $g$, and their sum is $3A$. Indeed the local phase slopes are the expectations of the positive generator, or its compressed eigenvalues within a degenerate block. Integrate along a piecewise smooth drive. Equivalently, the trace norm length is $3A$, which must cover the sum of principal absolute angles. Hence

$$A\ge 5\pi/3.$$

Determinant congruence alone misses the cost of taking *each* eigenvalue to the antipode. The result is an action $\hbar A$, not dissipated energy.

## Five equal pulses attain the bound exactly

Let $R$ rotate by $4\pi/5$ around the positive unit axis whose squared components in increasing order are the three roots of

$$x^3-x^2+x/5-p=0,\qquad p=(5-2\sqrt5)/75.$$

Signs alternate at $0,1/10,1/2,1$. The roots sum to one and their squares sum to $3/5$. Write $Q$ for the quintet representation of $R$ and $D$ for the original traceless diagonal projector. Apply a contact of phase $z=e^{-i\alpha}$ followed by $R$, five times. One quintet step is $F=Q[I+(z-1)D]$.

Here is the identity that makes this finite protocol work. The eigenvalues of $Q$ run through the five fifth roots of unity, so $\mathrm{tr}\,Q=\mathrm{tr}\,Q^2=0$. The compression of $Q$ to the traceless diagonal subspace is the entrywise squared matrix $B=(R_{ij}^2)$ restricted to the plane perpendicular to the all-ones vector. The complementary scalar eigenvalue of $B$ is one. For $c=\cos(4\pi/5)$, $a=1-c$ and $b=1-c^2$, Rodrigues' formula gives

$$
\begin{aligned}
\mathrm{tr}\,B &= 3c^2+2ca+3a^2/5=1,\\
\mathrm{tr}(B^2)&=3c^4+4c^3a+18c^2a^2/5+4ca^3(2/5+3p)
+9a^4/25-12a^2bp+6b^2/5=1.
\end{aligned}
$$

The first identity holds also for the entrywise square of $R^2$, using $c=\cos(8\pi/5)$. Therefore $\mathrm{tr}(QD)=\mathrm{tr}(Q^2D)=\mathrm{tr}(QDQD)=0$. Expanding gives $\mathrm{tr}\,F=\mathrm{tr}\,F^2=0$. By Newton identities the first two elementary symmetric coefficients vanish. Unitarity conjugates these to the other two intermediate coefficients. Since $\det F=z^2$, Cayley–Hamilton gives $F^5=z^2 I_5$. Meanwhile the singlet acquires $z^5$. Their relative phase is $z^3$, so $\alpha=\pi/3$ works and the one-body orientation returns since $R^5=I$. The identity holds for any common pulse area, making a scan possible. This is an upper construction with five pulses, without a pulse-count optimality claim.

## Turning also costs action

Let $O(t)$ be the continuously turned physical basis, starting at identity, with angular-velocity vector $\omega$. Define $L=\int|\omega|dt$. Carry a real orthonormal pair $v_1,v_2$ of traceless diagonal matrices with the frame. For each $v$, $W^\dagger v$ and $v$ have identical speeds since $(I-D)v=0$. They start together and end antipodal. On the unit sphere with real inner product, their combined lengths are at least $\pi$. If $O(T)=I$, the transported $v$ returns exactly and $W^\dagger v$ alone travels at least $\pi$.

For a diagonal matrix with entries $d_i$ in the moving frame the squared speed is $2\sum_{i<j}\Omega_{ij}^2(d_i-d_j)^2$ with $\Omega=O^T\dot O$. Summing over the pair replaces each squared difference by two, giving $4|\omega|^2$. Hence the sum of speeds is at most $2\sqrt2|\omega|$. It follows that $L\ge\pi/(2\sqrt2)$ for open orientations and $L\ge\pi/\sqrt2$ for a restored frame. Restoring only the set of three projectors can permute the basis, so the stronger proof requires actual restoration. A jump is priced by its continuous implementation.

The naive five rotations cost $4\pi$. A shorter closed lift uses $O_j=R^{-j}H_j$, $0\le j\le5$, with $H_0=I$ and successive left multipliers $A,A,C,C,C$, where $A(x,y,z)=(-x,z,y)$ and $C(x,y,z)=(z,x,y)$. The signed permutations preserve diagonal contact. Apply the contact in frames $O_0,\dots,O_4$, rotating with the interaction off between pulses and returning to $O_5=I$. Equivalently use the original contacts followed by physical one-body rotations $O_{j+1}^TO_j$. The two turns of 0.950385 and three of 0.973421 radians cost **4.821032 radians** in total. Dynamic programming checks minimality only among signed lifts of this particular ordered orbit.

## Imperfect gates and a discriminating control

For a coherent gate on the six-dimensional code with average pure-state target fidelity $f>11/21$, let $r=\sqrt{42f-6}$. The optimized squared Frobenius error modulo global phase is $12-2r$. A relative quintet eigenangle displaced by $\delta$ from $\pi$ contributes together with the singlet at least $4-4\cos(\delta/2)$ to that error. Thus every relative angle is within $\epsilon=2\arccos((r-4)/2)$ of the antipode. Replacing $\pi$ by $\pi-\epsilon$ in both lower bounds is valid. For example $f\ge.99$ requires $A\ge4.61054$ and restored $L\ge1.95608$. An observed sample fraction requires a confidence bound before using this calculation. A noisy channel or conditional output fidelity needs a separate model.

A direct control holds all five contact strengths fixed and swaps the second and third contact frames, then restores the one-body identity. The ideal target fidelity falls from one to 0.933879. Holding every frame fixed gives 0.452381. A genuine isotropic singlet projector with the same net phase is insensitive to either change. Equalize waits and bound pulse errors separately. The changed route can have a different turning cost.

## Physical ledger

For disjoint controls and pulses with $g\le g_{\max}$ and $|\omega|\le\omega_{\max}$, a restored ideal protocol needs duration at least $5\pi/(3g_{\max})+\pi/(\sqrt2\omega_{\max})$. The construction replaces the second numerator by 4.821032 if switching overhead is negligible. Simultaneous operation only guarantees the maximum of the two individual bounds. The one-body spin-one rotation has generator norm $\hbar|\omega|$ per particle. External fields exchange angular momentum and do work $\int\langle\partial_t H\rangle dt$. The angle budget by itself fixes neither net work nor entropy production.

Five pulses scheduled by an external sequencer are a controlled rival. An autonomous version must include the timing register, interaction switching, control field, recoil and restoration in a time-independent Hamiltonian. A quantized controller entangling with the pair can evade the prescribed-classical-frame assumptions. Neither a spatial metre nor an absolute second follows from the dimensionless angles. Multiplying both rates by a common factor and shortening all durations inversely preserves this whole gate experiment.

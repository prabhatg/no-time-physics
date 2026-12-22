# How to falsify two record directions without fitting masses

## What the instruments know

Use the six qutrits of [0413](../LAW-0413/study.md). Encode half of a maximally entangled logical pair as the uniform sum of |r,r+s,r−s⟩ for r modulo three, and do the same on the other side. All two-port marginals are maximally mixed. A triple has entropy ln 3 on one branch and 3 ln 3 when split. The reading d(i,j)=3−maxₖ I(i:j|k)/(2 ln 3) gives 2 or 3 respectively for nearby or separated sites. [records.py](records.py) checks all reductions for two permutations. Units are internal and dimensionless.

Fix three registered sites. The first preparation selects pair 12, the second 23. The intersection singles out 2. The remaining site of the first partition is 3. In the real light sector assume an exact exchange of 1 and 2 before the new mixing. In the right parity basis the unit vector at site 2 is (1,0,1)/√2 up to signs. Site 3 is (0,1,0). Their equal coherent sum in quadrature gives the frozen b. Real up diagonalization is allowed within the even plane. The actual weak current is measured after mixing.

Reversing timestamps with the two records tagged has no effect. Selecting the earliest instead changes the chosen distant site from 3 to 1 and changes which exchange defines the real sector. Relabeling sites 1 and 3 maps the two tagged configurations into one another if no other marker exists. A CP sign does not follow from either operation. Supply a scalar odd under CP and a real partner, with a chosen domain sign. Conjugating just the odd amplitude reverses the weak cycle. State preparation, a common phase reference, family registration, the exchange action on matter and the coupling to separate scalar components are physical assumptions.

**Proposed apparatus.** In these preparations port 4 is always on the branch containing the closer pair. A two-copy SWAP on candidate pair plus port 4 has positive probability 2/3 for the correct pair or 14/27 for a split triple. Known symmetric bit flips at rate f replace p by f+(1−2f)p. For one prespecified comparison require 59 positives of 97 ideally, or 71 of 119 at f=.05. To classify both preparations use six disjoint tests, one per pair per preparation, declaring an inconclusive result unless each has a unique winner. With f=.05 require 142 positives of 240 in each test. The four false positives have combined probability at most .04682 by a union bound. Including both possible misses, success is at least .90148. This costs 1440 accepted pairs, about 3556 preparations with independent 90% success per copy. The ideal joint rule needs 116 of 192 per test. Keep the old uniform versus tilted design too, 185/258 ideal or 230/331 with f=.05. These are [binomial designs](records.log), not experimental observations. Loss correlated with the hidden branch, errors in registration or an unknown witness port would require recalibration. Purity cannot read a CP sign.

## One common mass law

Add one vectorlike (3,1,−1/3) under color, weak isospin and hypercharge. At matching, in canonical bases with the up matrix real diagonal, use

$$
F=\begin{pmatrix}174\,Y&0\\ M b&M\end{pmatrix},\qquad
H=Y(I+b^\dagger b)^{-1}Y^T=YY^T-xx^\dagger,
\quad x=Y b^\dagger/\sqrt{1+t^2}.
$$

Masses in GeV, t=‖b‖. The real Yukawa Y has a general 2 by 2 block and one isolated entry. Use positive determinant and the zero bare branch. H is the leading light squared Yukawa. The operator tests assume the same canonical single Higgs. An arbitrary real rotation of the up even plane has already been absorbed in Y.

Let the row isolated by the primary exchange be k. Permute the other two rows into positions 1,2 and k into 3. Set

$$
 b=t(\sqrt a,iσ\sqrt b_2,\sqrt c),\quad
 a+b_2+c=1,\quad p=t^2/(1+t^2),\quad
 h=H_{33},\quad e=h(H^{-1})_{33}-1 .
$$

The first lock sets (a,b₂,c)=(1/4,1/2,1/4). The general isolated identity follows since an isolated row y of Y is orthogonal to the others, so Y⁻¹e₃=yᵀ/‖y‖². For Q=I+b†b and v=yᵀ/‖y‖ the product is (vᵀQv)(vᵀQ⁻¹v). Averaging u+L/u≤1+L over eigenvalues in [1,L] and applying AM–GM gives the parent Kantorovich bound. Here the specified direction strengthens it to an equality

$$
e=c(1-c)p^2/(1-p),\qquad
p=\frac2{1+\sqrt{1+4c(1-c)/e}},\qquad
u=|x_3|^2=\frac{hcp}{1-cp}.
$$

Take x₃ real positive by convention. With v now the two-vector H₁₃,H₂₃, one must have x_even=−v/√u. Restore the real even Gram R=H_even+vv†/u by rephasing the even rows. Its off-diagonal before rephasing is A₀/u where A₀=uH₁₂+H₁₃H₃₂. Define I=Im(H₁₂H₂₃H₃₁). If A₀ vanishes then I vanishes. The measured cycle excludes this exceptional case.

After making R real, |Im(x₁* x₂)|=|I|/|A₀|. A real factor of R maps the two original quadratures to the observed real and imaginary parts. Its determinant scales areas by √det R. Whitening therefore gives the test

$$
T=\frac{I^2}{|A_0|^2\det(R)\,p^2 a b_2}=1,\qquad
\det R=\frac{\det H}{(h+u)(1-p)} .
$$

This also suffices for positive H with I nonzero and either sign available. The whitened two-column matrix of real and imaginary parts has squared norm p(1−c) by the isolated identity, and squared determinant p²ab₂. Its squared singular values must then be pa and pb₂. A common even-row phase rotates the columns. A real orthogonal matrix rotates the even right frame, and σ fixes the orientation. [model.py](model.py) implements the construction and recomputes H. The sign of the isolated mass can be chosen with the frame to maintain positive determinant. A rational-radical toy returns T=1 and I=−16√2/9, while a proportional-path control gives zero cycle.

## Numerical rejection and a way around it

Use [Antusch, Hinze and Saad table 2](https://arxiv.org/pdf/2510.01312#page=14), interpolating the means and quoted errors in log scale at M=513974356.2636227 GeV. The five-error rectangle is a deterministic stress test. Correlations within that rectangle cannot undo a uniform exclusion. It is not a probability statement about thresholds or running.

|Isolated up row|Central T|Independent upper bound over box|Fitted distant / common amplitude|Tilt coordinate c at equal norm|
|---|---:|---:|---:|---:|
|3|.179644|.299|.199941|.461460|
|1|.527169|.894|.358837|.385111|
|2|.108313|.194|.165306|.473562|

[Adaptive arithmetic](bounds.py) divides H by y_b². For a=c it substitutes the isolated identity, giving T=(1−c)I²h/[(1−2c)e det H (1−cp)|A₀|²]. It evaluates e det H as the positive sum of |V₃ᵢV₃ⱼ|²(λᵢ−λⱼ)²λ_remaining over unordered pairs with λ=y². The numerator uses the Jarlskog invariant times the three eigenvalue differences. [Independent arithmetic](independent.py) divides instead by y_b²−y_d², encloses a larger box and uses Re(H₁₂H₂₃H₃₁)>0 for monotonicity. Two grids of 8640 and 30720 boxes give strict caps below one. [Primary log](bounds.log) and [independent log](independent.log).

**One more input suffices.** The supplement keeps a=c but releases b₂=1−2c. For c in [.25,.4999] bisection locates a central root per assignment. The last two columns above describe *different* alternatives. They do not count as predictions. A second, exploratory escape keeps the total real and imaginary lengths equal and orthogonal by setting a=1/2−c, b₂=1/2. It works for every positive H with nonzero cycle. As c→0, p→1 and det R diverges, while |A₀| stays nonzero. Thus T tends to zero. As c→1/2, a tends to zero with finite positive det R, and T diverges. Continuity gives a solution. This constructive rival can preserve the vanishing leading scalar logarithm while fitting the same masses and mixing. A physical explanation must select the tilt independently.

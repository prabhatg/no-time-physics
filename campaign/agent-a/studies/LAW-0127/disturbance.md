# Two sharp costs of reading the port

This connects the receiver to the established two-state discrimination tradeoff of Buscemi and Sacchi, [Information-Disturbance Tradeoff in Quantum State Discrimination](https://arxiv.org/abs/quant-ph/0610196). The general discrimination problem predates this study. Here the fidelity loss becomes a physical charge left behind after a torque reversal, and the information becomes agreement with an earlier prediction in a static apparatus. The unrestricted proof, feedback implementation and calibration consequences below are exploratory.

Use equal priors and pure S-port states $|\chi_\pm\rangle=T_\pm|0\rangle$ before the meter. With Z positive on state 0, their Bloch coordinates are $(s,0,\mp t)$, $t=1/2$, $s=\sqrt{1-t^2}$. The overlap is s. The instrument gets only the port and a fixed ready ancilla, no B, A, tag or pre-existing correlations. It has a binary output and returns the port to the same two-dimensional sector. Score all outcomes.

For the pointer-1 effect E define $k=E_{11}-E_{00}$ after relabeling to be nonnegative. The state difference is diagonal, so the output probability difference between the two hypotheses is tk, regardless of the off-diagonals of E. Pointer agreement with B is $(1+tk)/2$, and with A it is $(1+ctk)/2$. No port-only binary instrument beats $1/2+c/4$ here. A biased effect can alter the two separate conditional accuracies while preserving the mean.

Let $\mathcal E$ discard the readout. On the R leg, undoing the brake rotation maps a surviving original port component to the blank. Thus

$$\Delta=\tfrac12\sum_{\pm}\left(1-\langle\chi_\pm|\mathcal E(|\chi_\pm\rangle\langle\chi_\pm|)|\chi_\pm\rangle\right)$$

is exactly the mean R dump occupation. For any such isometric dilation with the same inverse architecture, the displaced and cleared task retains weight QF. The extra **joint** R dump weight is $QG\Delta$. This is a redistribution in the pair, never an extra net energy supply.

## If charge eigenstates must survive

A nondemolition isometry is $|i\rangle\mapsto|i,m_i\rangle$. Let $v_c=\langle m_0|m_1\rangle$. For conditional pointer distributions p and q, Cauchy–Schwarz gives $|v_c|\le\sum_j\sqrt{p_jq_j}$. Applying it again to $(\sqrt p-\sqrt q)(\sqrt p+\sqrt q)$ bounds total variation by $\sqrt{1-(\sum_j\sqrt{p_jq_j})^2}$. Thus $k^2+|v_c|^2\le1$. Put $v=\sqrt{1-k^2}$. The exact allowed interval is

$$\tfrac{s^2}2(1-v)\le\Delta=\tfrac{s^2}2(1-\operatorname{Re}v_c)\le\tfrac{s^2}2(1+v).$$

The symmetric pointer realizes the lower endpoint. A phase on its state-1 branch reaches every other value without changing either basis response. At k=.8 this gives **15% to 60%**. The off-diagonal S port element is multiplied by the pointer overlap up to conjugation. The parent cross-leg interference X instead has real factor $\operatorname{Re}\langle W_R|W_S\rangle=\sqrt{1-q}$ for any normalized postgate state here, because $T+T^\dagger=2\sqrt{1-q}\,I$. The [meter data](meters.csv) distinguish these two coherences.

**A way to certify the premise.** For a common channel let a be its probability of changing 0 to 1 and b of changing 1 to 0. The difference of the two S dump rates is $t(1-a-b)$ because their input density difference is diagonal. Preserving both S populations forces $a=b=0$ and hence the nondemolition form, even for a larger environment. Absolute error ε on each rate implies $a+b\le2\epsilon/t$. This inference fails if the channel itself can read B.

## If feedback can change the charge populations

The exact minimum over all such binary instruments is

$$\Delta_{\min}=\frac{1-\sqrt{1-s^2t^2(1-v)^2}}{2}.$$

Here is a geometric proof. Symmetrize by mixing the instrument equally with its conjugate by the port bit flip X at input and output and reversing the outcome labels on this copy. X exchanges the hypotheses. Both the average loss and k are preserved. Retain the copy flag in the dilation. Symmetry gives likelihoods $p_\pm=(1\pm tk)/2$ for one chosen outcome, and the opposite likelihoods for the other. The input overlap s splits across outcomes into two conjugate matrix elements whose real parts are s/2 by completeness.

The normalized post-instrument vectors for this outcome have absolute overlap at least $s/\sqrt Z$ with $Z=4p_+p_-=1-t^2 k^2$. Their projective angle is at most $\arccos(s/\sqrt Z)$. Their normalized projections onto the respective subspaces $|\chi_\pm\rangle\otimes\mathcal H_{\rm environment}$ have overlap at most s. The projective-angle triangle inequality forces the two projection error angles to sum to at least

$$\gamma=\arccos s-\arccos(s/\sqrt Z),\qquad \sin\gamma=st(1-v)/\sqrt Z.$$

A zero projection already has error angle π/2. Conditional loss is $p_+\sin^2\alpha+p_-\sin^2\beta$. The weights are posterior probabilities by equal priors and symmetry. By monotonicity on $[0,\pi/2]$ lower-bound the expression with angles summing to γ. The cosine addition formula bounds the weighted doubled-angle cosine by $|p_++p_-e^{2i\gamma}|=\sqrt{1-Z\sin^2\gamma}$. This gives the claimed inequality on each symmetric outcome and hence on the original mean.

For attainability use the symmetric pointer followed coherently on the **same edge** by opposite port rotations controlled by the pointer. In the outcome favoring state 0 rotate the Bloch vector about y with $x'=x\cos\phi+z\sin\phi$, reversing the angle for the other. Take

$$\tan\phi=\frac{sk}{s^2v+t^2}.$$

The resulting mean fidelity is $(1+(s^2v+t^2)\cos\phi+sk\sin\phi)/2$. Maximizing it saturates the bound. The controlled rotation is internal to the degenerate energy sector and has its adjoint in the generator. It needs no timed intervention.

At k=.8 the minimum is **0.75571%**, with unchanged forecast agreement. The cost is visible on S. The new port agrees with B at 67.77% instead of 75%, and with the meter at 60.15% instead of 90%. A customer asking for a faithful charge record would reject this optimization. [Full comparisons](rivals.csv) · [Analytical curves](curve.csv)

This is a single-use result. Extra side information, selection on outcomes, source-dependent controls and conditional reuse fall outside it.

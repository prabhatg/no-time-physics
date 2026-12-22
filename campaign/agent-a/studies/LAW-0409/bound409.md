# LAW-0409 independent check of the aligned seesaw

## Phase-blind obstruction

Use a common scale, three singlets, tree-level type I only and exact left alignment in the charged-lepton mass basis. Order the positive Dirac masses as $D=\mathrm{diag}(d_e,d_\mu,d_\tau)$ and absorb their right rotation into $M_R$. Write $B=M_1 M_R^{-1}=V\mathrm{diag}(1,p,q)V^T$ with unitary $V$, ordered heavy singular values $M_1\le M_2\le M_3$, $p=M_1/M_2$ and $q=M_1/M_3=1/K$. Then $m=-DBD/M_1=U^*\mathrm{diag}(m_i)U^\dagger$. Define
$$P=|U_{e1}U_{e2}U_{e3}|,\quad R=d_e d_\tau/d_\mu^2,\quad r=(d_\mu/d_\tau)^2,\quad m_\beta^2=\sum_i m_i^2|U_{ei}|^2=\Vert m e\Vert^2.$$
The three summands obey AM–GM. The determinant has magnitude $(d_e d_\mu d_\tau)^2pq/M_1^3$ and the electron column has norm at most $d_e d_\tau/M_1$ since $\Vert B\Vert=1$. Consequently
$$\sqrt{27}\,P\le F=\frac{m_\beta^3}{m_1m_2m_3}\le\frac R{pq}\le RK^2.$$
At $K=1$ this tests any common heavy mass including $1.39\times10^8$ GeV. All phases, both orderings, $\theta_{23}$ and a common scaling of $D$ drop out. The complete equal-heavy condition is $mD^{-2}m^\dagger=D^2/M_1^2$, equivalent to unitarity of $B$ by multiplication with $D^{-1}$.

## Even a factor four in heavy masses can fail

By triangle inequality $|B_{e\tau}|\le(1+p)/2$. Indeed twice each product of entries is bounded by the sum of their squared magnitudes. Those sums total two across the columns, with at most one in column one. The electron column then obeys
$$m_\beta^2\le(d_e d_\tau/M_1)^2[r+(1-r)(1+p)^2/4].$$
For $K\le4$ and $r\le1/100$, the bracket to power $3/2$ is at most $p$. It increases with $r$ and is convex in $p$ by convex increasing composition. At $r=1/100$ its values at $p=1/4,1$ are respectively below $1/4$ and exactly one, proving the bound by interpolation. Hence $F\le RK$ on this domain.

[JUNO](https://arxiv.org/abs/2609.37895) gives $x=\sin^2\theta_{12}=.3036\pm.0064$ and [Daya Bay](https://arxiv.org/abs/2211.14988) gives $c=\sin^22\theta_{13}=.0851\pm.0024$. At central values $y=\sin^2\theta_{13}<.022$ on the small branch and $27P^2=27x(1-x)c(1-y)/4>.344^2$. [Antusch et al., Table 2](https://arxiv.org/pdf/2510.01312#page=14) give SM central charged Yukawas at $10^7$ and $10^9$ GeV, yielding $R=.0806371,.0806300$ respectively. Both give $4R<.324$. Comparing the published low-energy angles directly assumes negligible differential running, with a diagonal wavefunction correction absorbable into effective $D$. These are static checks at two reference scales. No running, fit or confidence level is implied. The accompanying rational check verifies the inequalities using the printed central inputs.

A tighter test with measured splittings is available without sampling phases. Write the squared masses as $z+\Delta_i$ with offsets $0,b,c'$ in the appropriate order and $a=\sum_i|U_{ei}|^2\Delta_i$. Minimize $F^2=(z+a)^3/[z(z+b)(z+c')]$ over positive $z$ by checking infinity and positive roots of $(b+c'-3a)z^2+2[bc'-a(b+c')]z-abc'=0$.

## Scope

A free split rival $M_R=-D m^{-1}D$ exactly reproduces any invertible symmetric target. Its heavy scales and perturbativity require separate checks. Left misalignment also weakens the norm bound through replacement of $d_e$ by the norm of the electron Dirac row. [Jeżabek and Urban](https://arxiv.org/abs/hep-ph/0206080) already placed a symmetric unitary between hierarchical Dirac factors with degenerate singlets and allowed charged-lepton mixing. The alignment restriction is essential here. This result makes no priority claim.

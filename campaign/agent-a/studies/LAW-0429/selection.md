# Can the links be selected without a preset neighborhood?

## The law and all its inputs

There are N exchangeable sites, each with one spinless fermion orbital. Every unordered distinct pair is independently eligible. A real symmetric matrix A has zero diagonal and off-diagonal entries 0 or ±1. Both signs are counted and there is no separate plaquette energy. At fixed A take

$$
H_A=-J\sum_{ij} A_{ij}c_i^\dagger c_j+\tau M,\qquad
M=\tfrac12\operatorname{Tr} A^2,\quad J,\tau>0 .
$$

The edge price is counted once. Fermions are grand canonical at chemical potential zero. This gives half filling on the balanced optima below. On an arbitrary nonbipartite candidate it need not give half filling. Use equal weights on labelled A before the Boltzmann factor. Signs related by vertex gauge flips are redundantly represented. They change counts by at most $2^N$, immaterial to the leading entropy comparison. There is no chosen graph, bipartition, valence, dimension, translational symmetry or list of cycles in this law. It does assume sites, a pair structure, hopping of one magnitude, a classical sign variable, ordinary quantum mechanics and equilibration.

A concrete sampling dynamics chooses a pair uniformly, proposes either other state with probability 1/2 and accepts the change with probability $\min(1,e^{-\beta\Delta\Omega})$ for the conditional free energy below. This has detailed balance and full finite-temperature support. It assumes fast matter equilibration and a global choice of pair. It supplies no relativistic locality, natural clock or finite equilibration time. The proofs are equilibrium results. A quantum superposition of graphs with a kinetic term would require another calculation.

Use J as the energy unit, $s=Jt/\hbar$, $b=\beta J$, $r=\tau/J$. This introduces one dimensionless structural ratio r, one energy scale and a thermal condition b plus the structural choices above. The [opening choice](gate.md) r = 1/8 deliberately makes degree 16 feasible for a three-dimensional construction. No fundamental value of r is derived. A separate pair probe uses $u/J=8$ and the same J by design. The unsigned control fixes degree 6 only in that comparison.

## Exact zero-temperature selection

Let the eigenvalues of A be $\lambda_i$. Their sum is zero. Occupying the negative one-body energies gives

$$
\frac{\Omega_0}J=\sum_i\left(\frac r2\lambda_i^2-\frac12|\lambda_i|\right)
=-\frac N{8r}+\frac r2\sum_i\left(|\lambda_i|-\frac1{2r}\right)^2 .
$$

At r = 1/8, every graph has $\Omega_0\ge -NJ$. Equality requires and is implied by **$A^2=16I$**. Examples exist for every N divisible by 32. The diagonal condition fixes 16 neighbors per vertex. The off-diagonal condition cancels every length-two amplitude to a different vertex. No term in H rewards cancellation explicitly. It is a consequence of optimizing the fermionic energies against the edge price.

There is also an integer degree test. By concavity of the square root applied to the local spectral weights, $(|A|_{\rm op})_{ii}\le\sqrt{d_i}$ where $|A|_{\rm op}=\sqrt{A^2}$ and $d_i=(A^2)_{ii}$. Thus one can minimize $(r d-\sqrt d)/2$ over integers. If a unique integer d wins and a graph with $A^2=dI$ exists, every optimum satisfies that identity. Each d is realizable for suitable sizes by starting with a signed edge and iterating the symmetric block construction

$$
S_{j+1}=\begin{pmatrix}S_j&I\\I&-S_j\end{pmatrix},\qquad S_j^2=jI .
$$

For 16 the open interval is $\sqrt{17}-4<r<4-\sqrt{15}$, or .12310563 to .12701665. The construction works throughout this interval. The ratio controls one selected valence and does not count as a prediction of 16.

## Finite matter temperature

Write $f_b(x)=b^{-1}\log[2\cosh(b\sqrt{x}/2)]$. Then

$$
\Omega_b/J=rM-\operatorname{Tr} f_b(A^2).
$$

The derivative is proportional to $\tanh y/y$ for $y=b\sqrt x/2$. It decreases strictly. Applying scalar Jensen to each site's spectral weights gives $\operatorname{Tr} f_b(A^2)\le\sum_i f_b(d_i)$. Equality means every site vector is an eigenvector of $A^2$. For unique minimizing degree 16 the exact window is

$$
2[f_b(17)-f_b(16)]<r<2[f_b(16)-f_b(15)] .
$$

The differences increase with b, since the derivative with respect to x increases with b. At b = 2 the upper endpoint is .12691967 and the zero-temperature lower endpoint is .12310563. Thus r = .125 works for all b ≥ 2. At b = 1 degree 16 fails this test. Minimizing a conditional free energy and asking which graphs carry most of the probability are different problems. [Counting](geometry.md) resolves the second.

## Local stability and the cost of transport

At a minimizing graph change one unordered entry c by δ in both directions. The symmetric and antisymmetric combinations of the endpoints each generate a two-dimensional invariant space under the original A since $A^2=16I$. They are mutually orthogonal. In the first space the new matrix has diagonal $c+\delta,-c$ and off-diagonal $\sqrt{16-c^2}$. The second has negated diagonal. For the changes below each block has opposite-sign eigenvalues. The change in ground energy divided by J is

$$
8-\sqrt{64+4c\delta+\delta^2}+\tfrac18(|c+\delta|-|c|).
$$

|Single change|Excess energy / J|
|---|---:|
|Delete|.06475032|
|Insert|.06274225|
|Reverse sign|.25403331|

All local edits cost energy. This does not give long-distance stability against a growing number of nucleation sites or an annealing rate. Sign changes on all edges at one vertex are exact gauge transformations.

The entire one-body propagator at the optimum is

$$
e^{isA}=\cos(4s)I+i\sin(4s)A/4 .
$$

A localized particle stays within one step for all s. The first complete departure occurs at $s=\pi/8$, with equal probability 1/16 on each neighbor. The return period in probability is $\pi/4$. This gives a common dimensionless recurrence with a supplied time unit. It cannot synchronize a macroscopic network using single particles.

For a competing graph at r = 1/8 write $\epsilon=(\Omega_0+NJ)/(NJ)$. The mean probability, averaged uniformly over launch sites, outside the launch site and its **own current** neighbors satisfies

$$
P_{>1}(s)\le \min\{1,16(|s|+1/4)^2\epsilon\}.
$$

Indeed the two-term approximation above has zero entries outside that support. On an eigenvalue λ its error is bounded by $(|s|+1/4)||\lambda|-4|$ by comparing at $4\,\mathrm{sign}(\lambda)$, taking either sign at zero. Sum squared errors in Frobenius norm, divide by N and use the exact energy identity. This tests transport even off the optimum. It is a finite-time bound, not asymptotic localization of a perturbed graph.

[Lean](Work.lean) · [Z3](solver429.py) · [Stability calculations](stability.py) · [Results](stability.log)

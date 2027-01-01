# One charged threshold after the memory returns

[Decision record](gate.md) · [Spin bound](spin.md) · [Magnetic response](flux.md) · [Calculations](return.py) · [Outputs](return.log) · [Line test](field.md) · [Independent neutral memory](memo.md)

**Question.** Is retaining a permanent label necessary to postpone charge motion to eighth order? No. Can the same return process then produce the photon, the inertia, the spin response and the strength with which a local current creates a light pair? None of the constructions here does all four. The most useful result is that the *location* of the current during a coherent return can be invisible to every static spectral test and still change an optical transition.

## Assumptions and observables

Use a cubic graph with unit pitch, finite periodic approximants and large-volume limits for isolated momenta. Energies below are in units M. Set $\hbar=1$ in the Hamiltonian. All microscopic fermionic orbitals at a vertex have the same electric charge and local density coupling. Fill negative levels and subtract the neutralizing integer charge per cell (10 in A and B, 74 in C). Use a compensator or infinite volume for a single added charge. Each spatial translation carries its oriented compact U(1) link. The electric Hamiltonian is $u\sum n_e^2/2$ in physical energy units. Local phase changes at both ends of a transporter are compensated by the fields, giving Gauss conservation and a bond current by differentiating with respect to link phase. No bare curl term. The resulting theories have canonical fermions and a supplied spinor. Fermi statistics and gauge invariance are assumptions. The charged threshold is the lower edge for an added particle in the **external-field quadratic** problem. Stability of that band and its separation from the others do not prove stability against binding, confinement or soft radiation with fully quantized links.

Write $b=E(0)$, $E(p)=b+h p^2+\ldots$, $c_m^2=2bh$, $X=g/2$. Use a unit charge, or remove the charge from current matrix elements. Let J be the singular value of the spatial current block between the positive and negative light doublets at rest for one linear polarization. Define

$$F=|J|^2/c_m^2,\qquad \eta=c_\gamma^2/c_m^2.$$

A conventional point Dirac Hamiltonian gives X=F=1 at tree level. Electric charge is a separate zero-transfer density matrix element. J tests creation of an opposite-charge pair at threshold, after dividing out phase space. A timelike probe can transfer energy and zero spatial momentum. A free real photon in vacuum cannot do that. $c_m$ measures curvature, not the highest propagation velocity. The field estimate uses a harmonic, deconfined low-energy phase, static magnetic stiffness K, $u=(4\pi\alpha)^2 K$ and $c_\gamma=4\pi\alpha K/M$ in graph units. The observed fine-structure constant is supplied.

Use Pauli matrices to set $\beta=\tau_z\otimes1$, $\alpha_j=\tau_x\otimes\sigma_j$, $\Gamma=\tau_y\otimes1$. For unitary shifts define sine and cosine by the antisymmetric and symmetric parts of $T_j$, dividing the difference by 2i. Define

$$
W=\sum_j(1-\cos p_j),\qquad Q=\sum_j\alpha_j\sin p_j+\Gamma W .
$$

At flat links $Q^2=2\sum x_j+2\sum_{i<j}x_i x_j$ with $x_j=1-\cos p_j$. This has a single zero in the first zone. The pseudoscalar Wilson term removes the corner zeros at the cost of ordinary parity. Its finite-field effect is [directly testable](field.md).

## A and B. The order test succeeds without extra light copies

Five spinor orbitals sit at every vertex. Let B have diagonal $(t,1,1,1,1)$, $t=.5$, and on-site symmetric off-diagonals $-r$ on 01,12,23. Each traversal of an internal edge is coherent. A measurement of which orbital was visited would in general change the amplitude. No larger spatial cell, external sequencing or conserved labels distinguishing translated minima are required.

* **A.** Add a symmetric 34 element $-r(7-2W)$ in B and take $H=\beta B+rP_4\sum\alpha_j\sin p_j$. The fourth orbital index must be reached and the path must return. The energy dispersion starts at order eight. The [independent spin derivation](spin.md) finds $X\sim 7r^2/[(1+t)(1-t)]$. At .05 it reaches only .012114. There is a magnetic term from virtual states, but most inertia comes from a spin-independent curvature. The pair current is still smaller.
* **B.** Remove that 34 mass edge. Let $S=|3\rangle\langle4|+|4\rangle\langle3|+P_4$ and $H=\beta B+r S Q$. At zero momentum the unit eigenvector v of the lowest B eigenvalue b has $v_4=0$. Acting with the current sends it entirely into orbital 4, so $J=0$. To second order in covariant momentum, the positive band Hamiltonian is $b+h Q^2$ on its upper block, with $h=r^2 v_3^2/(1+b)$. Thus X=1 and $c_m^2\sim 2t r^8/[(1-t)^6(1+t)]$. At finite field this says only that the term linear in field has the usual ratio. The [next term](field.md) splits a would-be degenerate pair.

For B, in the Schur complement at b both $B-b$ and the eliminated negative-band contribution are positive semidefinite. Equality requires the vector to be in the b eigenspace and annihilated by the coupling. As $v_3\ne0$ and Q is invertible away from zero this is impossible. For A use the strict absolute-value comparison in [spin.md](spin.md). For either model the [uniform link-gap proof](flux.md) gives at least .45 in the external-field problem at the three parameter values. In B all higher positive levels are separated because B restricted orthogonally to v has a gap, and the Schur correction is positive. The same principle applies to A using interlacing with its heavy block. One minimum does not mean all excitations away from that minimum are costly. The *entire* light band is extremely narrow.

### The obstruction extends beyond two examples

In a separable multiband Hamiltonian with positive mass matrix at rest, fixed Hermitian velocity matrix V, spatial current $r V$ times the spin matrix, and nonnegative direct curvature D, write $h=D+\sum_k |J_k|^2/(b+b_k)$. Assume $b_k\le\Lambda$, b bounded below and a lower bound δ on the nonzero absolute eigenvalues of V. Then

$$
r\delta |J|\le r^2\langle v|V^2|v\rangle
=\sum_k |J_k|^2\le (b+\Lambda)h,\qquad
\frac{|J|}{c_m}\le\frac{(b+\Lambda)c_m}{2b r\delta}.
$$

The operator inequality is $V^2\ge\delta |V|$. The norm sum runs over all intermediate orbital levels with the appropriate spin sum. In particular, **eighth-order inertia forces $F=O(r^6)$**, even at X=1. The [sharp example and calibrated rivals](spin.md) attain this exponent, then break the bound by allowing a small input velocity eigenvalue. This is a restriction on those current decompositions. It does not apply to all interacting field theories. The signed spectral contributions in C provide an explicit escape.

### What the sea does

[Independent enumeration and momentum sums](flux.md) give positive $K/M=r^4/8$ in A and $7r^4/4$ in B at leading order. At .05 the bulk static responses are about 1.514 and 1.0385 times these values. The leading B estimate gives η=.00060 in the weak limit. Even including the computed static correction at .05 gives approximately .00068. The leading nearest-plaquette photon band reaches only about $7.0\times10^{-6}$ of the rest gap there. The sea also changes the electric coefficient. Neither response has been promoted to an exact compact quantum calculation. A [different covariant path](flux.md) changes the curl response while keeping **all** zero-field bands and uniform-field currents. Charge conservation cannot force the missing numerical equality.

## C. A return that evades the positive current sum

This is an exploratory construction after the A and B obstruction. The light site has mass $t\beta$. Use the six Hermitian unitaries

$$
U_a\in\{\Gamma,\Gamma,\Gamma,\alpha_1\sin p_1-\Gamma\cos p_1,
\alpha_2\sin p_2-\Gamma\cos p_2,\alpha_3\sin p_3-\Gamma\cos p_3\}.
$$

Their sum is Q. Each squares to the identity even on arbitrary link backgrounds because the two functions of the **same** shift commute. For each a and $s=\pm1$ add a chain of three auxiliary spinors with on-site energy $s I_4$. Connect $0,1,2,3,0$ successively by $rI,rI,rI,rsU_a$. The central light spinor is shared. All 36 auxiliary spinors are charged and heavy. C is deliberately elaborate. Its opposite signs are filled valence and empty conduction levels in a Hermitian fermionic problem, not negative Hilbert-space norms.

For each chain put $R_s(E)=(E-s-r A_3)^{-1}$ with $A_3$ the adjacency of a three-vertex path. Eliminating the chains gives the exact static equation

$$
[E-\Sigma(E)-t\beta-f(E)Q]\psi=0,\quad
\Sigma=12r^2\sum_s R_{s,11},\quad
f=2r^2\sum_s sR_{s,13}.
$$

Here $R_{s,13}=r^2/[(E-s)((E-s)^2-2r^2)]$. The self-energy is odd, the transport coefficient even. Its leading order is $r^4$. The bare term from a return on each arm is scalar. It cannot transfer momentum. Cross terms from completing the cycle give a *Dirac* amplitude at fourth order, hence an energy curvature at eighth order. This is a virtual return to the central orbital. The eigenstate contains a stationary admixture of the memory. No process of deterministic erasure or thermal reset has been assumed.

There are no auxiliary poles inside $|E|<1-\sqrt2 r$. In that gap the full Schur matrix has energy derivative $I+V(E-H_{\rm aux})^{-2}V^\dagger\ge I$ with V the central-to-chain coupling. At E=0, its eigenvalues have magnitude at least t. Its two positive-energy roots per momentum are degenerate. For instance at E=.75 and $r\le .05$, $\Sigma<0$ and $6|f|<.006$, giving a positive matrix even for arbitrary links. Thus there are just two positive and two negative spin states per cell in this central band counting multiplicity. At flat links $E-\Sigma(E)\ge t$ for the positive root and equality requires Q=0 since f is nonzero there. The rest gap satisfies $b-\Sigma(b)=t$. These statements address the one-body spectrum.

### An identity between a clock sensitivity and a pair current

Write $Z=[1-\Sigma'(b)]^{-1}$. In the rest doublet Z is the probability weight of the central orbital. Reflection of the chains and cancellation of $\sum U_a(0)$ remove the cross terms in its norm. Expanding $[E-\Sigma(E)]^2=t^2+f(E)^2Q^2$ gives

$$
h=\frac{Z f(b)^2}{2t},\qquad c_m^2=\frac bt Z f(b)^2 .
$$

For the timelike current reconstruct the third site on each chain as $r(R_{31}+s R_{33} U_a)\psi$. The derivative of the closure edge between the opposite light states samples the 31 element at **both** b and −b. The products involving $U'_aU_a$ or $U_aU'_a$ commute with β and vanish between the two opposite rest blocks. The two residues are equal. This gives $|J|=Z|f(b)|$.

Consequently, at fixed M, r and auxiliary spectrum,

$$
\boxed{F=\frac{|J|^2}{2bh}=\frac{tZ}{b}
=\frac{\partial\log(2b)}{\partial\log t}} .
$$

The right side is the response of a neutral pair threshold to a fractional change of the central gap input. A phase clock using a matched reference can measure a frequency ratio. It needs no measurement of the time spent on any particular path. This relation is a conditional prediction of a specified microscopic coupling. It does not measure a variation of a fundamental constant in nature.

**Correction from a failed check.** An initial estimate used $c_m^2=Zf^2$ and hence F=Z. Direct second-order perturbation of the 148-dimensional matrix disagreed at .025. The denominator of h is the *bare* t while the curvature speed uses the *dressed* b. Restoring $b/t$ resolves the discrepancy. The script independently reconstructs h with both occupied and unoccupied levels, including the second derivative of the link. Terms of opposite signs cancel by factors up to about $1.5\times10^{10}$. The analytic expression is used for small residuals. Numerical differentiation of the root with respect to t and a direct matrix element both check the corrected relation.

A further bound uses spectral positivity of the *memory*. For symmetric trimer poles at $\pm m_i$ with positive weights write $\Sigma(E)=-E A(E^2)$, $A(u)=\sum w_i/(m_i^2-u)$. Then $t=b(1+A)$ and

$$
F^{-1}-1=\frac{2b^2 A'}{1+A},\qquad
\frac{2b^2(1-b/t)}{m_{\max}^2-b^2}
\le F^{-1}-1\le
\frac{2b^2(1-b/t)}{m_{\min}^2-b^2}.
$$

This follows by averaging $1/(m_i^2-b^2)$ with positive weights proportional to $w_i/(m_i^2-b^2)$. Here $m_{\min,\max}=1\mp\sqrt2r$. The inequality does not require resolving each pole.

| r | b | Z | F from the current and slope | F with the link moved |
|---:|---:|---:|---:|---:|
| .010 | .498408 | .994718 | .997896 | .185016 |
| .025 | .490284 | .968563 | .987757 | .192050 |
| .050 | .464045 | .891828 | .960929 | .216911 |

**Matched rival.** Put $rU_a$ on 12 and $rsI$ on 30. For every static background, including a spatially varying magnetic field, conjugation by $U_a$ at orbitals 2 and 3 implements the change. Central projections and all static spectra are identical. The derivative of a field-dependent conjugation includes a commutator with H. Its transition matrix element is proportional to the energy difference. Consequently the light pair current changes as the table shows. This describes a physically different coupling when the local density, voltage drive and electric Hamiltonian are kept fixed. If one also transformed the time-dependent connection and all observables it would be an exact change of representation. A static calibration alone cannot identify when the charge moved inside a return.

### Why the photon fails anyway

In imaginary frequency write $W_\omega=\omega+i\Sigma(i\omega)$, which is real. The determinants of the isolated trimers are independent of flux. At charge neutrality the field-dependent static sea energy in units M reduces to

$$
-\tfrac12\int\frac{d\omega}{2\pi}\operatorname{Tr}\log(1+x Q^2),\qquad
x=\frac{f(i\omega)^2}{W_\omega^2+t^2}.
$$

This follows by multiplying the reduced inverse propagator by its adjoint. The trace of $Q^2$ has no flux-dependent closed square. For $Q^4$ the oriented spin trace is −1/2 at each of four roots in either direction, giving −4 times the cosine per plaquette. Hence $K/M=\int x^2 d\omega/(2\pi)+O(r^{24})$, keeping f and Σ exact in that term. The limiting integral divided by $r^{16}$ is 204.01114. The [quadrature](return.log) also gives the finite-r leading spatial term. The expansion is uniform for sufficiently small r by the trimer gap, $\|Q\|\le6$ and fixed $t>0$.

This argument extends to a flux-independent auxiliary determinant and scalar self-energy, a single Wilson kernel Q, and a nonvanishing regular $f\sim r^n$ on the imaginary axis and at the light gap. Then $c_m^2$ starts at $r^{2n}$ and magnetic stiffness at $r^{4n}$. At fixed α the ratio η scales as **$r^{6n}$**. For n=4 it is only $1.32\times10^{-31}$ at .05 in the leading calculation. The spectrum can recover the light current without producing an adequate electromagnetic field. A flux-sensitive auxiliary determinant, extra loops, a critical gap or nonlinear dressing can break this power argument. Simply adding an independent magnetic term would lose the proposed prediction.

The underlying mathematics uses standard spectral decomposition, Schur complements and covariant perturbation theory. The return identity, explicit matched placement test and order obstruction are results within this study. No claim of priority or general impossibility is made.

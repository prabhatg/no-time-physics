# Can a delayed fermion have an ordinary spin response and pair current?

[Reproducible calculation](spin.py) · [Numerical record](spin.log)

**Independent challenge.** The supplied model has a Dirac spin index, unit charge and one low minimum. Does that enforce the magnetic moment and interband electric current of one Dirac particle? I used the lead's five-orbital Hamiltonian, parameter points and Peierls link convention. The derivation, numerical implementation, matched rivals and broader vertex bound below are independent. The rivals and bound are exploratory. Results concern the bare, quadratic charged sector at weak external field. There is no imposed relativistic relation between the electric current, the magnetic moment and the gap.

## Two different current measurements

In units of the mass scale, pitch and reduced Planck constant, take

$$
H(p)=\beta B(p)+r\sum_i\alpha_i\sin(p_i)Q .
$$

Spinor and orbital tensor products are implicit. The real symmetric B has diagonal $(t,1,1,1,1)$, $t=.5$, and nearest orbital off-diagonals $-r,-r,-r,-rf(p)$. Write $A=\sum_i(1-\cos p_i)$ and $f=7-2A$. Initially $Q=P_4$, the projector onto the last orbital, indexed from zero. Denote eigenpairs of $B(0)$ by $(b_k,v_k)$ in ascending order, with $b=b_0$, $v=v_0$ chosen positive. Put $G=(b+B(0))^{-1}$. The valence bands are filled. Adding a light particle at rest projects the electric density to q times the identity, since all five orbitals have the same charge q.

In contrast, varying a uniform vector potential probes $\partial H/\partial p_i$ after stripping off q. At rest this is $r\alpha_i Q$, which has zero diagonal element in the positive doublet. Between the light particle and a valence band it is $J_k\sigma_i$ where $J_k=r v_k^\dagger Qv$. Thus $|J_0|$ is the light particle and hole creation amplitude per unit polarization and spin matrix element at zero spatial momentum. This current requires a timelike source at energy $2b$ in the quadratic theory. A real photon at rest cannot supply that energy. A measured pair rate would also need phase space, the source spectrum and interaction corrections. The density normalization at zero momentum alone constrains no such rate.

For a slowly varying external field write $\pi=p-q\mathcal A$ and $[\pi_i,\pi_j]=iq\epsilon_{ijk}\mathcal B_k$. Count field strength as two derivatives and assume Peierls coupling only. Expansion to this order gives

$$
H_{\rm light}=b+(D+S)\pi^2-qS\boldsymbol\sigma\cdot\mathcal B,\qquad
D=2r v_3v_4,\quad S=\sum_{k=0}^4\frac{|J_k|^2}{b+b_k}=r^2v_4^2G_{44}.
$$

Indeed, the direct quadratic mass term comes from $f=7-p^2+O(p^4)$. The linear current flips the sign of β, so all intermediate states in the second-order term are negative-energy states. Their denominators are positive for the upper branch. Contracting two currents gives $(\boldsymbol\sigma\cdot\pi)^2=\pi^2-q\boldsymbol\sigma\cdot\mathcal B$. Equivalently one may compute the added particle energy by subtracting the filled-sea energy at the same field. Let $h=D+S$. Then

$$
m_{\rm kin}^{-1}=2h,\quad
j_{\rm intra}/q=2hp+O(|p|^3),\quad
g=2S/h,\quad c_{\rm curv}=\sqrt{2bh},\quad
(|J_0|/c_{\rm curv})^2\le g/2\le 1 .
$$

Here the Zeeman convention is $-gq\boldsymbol\sigma\cdot\mathcal B/(4m_{\rm kin})$. The last inequality assumes $D\ge0$. $c_{\rm curv}$ is a local energy curvature scale, with velocity units. A free, minimally coupled continuum Dirac particle has $g=2$ and $|J_0|/c_{\rm curv}=1$ at tree level. A common frequency calibration cannot turn the two dimensionless quantities below into these values.

Writing $d=1-t$, the chain gives $v_3\sim r^3/d^3$ and $v_4\sim7r^4/d^4$ at fixed t as r tends to zero. Consequently $h\sim14r^8/d^7$, $g\sim7r^2/[(1+t)d]$ and $J_0\sim49r^9/d^8$. Direct scalar hopping dominates inertia, while heavy negative-energy bands dominate the small spin term.

| r | Inverse kinetic mass | g | $\lvert J_0\rvert/c_{\rm curv}$ | Fraction of S from light pair |
|---:|---:|---:|---:|---:|
| .010 | $3.72445\,10^{-13}$ | .000934685 | $3.01873\,10^{-8}$ | $1.94991\,10^{-12}$ |
| .025 | $7.04735\,10^{-10}$ | .00588678 | $3.27126\,10^{-6}$ | $3.63565\,10^{-9}$ |
| .050 | $5.13609\,10^{-7}$ | .0242282 | $1.74356\,10^{-4}$ | $2.50948\,10^{-6}$ |

Run **python3 -B spin.py** with mpmath 1.3.0. The script evaluates the spectral sum over all five filled states per spin block, checks current closure, and compares both curvature and intraband current with a direct diagonalization at axial momentum $10^{-9}$ using 55-decimal-digit arithmetic. All three exact curvatures exceed the lowest power estimate, at .05 by a factor 3.669. These are numerical checks of bare coefficients. Compact gauge fluctuations, induced Pauli terms, final-state attraction and radiative corrections are excluded. This is not a calculation of the electron anomaly.

## An obstruction independent of the five-orbital chain

For a finite positive orbital mass matrix with one simple light orbital at rest and positive curvature h, suppose $B(p)=B(0)+B_2 |p|^2+O(|p|^4)$ and $D=v^\dagger B_2 v\ge0$. Keep the same linear current form with Hermitian Q, allowing either sign of each eigenvalue. Assume $b$ stays bounded below by a positive constant and $b_k\le\Lambda$ uniformly. Suppose every nonzero eigenvalue of Q has magnitude at least $\delta>0$ uniformly in r. In particular a fixed finite Q suffices. For $r>0$,

$$
r\delta |J_0|\ \le\ r^2\langle v|Q^2|v\rangle
=\sum_k|J_k|^2\ \le\ (b+\Lambda)S\ \le\ (b+\Lambda)h .
$$

The first inequality uses $Q^2\ge\delta|Q|$ and the triangle inequality. The last two follow from the denominators and nonnegative D. Therefore

$$
\frac{|J_0|}{c_{\rm curv}}\le
\frac{(b+\Lambda)\sqrt h}{\delta r\sqrt{2b}}.
$$

If $h=O(r^8)$ this ratio is **at most order $r^3$**, even when $g=2$. The obstruction concerns a particle whose diagonal pair vertex and virtual current strength are projections of the same fixed matrix. A fully interacting current with additional vertices, a closing gap, divergent masses, cancellation between a negative D and S, or a small velocity eigenvalue can evade the argument. No lower bound on observable pair production follows from charge conservation.

**Sharp power.** Change f to $7-A^2/6$ and use $Q=P_3$. Now $D=0$ and $g=2$, while $h=r^2v_3^2G_{33}\sim r^8/[d^6(1+t)]$ and $J_0=rv_3^2\sim r^7/d^6$. Thus $|J_0|/c_{\rm curv}$ scales exactly as $r^3$. For this and the next two constructions, implement $A^2$ by squaring the complete covariant lattice operator A. This fixes the path ordering and adds range-two hopping. It produces no direct term through second derivative order.

## Rival matching gap, inertia, density and light pair current

Keep $f=7-A^2/6$ so the zero-momentum mass matrix and its eigenvectors are unchanged. In the plane of orbitals 3 and 4 put $\rho=\sqrt{v_3^2+v_4^2}$, $U=(-v_4,v_3)/\rho$, $V=(v_3,v_4)/\rho$, each zero on the first three orbitals. Replace $P_4$ by

$$
Q'=P_4+w(UV^T+VU^T).
$$

Since $U^T v=0$, the light pair element stays fixed. Set $a=r^2\rho^2 U^TGU>0$ and $z=r^2\rho v_4 U^T G e_4$, with $e_4$ the last orbital basis vector. The new spin term is $S+2zw+aw^2$. Choose $w=(\sqrt{z^2+aD}-z)/a$ to match h. Then the new g is exactly two despite the same light pair current and delayed mass. The fitted w tends to $\sqrt{42}$, and equals 6.3143, 5.9861 and 5.3406 at the three test points. This is a calibrated alternative with additional transport structure. The magnetic response and heavy optical oscillator strengths differ. At .025 the total squared current out of the light doublet for a fixed polarization and initial spin rises from $1.5332\,10^{-12}$ to $5.5980\,10^{-10}$. The axial zone-edge gap increase divided by h changes from 2.5580 to .61746. Neither photon stiffness nor the full dispersion was matched.

**Check for extra minima.** For the original f and all three rivals, $|f(p)|<7$ away from zero in the first zone. Taking componentwise absolute values bounds the lowest eigenvalue of $B(p)$ below by b, strictly away from zero because the minimizing vector of $B(0)$ has both last components nonzero. Positivity of b also follows from strict diagonal dominance in the stated range. In the β basis the diagonal blocks of H are $B(p)$ and $-B(p)$ and the off-diagonal block is C. For $|E|<\lambda_{\min}(B(p))$, eliminating the lower block gives $B(p)-E+C(B(p)+E)^{-1}C^\dagger>0$. Thus no second momentum realizes the threshold. Other bands can still contribute at higher energies.

**Explicit escape from the vertex bound.** On the same flattened mass edge choose $Q''=(c_{\rm curv}/r)vv^T$ from the original h. This gives $S=h$, $g=2$ and $J_0=c_{\rm curv}$. The nonzero eigenvalue is now of order $r^3$. This inserts a weak velocity by hand and changes the sea response. A mechanism generating that hierarchy without independent fitting would be an interesting new target.

# The two field calculations

## 1. Quantum forces and a retarded field

Use the static shell matching of [LAW-0109](../LAW-0109/README.md) with regular center, signature −+++, G=c=1, ℏ=.0001 in inherited units, boundary time at infinity and $s_r(m)=\sqrt{1-2m/r}$. A proper insertion u gives $F_r(m,u)=m+us_r(m)-u^2/(2r)$. At radius 4 use a single equivalent surface of proper mass $4(1-s_4(m_x))$ reproducing the previous interior mass $m_x$. This moves the logical contact to the waveguide endpoint. It does not preserve the cavity at radius 2. At b use $u=B+(k+qy)d$, $B=b[s_b(.95)-s_b(1.3)]$ and d=.0005680457090088548. The inner and outer bits are x,y. For fixed k and bits let

$$ M=F_b(m_x,u),\quad \alpha=\partial_m F_b=1-u/[b s_b(m_x)],\quad
\ell=\int_4^b dr/(1-2m_x/r),\quad D=\alpha v/(2\ell). $$

The static clock factors are $N_A=\alpha s_4(m_x)$ and $N_B=s_b(M)$. These factors and $\ell$ are supplied by the background gravity. v is the speed as a fraction of local light speed. The normalized line coordinate z runs from 0 to 1 with the optical span between 1/4 and 3/4. The remaining halves of the two sides are reflecting material stubs matched in optical delay. Each profile $w_i$ is a normalized cosine to the fourth power with compact half-width 1/32 about its contact. Couplings use the center lapse throughout that small extent. This is a designed one-dimensional material system.

With $s_i=\pm1$ the logical sign and $Q_i=\int w_i U\,dz$, use the action $\int dt(\int p\dot U\,dz-H)$ with

$$H=M+D\left[\tfrac12\int(p^2+U_z^2)\,dz-\sum_i g_i Q_i\right],\qquad
g_i=s_i N_i f_i/D.$$

For $S=g_A\int_z^1w_A\,dz'-g_B\int_0^z w_B\,dz'$ the potential is the integral of $(U_z-S)^2/2$ up to a constant. The two parts of S have disjoint support. The positive preparation energy $D\int S^2 dz/2$ is assigned to local elastic stores within M, with an equal amount removed from inert ballast. This is an assumed preparation per sector. No additional reservoir replenishes the stores during evolution. The offset and zero-point subtraction are model conventions, not a calculation of vacuum gravity.

The equation in $\tau=Dt$ is $U_{\tau\tau}=U_{zz}+\sum_i g_i w_i$. The material stress is $U_z-S$ and the normalized signed energy current is $-p(U_z-S)$. The supports at fixed ends carry force but do no displacement work. In the mobile version the endpoints are extra coordinates with masses μ and springs κ. Add kinetic energies $P_i^2/(2\mu_i)$ and potentials $\kappa_i U_i^2/2$ inside the bracket. Completing the preload square with free ends requires anchor rest offsets with restoring linear terms $-g_A U(0)-g_B U(1)$ to cancel the boundary terms of the line. The additional positive cost is $D\sum g_i^2/(2\kappa_i)$. The combined stiffness matrix is tridiagonal. Its mass-weighted eigenvectors give every radiative and endpoint mode. Further anchor motion and external radiation are absent. The material displacement is distinct from the areal radius in the gravity calculation.

## 2. Signal propagation, action and quantum trace

For a fixed end string with L intervals use unit-mass sine modes and frequencies $\omega_n=2L\sin(\pi n/(2L))$. The bias on a mode is $j_n=\sum g_i w_{in}$ in this basis. The initial field is the same canonical vacuum in all branches. A change of D scales the whole free Hamiltonian, leaving that vacuum unchanged. For a branch evaluated at t define

$$\beta_n=j_n/\sqrt{2\hbar\omega_n^3},\quad
c_n=\beta_n(1-e^{-i\omega_nDt}),\quad
\varphi=-Mt/\hbar+\sum_n\beta_n^2(\omega_nDt-\sin(\omega_nDt)).$$

These are the exact driven-oscillator solution by completing the square and composing displacements. The free wave energy $D\hbar\sum\omega_n|c_n|^2$ is balanced by the signed bias. Energy variance includes the interaction term. All phases are radians. The input rule for phase per action is quantum mechanics with specified ℏ. No absolute action calibration has been derived.

The causal check uses the retarded Green response between A and B in a common geometry. The earliest continuum response is at $\tau=7/16$, or 7.8407 boundary units in the baseline ground branch. The image kernel for the step response is the sum over integers n of $[(\tau-|z-z'+2n|)_+-(\tau-|z+z'+2n|)_+]/2$. Its integral divided by ℏ times $4g_Ag_B$ for positive force magnitudes is the mediated mixed phase. The static inverse Laplacian has kernel $\min(z,z')[1-\max(z,z')]$, which gives 1/16 for the separated symmetric contacts. The full recurrence at $\tau=2$ therefore gives the **designed** π/2 phase. The two clock bits never flip. They regulate local forces. In the continuum line the endpoint signal has finite speed. An exact discrete step cone applies to the explicit time stencil. The continuous-time lattice has small prefront tails. The global static geometry is a separate assumed coupling.

The 33-level reference has sine amplitudes $a_n=\sqrt{2/34}\sin(\pi(n+1)/34)$ before centering and one spare top level. The incoming coherent weight at final k for branch i is $v_{ik}=a_{k-s(i)}/2$ with centered input, deposit $s(i)=1-x$ or zero. This controlled preparation from the previous study requires a label. Its full actuator is not modeled. With unobserved modes traced out,

$$\rho_{ij}=\sum_k v_{ik}v_{jk}^*e^{i(\varphi_i-\varphi_j)}
\exp[c_j^\dagger c_i-(\|c_i\|^2+\|c_j\|^2)/2].$$

No outcome is selected. Negativity is the sum of absolute negative eigenvalues of the partial transpose. Vacuum return averages $e^{-\|c_i\|^2}$. Common return projects onto the original unshifted ladder after free phase evolution under $M_{00}(k)$ and onto the vacuum, leaving the bits free. This compares to a moving phase standard. It is stronger than checking mean energy, weaker than proving a complete laboratory reset.

The blind control uses one fixed B polarity per run independent of the clock state, with positive probability $(1+c)/2$. Choose $c=\langle N_A N_B s_x s_y\rangle/\langle N_A N_B s_x\rangle$ over the preparation. This matches the ensemble cross term of the initial energy variance with identical magnitudes, bandwidth and populations. It does not match each conditional sector separately. The two pure fixed-polarity results and an independent-line control expose the cost of mixing. The alternative force law scales f at A by the equivalent proper gap divided by its .02 calibration and at B by q/.75.

## 3. When an unobserved detector retains records

For an ideal marker centered on the nominal time $2/D$ with probability rms width w, multiply each coherence by $\exp[-(\Delta t)^2/(8w^2)]$. Common return includes cross terms in k and uses their timing overlaps. This is an additional pointer with no other backreaction, not a detector derived from the materials. Evaluating each branch at its own nominal return also changes its accumulated phase. It is a conditional alignment diagnostic with an explicit marker, not a single laboratory state at one time.

For a thermal preparation put $r_n=e^{-\omega_n/\Theta}$. In the overlap of branches i,j put $z_n=r_n e^{-i(D_i-D_j)t\omega_n}$. Each thermal trace contributes

$$\frac{1-r_n}{1-z_n}\exp\left[i\,{\rm Im}(c_{jn}^*c_{in})-\frac{|c_{in}-c_{jn}|^2}{2}\frac{1+z_n}{1-z_n}\right].$$

The common projection uses a purification of that preparation rotating at the free ground-label frequency. At Θ=80 the added mean energy is .018857. The background geometry is held fixed even in this hot stress test. The vacuum error bounds do not apply to that case. The medium is closed after preparation. Thermal mixing can degrade a record without irreversible heat export.

With $\sigma(\theta)=X\cos\theta+Y\sin\theta$, the frozen angles are the single-clock phases a,b at k=0. Set $A_0=\sigma(a)$, $A_1=-\sigma(a+\pi/2)$, $B_{0,1}=[\sigma(b)\pm Z/\sqrt2]/\sqrt{3/2}$. Use $S=E_{00}+E_{01}+E_{10}-E_{11}$. These settings give $\sqrt6$ in the ideal target. The classical bound assumes independent settings and local responses. These are calculated expectation values. The choice of settings at separated events and all measurement hardware remain open.

## 4. How energy gravitates

For a fluctuation H about the prepared static energy, match the linear term in three coarse placements. Add H directly to M, insert $H/N_B$ in the receiver, or insert $H/\alpha$ into the annulus mass. The receiver correction relative to direct addition is $-H^2/(2bN_B^2)$. The annulus correction is $-2u H^2/[b^2\alpha^2 s(s+s')^2]$ for $s=s_b(m)$ and $s'=s_b(m+H/\alpha)$. Bound the amplitude change using $|e^{ia}-e^{ib}|\le|a-b|$ and the square root of the fourth spectral moment. For the driven vacuum the centered cumulants are $\kappa_j=\sum_n\beta_n^2(D\hbar\omega_n)^j$ for j≥2 and the fourth moment is $\kappa_4+3\kappa_2^2$. The high annulus tail above $\alpha(b/2-m)/2$ is bounded by the fourth moment divided by the fourth power of that cutoff. On the remaining spectrum $s'\ge s/\sqrt2$. Allow twice the square root of tail probability for arbitrary unitary phase continuation. Bounds describe the pinned vacuum line with a single insertion only. They do not bound all spatial gravitational effects or impose support stability.

For a separate **classical** field in 3+1 dimensions use the polar-areal Einstein–scalar constraint with the angular normalization absorbed into the field. Set $A=1-2m(r)/r$ and $\epsilon=(p^2/r^2+r^2\phi_r^2)/2$. Use regular interior data behind a held shell of enclosed mass .95, reflecting boundaries at 4 and 10 and exterior time at infinity. In reduced variables the action is

$$S=\int dt\left[\int_4^{10}p\dot\phi\,dr-F_{10}(m(10),B)\right],\qquad
m_r=A\epsilon.$$

Varying the constraint with initial mass fixed gives an integrating factor. The functional derivative of the boundary term with respect to ε is $V(r)=\alpha_b A(r)\exp[-\int_r^b2\epsilon(s)/s\,ds]$ where $\alpha_b=1-B/[b s_b(m_b)]$. Consequently $\dot\phi=Vp/r^2$, $\dot p=\partial_r(Vr^2\phi_r)$. An insertion in the inner proper mass has coefficient $s_4(.95)\alpha_b\exp[-\int_4^b2\epsilon/r\,dr]$. The outer clock reads $s_b(M)$. Opposite p preserves the initial energy and changes the sign of current. The radial canonical constraints are supplied, not rederived from general covariance. These conditions describe an annulus, distinct from a regular-center cavity. Compare the equations in [Maliborski](https://arxiv.org/abs/1208.2934).

In a two-cell discrete constraint let x,y be the separate mass increments computed on the same initial mass m. The first increment changes the multiplier for the second. The combined increment is $x+y-2xy/(r_2-2m)$. For positive increments this loss decreases strictly with the outer cell radius. This exact result concerns the stated recurrence. The continuum calculation uses a smooth distributed pulse. A sole undifferentiated input energy cannot reproduce every such radial source.

The quantum line and the spherical scalar solve different problems. For related two-qubit mediator models see [Hidaka, Iso and Shimada](https://arxiv.org/abs/2211.09441). The study does not quantize the Einstein constraints, identify the scalar with Maxwell theory or provide a calibrated laboratory scale.

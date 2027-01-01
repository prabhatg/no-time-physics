# A moving charge, quantum light and a false zero of the mobility

[Mode sums and exact small toron control](stiff.py) · [Output](stiff.log) · [Protocol](gate.md)

**Scope.** The lead supplied the single-edge and length-eight transport questions, fixed long-distance α and a harmonic photon approximation. This independent audit tests their infrared assumptions. The projected one-particle hopping t, photon coefficients u and K and exclusion of other bands are inputs. No new fit. Work in three dimensions, pitch and ℏ one. These calculations are conditional on a weakly fluctuating deconfined phase. Photon dressing can change a coefficient even when it cannot change a hopping order.

## Which curvature can be measured?

For integer flux n and raising operator S on each directed link, the change $S_e\mapsto e^{i\theta/L}S_e$ on every forward link along a chosen axis is implemented by $\exp(i\theta\sum_{e\parallel j}n_e/L)$. Diagonal energies and contractible curl terms are unchanged. This holds at finite volume including a hard truncation of n. The same change gives a factor $e^{iqm\theta/L}$ to transport of q units over m links. Thus an external uniform matter twist with freely adjustable gauge holonomy has **exactly flat spectrum** in this setting. This includes the unit-edge rule and applies when all participating species carry matching twists. Noncontractible terms held fixed independently would need a separate check. A zero twist curvature here is no evidence for confinement or interference. The code tests the conjugation on a three-link ring.

Below we pin the flat holonomies, remove the spatial photon zero mode, and use a uniform neutralizing background for a single charge. This is a modified finite-volume problem. Compare [Davoudi et al. on finite-volume QED](https://arxiv.org/abs/1810.05923). An operational alternative would be to prepare states of different total momentum or use two probe species with independently calibrated relative twists. One must demonstrate the same limit. A fixed opposite charge at distance d changes the energy by about $-q^2u/(4\pi d)$ plus image corrections and breaks translation invariance. To resolve a narrow band via pair energies either subtract the interaction independently or make this error small relative to the band splitting, not merely small relative to the rest energy. On a closed integer graph a single net divergence is impossible without the stated modification.

In harmonic Coulomb gauge the longitudinal energy of a point charge relative to the background is $q^2 u G_{\rm lat}(0)/2$ with $G_{\rm lat}(x)=L^{-3}\sum' e^{ikx}/\lambda_k$ and $\lambda_k=4\sum_j\sin^2(k_j/2)$. The prime omits zero. For an opposite pair use $q^2u[G_{\rm lat}(0)-G_{\rm lat}(d)]$. At L=256 the code finds .251849 and .251878 for $G_{\rm lat}(0)$ and $G_{\rm lat}(0)-G_{\rm lat}(L/2)$ respectively. It checks the exact nearest-edge identity. At fixed α and K of order $r^4$, longitudinal energy is of order $r^4$, already much larger than an $r^8$ bandwidth for small r. It contributes to the gap and pair interaction, not an independent order-four hop.

## Equal-time transverse dressing

Set $c=\sqrt{uK}$, $\alpha=q^2\sqrt{u/K}/(4\pi)$. The transverse modes have frequency $c\sqrt{\lambda_k}$ and link-vector covariance $\sqrt{u/K}\,P_T(k)/(2\sqrt{\lambda_k})$, in a midpoint Fourier convention. A straight hop carries the unitary $W=\exp(iq\sum_{\ell=0}^{m-1} A_j(x+\ell\hat j))$. Define

$$
F_m(k)=\left|\sum_{\ell=0}^{m-1}e^{ik_j\ell}\right|^2,\quad
P_{jj}=1-4\sin^2(k_j/2)/\lambda_k,\qquad
G_m=L^{-3}\sum'\frac{F_m P_{jj}}{\sqrt{\lambda_k}},\quad
J_m=L^{-3}\sum'\frac{F_m P_{jj}}{\lambda_k}.
$$

Gaussian averaging gives $Z_m=\langle W\rangle=\exp(-\pi\alpha G_m)$. At fixed observed α, q drops out. A string and its individual links differ because the covariance includes cross terms. $Z_m$ is an equal-time matrix element, not a particle pole residue. Only fixed m is considered. In particular, neither a long-string perimeter limit nor a continuum limit at fixed physical length is implied.

| L | $Z_1$ | $Z_8$ | $64 Z_8$ |
|---:|---:|---:|---:|
| 16 | .993092 | .906135 | 57.993 |
| 64 | .993067 | .904886 | 57.913 |
| 128 | .993065 | .904814 | 57.908 |
| 256 | .993065 | .904795 | 57.907 |

Here α is $1/137.035999206$. The code verifies the same quadratic form by summing real-space link covariances. Both kernels are bounded uniformly in L. On an integer momentum shell $\|n\|_\infty=h$ with representatives in $[-L/2,L/2]$, $\lambda\ge16h^2/L^2$ and there are at most $24h^2+2$ momenta. Hence $G_{\rm lat}(0)\le13/16$, $J_m\le13m^2/16$, and $G_m\le m^2\sqrt{13/16}$ by Cauchy–Schwarz. The infrared contribution to J from shells through $\epsilon L$ is $O(\epsilon)$, that to G is $O(\epsilon^2)$. No volume power can supply the missing orders of r through this overlap.

## A uniform bound on dispersion in the translation-invariant approximation

In a total-momentum fiber, take the moving endpoint as the origin. Its positive-direction hop acts on photons by a Weyl displacement followed by a photon translation $T_j$ through m links, up to a phase $e^{imp_j}$. Reverse hopping is the adjoint. This follows by changing variables from absolute photon coordinates to coordinates relative to the endpoint. Let $H_f$ be the normal-ordered harmonic photon energy and set

$$
H(p)=M_0+H_f-t\sum_j(e^{imp_j}W_jT_j+\mathrm{h.c.}),\qquad
E_v(p)=M_0-2t Z_m\sum_j\cos(mp_j).
$$

This assumes t positive and **uniform** transverse stiffness. $M_0$ includes the longitudinal self energy. For m=8 a single residue sublattice has reduced Brillouin zone. A small torus may not even admit a nonzero small momentum in this zone.

For an arbitrary normalized photon state with energy $e=\langle H_f\rangle$, write $C=J_m/G_m$ and $Z=Z_m$. Each $W_j$ displaces one normalized collective oscillator. The squared norm of the displacement vector is $2\pi\alpha G_m$, and the sum of squared components divided by mode energy is $2\pi\alpha J_m/c$. Weighted Cauchy–Schwarz on annihilation operators bounds the mean occupation of that collective mode by $Ce/c$, both before and after $T_j$ since translation conserves $H_f$. Let P project that mode onto vacuum, with spectators unrestricted. Then $PW_jP=ZP$, the two off-diagonal block norms are $\sqrt{1-Z^2}$ and the remaining block of $W_j-Z$ has norm at most $1+Z$. Thus

$$
|\langle(W_j-Z)T_j\rangle|\le2\sqrt{(1-Z^2)Ce/c}+(1+Z)Ce/c.
$$

In the photon occupation basis, $|1-\exp(i m\sum k_j)|\le m\sum |k_j|$ for each direction, with photon multiplicities. Summing over directions gives $\sum_j|\langle T_j-1\rangle|\le m\sqrt3\pi e/(2c)$ since $|k|\le\pi\sqrt{\lambda_k}/2$. Minimize the resulting lower bound over $\sqrt e$ and use the photon vacuum as trial state. With $A=6(1+Z)C+\sqrt3\pi mZ$, $B=36(1-Z^2)C$, this gives, for $At<c$,

$$
0\le E_v(p)-\inf\operatorname{spec} H(p)\le B\frac{t^2}{c-At}.
$$

C stays bounded for fixed m at large L by the convergent positive G and finite J. This bound needs no spectral gap and is uniform in momentum. It controls a finite difference $E(h\hat j)-E(0)$ to the same absolute error. At L=256, m=8, $t/c=10^{-5}$ and $h=2\pi/L$, the relative error bound against $2tZ[1-\cos(mh)]$ is .001574. The cosine-to-quadratic factor is .99679. This is a sensitivity point, not an estimate of t from data. A joint limit $\sqrt{t/c}\ll m h\ll1$ recovers curvature $2m^2 t Z$ in the finite-difference sense.

At fixed L the coefficient of the second-order correction to that curvature is also infrared bounded. Applied to vacuum each directed hop makes a coherent state. The squared norm of its nonvacuum component after $H_f^{-1/2}$ is at most $2\pi\alpha J_m/c$ by $1/(\sum_i\omega_i)\le\sum_i1/\omega_i$ on any nonempty photon configuration. The six directed terms in this vector sum have two nonzero first and two nonzero second derivatives along j. Twice differentiating its squared norm bounds the correction relative to $2m^2 t Z$ by $32\pi\alpha J_m t/(Z c)$. The multiplier of $t/c$ at L=256 is .124 for one link and 2.964 for eight. Neither a bounded second coefficient nor the energy inequality establishes the exact zero-momentum second derivative after taking infinite volume at fixed t. See [nonrelativistic QED mass-shell analysis](https://arxiv.org/abs/math-ph/0507043) for the distinct infrared issue.

## An impurity that the uniform calculation misses

In the bright oscillator rule put $b=\omega_b$ relative to the dark frequency, $d=1-b^2$ and $z=1-\lambda$ for a squared frequency λ. Below the first nonlocal bright hop the diagonal condition is $1/d=1/z+r^2 W_2/z^3+r^4 W_4/z^5+\cdots$ with $W_n$ the n-step returns, on sufficiently large boxes. Since $W_4$ includes $2\cos\Phi$ for each touching elementary plaquette, the occupied frequency acquires $-r^4\cos\Phi/(b d^3)$ there. Thus a static bright particle adds positive local curl stiffness **at the same order** as the vacuum stiffness. It is small relative to many vacuum channels, but cannot be dropped on power-counting grounds.

In a Gaussian fixed-endpoint calculation this changes the two oscillator vacua at the endpoints. More generally, suppose each endpoint raises at most 12 plaquette coefficients by a factor at most a≥1. Let R and S be their positive wavefunction precision matrices on the transverse nonzero modes, and D the uniform one. The operator square-root inequality gives $D\le R,S\le\sqrt a D$ and the rank bound gives $\det(R)/\det(D),\det(S)/\det(D)\le a^6$ by applying it before the square root. For generalized eigenvalues of $(S,R)$ with logarithms $l_i$, $\max |l_i|\le\log(a)/2$. Min-max relative to D bounds $\sum_{l_i>0}l_i\le6\log a$ and similarly for the negative part by interchanging S and R. Gaussian integration gives the vacuum shape overlap $\prod_i \cosh(l_i/2)^{-1/2}\ge\exp[-12\log^2(a)/32]$. The displacement factor uses inverse precision $[(R+S)/2]^{-1}$ and lies between $Z_m$ and $Z_m^{1/\sqrt a}$. These bounds protect the **first-order** hopping coefficient, not all higher corrections. The uniform dispersion bound above assumes translationally uniform photons and is not proved here for the moving impurity. Compact monopoles, induced velocity terms, other particle bands and non-Gaussian gauge dynamics remain open tests.

## Extension to a moving positive stiffness defect

The softer conclusion needed to decide a **power** of the hopping survives the impurity. Here is a volume-uniform argument within this harmonic one-endpoint model. Write $x=t/c$, divide the Hamiltonian by c, rescale $X=A/(u/K)^{1/4}$ and omit the constant rest term. In the frame of the endpoint let
$$
H^0=\sum_k s_k a_k^\dagger a_k+V,\quad
s_k=\sqrt{\lambda_k},\qquad V=\tfrac12\sum_{b\in B}d_b[(\operatorname{curl} X)_b]^2.
$$
The sum over k includes both polarizations. B is a fixed finite set of plaquettes with $0\le d_b\le a-1$, and a finite independent of L and x. Hopping is still the same sum of six translated unitaries, now with coefficient −x. Write $\mathcal Z$ for the actual static Gaussian matrix element of $W_j T_j$ between ground states in this frame, real by Gaussian integration and direction-independent for a cubic defect. Thus it includes the change of vacuum as the defect moves. It obeys the previous rank and displacement bounds.

Let $\epsilon=x^{2/3}$ and separate hard $s_k\ge\epsilon$ and soft $s_k<\epsilon$ modes. Write $H_h,H_s$ for their free energies, $V_h,V_s$ for V separately evaluated on the two field parts. All estimates below have constants independent of L at fixed m, charge coupling and impurity bounds.

1. A single soft curl has squared field coefficient at most $C s_k/L^3$ per mode. The number of soft modes is at most $C L^3\epsilon^3$ by momentum-shell counting, including when there are none. The annihilation bound used above and its creation counterpart give $V_s\le C\epsilon^3(H_s+\epsilon)$ as forms. The mixed term satisfies
$$|V-V_h|\le\epsilon^2 V_h+(1+\epsilon^{-2})V_s.$$
Therefore
$$H^0\ge(1-\epsilon^2)(H_h+V_h)+(1-C\epsilon)H_s-C\epsilon^2.$$
The ground energy $e_h$ of $H_h+V_h$ is uniformly bounded by its free vacuum expectation. Its excitation gap is at least ε because the stiffness perturbation is positive. Testing with this hard ground state times the soft vacuum costs only $e_h+O(\epsilon^4)$. In particular $\inf H^0=e_h+O(\epsilon^2)$.

2. Let P project onto that hard ground state, leaving arbitrary soft modes. For any normalized trial vector ψ, put $b=\|(1-P)\psi\|$. Dropping hopping matrix elements outside P costs at most $Cxb$, absorbed into the available positive term $(1-\epsilon^2)\epsilon b^2$ at cost $O(x^2/\epsilon)$. Within P the hopping factorizes into the hard Gaussian coefficient $\mathcal Z_h$ and a soft $W_s T_s$. The square of the soft string phase as a form is at most $C\epsilon(H_s+\epsilon)$. Indeed each coefficient squared is bounded by $C/(L^3s_k)$ and the sum divided by $s_k$ is bounded by $C\epsilon$ from the same shell count. The inequality $|e^{iy}-1|\le |y|$ and the translation estimate then bound the soft matrix-element error by $C(\sqrt{\epsilon(e_s+\epsilon)}+e_s)$ for $e_s=\langle P\psi,H_s P\psi\rangle$. Multiplying by x and absorbing the $e_s$ terms into the remaining positive soft energy costs $O(x\epsilon+x^2\epsilon)$. Replacing $\|P\psi\|^2$ by one costs at most $6xb^2$, also absorbed for $x\ll\epsilon$. The product trial above gives the corresponding upper estimate. Thus
$$
[\inf H(p)-\inf H^0]_{\text{in units of }c}
=-2x\mathcal Z_h\sum_j\cos(mp_j)+O(x^{4/3}).
$$

3. The estimates are unchanged up to constants for cutoffs in $[\epsilon/2,\epsilon]$. Compare the last formula at p=0 for two such cutoffs at the **same** $x=\epsilon^{3/2}$. This gives $|\mathcal Z_h(\epsilon)-\mathcal Z_h(\epsilon/2)|\le C\sqrt\epsilon$. Sum over dyadic halvings until the soft set is empty at fixed finite L. The geometric sum is uniform in L, so $\mathcal Z_h$ can be replaced by $\mathcal Z$ at the same $O(x^{4/3})$ energy accuracy.

Consequently the coefficient of the bandwidth is bounded away from zero for the moving positive defect, and finite differences in the joint window $(t/c)^{1/6}\ll m h\ll1$ retain the leading hopping order. This estimate gives no useful finite numerical constant for the remainder. It applies to a single translated local impurity and uniform neutralization. A second anchored impurity breaks translation symmetry. Nonquadratic compact fluctuations, a change of the electric kinetic term or of the hopping operator, a vanishing ratio of the two stiffnesses, and extra gapless channels would need their own control. No statement about a sharp charged pole is needed.

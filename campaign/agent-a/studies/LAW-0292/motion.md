# A polarization test of inertia

## Hold velocity fixed before taking the weak-coupling limit

**Analytical derivation** with [exact coefficients](levels.log). Minimize $E_q(p)-v\cdot p$ separately on the two free branches. Expand the relative kinetic term about those minima. At leading order the stationary energy is the phase along the trajectory. At fixed total momentum the first-order binding shift is the same Legendre perturbation evaluated at the free velocity, since the displacement of the saddle drops out. Subtract the free pair. For small velocity the binding contribution becomes $-B_n+F B_n v^2$, hence the inertial correction −2F times binding.

On each leg the soft Maxwell current after residue normalization is $(1,v)$ times charge by differentiating the gauged pencil with respect to energy and momentum. The energy transfer is $v\cdot k$ to first order in the small exchange momentum k. This gives

$$-\frac{4\pi\alpha(1-v^2)}{k^2-(v\cdot k)^2}.$$

The coordinate potential is $-\alpha\sqrt{1-v^2}/|r'|$ with $r'_\parallel=\gamma r_\parallel$ and unchanged transverse coordinates. In these coordinates the relative inverse mass tensor is the sum of band Hessians stretched on both indices by the same transformation. This retains all powers of v at leading binding order.

Expanding instead at small v, the potential correction is $\alpha v^2[1+(\hat v\cdot\hat r)^2]/(2r)$. The quartic kinetic corrections come from the Hessians at $p_q=v/a_q+O(v^3)$. Write $Q_{ij}=\langle p_i p_j\rangle/\langle p^2\rangle$, $\eta=\hat v^TQ\hat v$, $\rho=\sum\hat v_i^2 Q_{ii}$. By the tensor virial,

$$F=1+\eta+(4+8\eta)\beta+12\chi\rho,\quad
\beta=\mu_r\sum B_q/a_q^2=-1/8,\quad \chi=\mu_r\sum C_q/a_q^2=-100/2673.$$

Thus $F=1/2-400\rho/891$. A relativistic control gives 1/2 because χ=0. For S use $Q=I/3$, and for real P polarization e use $(I+2ee^T)/5$. The S result and arithmetic mean over the four n=2 levels are $1873/5346$. The trace survives internal mixing. An individual S and a longitudinal P may mix through odd terms of order $v\alpha^3$. No isolated longitudinal line is inferred from its diagonal entry.

Choose drift along (110). Exchange of x and y protects the transverse in-plane mode (1,−1,0) and reflection of z protects (001). Their ρ values are 2/5 and 1/5. For the 1S to 2P gap the coefficient in $f(v)/f(0)=1-Dv^2+\cdots$ is $(4F_S-F_P)/3$, respectively 5779/16038 and 5299/16038. The **out-of-plane minus in-plane frequency**, divided by the zero-speed gap, is

$$-4\chi v^2/5=80v^2/2673.$$

Body diagonal and axial transverse splittings vanish by symmetry. The axial forecast of a P orientation difference refers to longitudinal versus transverse and does not provide two protected lines. The face choice removes this ambiguity. [Lean](Atom.lean) checks the strict sign for negative cubic coefficients. Extra interactions with long-range anisotropic exchange, or a new cubic operator of opposite sign, can invalidate it.

## Finite drift and sign checks

**Analytical sign test.** For satellites with positive gaps and a Schur subtraction proportional to $\sum t_i/(b-h^2t_i/z)$, $t_i=p_i^2$, each summand has positive second derivative in t when $b,z,h^2>0$ and its denominator stays positive. At face drift a transverse in-plane tilt probes the larger first derivative at nonzero t and also the second derivative, while the out-of-plane tilt probes the first derivative at zero. Common radial derivatives cancel. With negative energy derivative of the Schur equation the in-plane inverse mass is smaller. This argument requires the two separate stationary minima on this ray.

For the resulting diagonal Coulomb operator stretch each coordinate by dividing it by the square root of its inverse mass. The kinetic operator becomes isotropic, and the attractive potential is more negative where the magnitude of the in-plane coordinate exceeds that of the out-of-plane one than at the swapped point. In the positive octant take the out-odd sector ground state. Sort each pair of reflected values by putting the larger amplitude on that favored side. The result vanishes on the in-plane zero face by the original out-odd Dirichlet condition, and is admissible for the in-odd variational problem. Exchange of the two coordinates preserves the gradient integral under this max/min sorting. Near the out-zero face the old out-odd amplitude vanishes while its partner is positive, so the potential integral falls strictly. This proves the sign in the reduced Hamiltonian with the stated symmetries.

**Interval test** in [drift.py](drift.py). With n equal active components the determinant factor is $xbz-Gp^2(z+x/n)$. Bisect its first root and solve $D_p+v D_E=0$ on the ray. On $0<p\le0.1$ the centered rest energy gives positive Schur value since $b\ge16/27$, $z\ge1$, and the upper endpoint $1+2p^2/3$ makes x negative. The pencil decreases in that interval, satellites stay positive and the first root is 1-Lipschitz as in the parent. All bisection signs used must be strict. Implicit derivatives give the Hessians.

For global minimality translate the pencil by momentum u and energy $v\cdot u$. Its quadratic increment is $u^2-(v\cdot u)^2$. The linear increment vanishes in expectation in the kernel and has norm at most $c|u|$, $c=\sqrt{2G}+2|p-v(E-q/3)|+4v/9$. Interlacing with the satellite block gives a gap at least $g_*=\min(b,z)-\sqrt G p$. For a trial vector of off-kernel norm r, the trace norm of the change of its rank-one projector is 2r. Thus positivity follows from $g_* r^2-2c|u|r+(1-v^2)|u|^2>0$ away from the saddle. Arb checks $c^2<g_*(1-v^2)$ and Lean checks the implication. At each momentum the translated energy is below the upper root since the pencil is positive there and at zero and the positivity interval is convex.

Let d be the diagonal stretched inverse masses. Divide energies by $\alpha^2(1-v^2)$. Take an isotropic Coulomb trial state with inverse mass $\bar d$ the average with weights w=(1,1,1) for 1S or weight 3 on the odd axis for 2P and 1 elsewhere. Its mean is $u=-1/(2n^2\bar d)$, now with principal quantum number n. The residual norm squared is

$$\frac{2\sum w_i(d_i-\bar d)^2}{(\sum w_i)(2+\sum w_i)}
\frac{4n/(\ell+1/2)-3}{4\bar d^4 n^4}.$$

The first factor integrates the angular fourth moments, the second uses the hydrogenic expectation of $p^4/4$ from squaring the Coulomb equation. By operator comparison the second level in each chosen parity sector lies above or at $t=-1/[2(n+1)^2\min d]$. Since t exceeds the trial mean, the spectral variance bounds the ground energy between $u-\mathrm{residual}^2/(t-u)$ and u. Lean verifies the last inequality given the spectral premise. [Arb enclosures](drift.log) for the fractional splitting divided by speed squared follow.

| Speed | Center | Outward radius |
|---:|---:|---:|
| 0.01 | 0.029928 | 0.000000599 |
| 0.03 | 0.02992 | 0.00000477 |
| 0.05 | 0.0299 | 0.0000109 |

## What to detect

**Analytical tree estimates.** The dipole matrix element is $128\sqrt2\,a_0/243$. The 2P E1 rate is $(4/3)\alpha f^3|\langle r_e\rangle|^2=(256/6561)\mu_r\alpha^5$. At 1S threshold each photon has unit energy. In the two exchange diagrams the virtual charged line has energy 1/3 and unit momentum along ±n. Only satellite vertices survive transverse projection Π. Eliminating D and the central mode gives $R=(82/27)I-G\operatorname{diag}(n_i^2)/3-Gnn^T/2$. The seagull plus the two exchanges give $2e^2\Pi(I-GR^{-1})\Pi$. With the identical-photon factor, unit centered external masses and $|\psi(0)|^2=(\mu_r\alpha)^3/\pi$, the width is $\mu_r^3\alpha^5$ times the angular mean of the trace of the squared projected matrix without $2e^2$. Bounding the subtractions by $5G/6$ gives [6272/3481,3042/1681]. [Three directions checked exactly](levels.log).

At α=1/137 the small-speed signal is roughly 4.1, 37 and 103 combined rest electromagnetic widths at the three speeds [respectively](observables.log). This is a resolution target. Extra losses and reference emission must be bounded independently. Use counterpropagating probes transverse to drift, swap polarizations across matched geometries, reverse drift and interleave axial nulls. Average opposite beams to remove linear Doppler leakage. Correct finite photon recoil of relative order $\alpha^2$, calibrate polarization-dependent gain and compare the frequency difference divided by the mean to remove a common multiplicative scale. The interval bounds do not cover these apparatus effects.

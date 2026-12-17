# Independent challenge · what does the cut measure?

**CONDITIONAL scope.** Use the vacuum half-space of a free massless field in four dimensions, a planar cut of large area A and the same proper-time measure as the bulk determinant. Keep only the ultraviolet area coefficient. Discard no gauge components before imposing the covariant constraint. Test the rival that counts propagating polarizations alone. This duplicates none of the numerical sphere spectrum.

## Quotient calculation

**VERIFIED algebra.** Divide the Euclidean normal plane by rotations of odd order N. In the signed heat trace subtract the flat volume term. The remaining term is $A K(N)/(4\pi s)$ at proper time $s$. For rotation angle $\theta_j=2\pi j/N$, integration of the flat two-dimensional Gaussian at separation $|x-R_jx|$ gives $1/\det(1-R_j)=1/(4\sin^2(\theta_j/2))$. Hence

$$K(N)=\frac1N\sum_{j=1}^{N-1}\frac{\chi_j}{4\sin^2(\pi j/N)}.$$

| Field | Signed character | K |
|---|---|---|
| Real minimal scalar | 1 | $K_0=(N^2-1)/(12N)$ |
| Four-component Dirac | $-4(-1)^j\cos(\pi j/N)$ | $2K_0$ |
| Maxwell in Feynman gauge | $2+2\cos\theta_j-2$ | $2K_0-(1-1/N)$ |

**VERIFIED algebra.** The extra minus sign on the spin lift makes its Nth power the identity. The other minus sign is fermionic. The last −2 is the complex ghost. For a character $\cos(k\theta_j)$ call the sum $F_k$. Differencing twice gives $F_{k+1}-2F_k+F_{k-1}=1/N-\delta_{k,0\bmod N}$. Periodicity and zero sum over k give $F_k=K_0-k(N-k)/(2N)$ on $0\le k\le N$. Use $k=(N+1)/2$ for the spin lift. [Exact replay](verify.py) reduces all three sums modulo cyclotomic polynomials through N=17 without rounding.

**CONDITIONAL continuation.** Take the regular cone continuation in $n=1/N$, following [He et al., §§2.3–2.4](https://arxiv.org/abs/1412.5606), for spins through one. The discrete sums alone do not select an analytic continuation. For example adding $\sin[\pi(N-1)/2]$ passes every odd-order check while changing the derivative. We use the smooth near-tip curvature prescription for an additional scalar $\xi R$ insertion. Since $\int R=4\pi(1-n)A$ in the localized term, the first-order Duhamel insertion $-s\xi\operatorname{Tr}(R e^{s\nabla^2})$ contributes $-\xi(1-n)$ to K. This is a local variation at n=1, with no claim for a singular potential at finite deficit.

**VERIFIED normalization given that continuation.** The signed log partition function includes half the heat trace integrated with $ds/s$. The entropy operator $1-n\partial_n$ kills the volume term. As $K(1)=0$, the area coefficient in units $I/(48\pi)$, $I=\int_{s_0}^\infty ds/s^2$, is $6K'(1)$ with the prime **in N**. The scalar, Dirac and Maxwell weights are $1-6\xi,2,-4$. Thus $S_{\rm cone}/A=2\pi M_{\rm ind}^2$ for the bulk convention $\Gamma_E\supset-M_{\rm ind}^2\int R/2$. Both coefficients are local variations of one determinant. Counting the agreement as two independent measurements of G would double-count evidence. See [Solodukhin](https://arxiv.org/abs/1502.03758).

## Gauge audit and the near match

**VERIFIED independent sign check.** On a closed oriented normal two-manifold, every nonzero scalar eigenfunction supplies one exact and one coexact one-form. Harmonic modes contribute $b_1-2b_0=-\chi$ to the vector excess. For each positive transverse eigenvalue this factor multiplies a surface scalar heat trace. The two transverse components cancel the two ghosts. Glue a smoothed tip into a normal surface and subtract n copies away from the tip. The localized Euler defect is $1-n$ per branch point by Gauss–Bonnet. This recovers the negative surface term in K. The transverse constant mode and global flux sectors require separate treatment and do not change this extensive ultraviolet coefficient. This argument uses a product geometry and a common mode measure. See [Donnelly and Wall, eqs. 26–28](https://arxiv.org/abs/1506.05792).

**CONDITIONAL rival.** Gauss law across the cut leaves a choice of boundary data. In a regional algebra where normal electric flux is central, the flux distribution contributes a classical entropy alongside conditional bulk entropy. A continuum flux measure with heat-kernel regularization can yield a **negative** divergent contribution [Donnelly and Wall](https://arxiv.org/abs/1412.1895). It does not imply a finite collection of positive density operators has negative von Neumann entropy. Counting two flat polarizations alone is a useful competing area rule. It omits the edge prescription and cannot substitute for the covariant determinant while retaining its bulk response. We use the free quadratic approximation separately per gauge generator, without inferring an interacting nonabelian edge measure.

| Four real scalars and 12 vectors | Flat polarization benchmark | Covariant minimal | Covariant conformal |
|---|---:|---:|---:|
| 45 Weyl | 73 | 1 | −3 |
| 48 Weyl | 76 | 4 | 0 |

**REFUTED in this prescription.** The 76 is within one percent of the primary $24\pi$ target. It is the wrong coefficient for induced gravity. Omitting the vector contact alone inflates the minimal result by 72. At nonnegative ξ and with any Maxwell field, the polarization benchmark strictly exceeds the covariant result. For either row equality by scalar tuning would require $\xi=-3$. The [log](verify.log) includes six Z3 exclusions.

## A state-dependent check

**VERIFIED conditional counterexample.** Prepare a coherent displacement of a free scalar on the Minkowski vacuum with $\phi(x)=a\exp[-x^2/(2L^2)]$ at time zero, zero conjugate momentum and constant transverse profile. Take densities per unit area with an infrared regulator and $L$ large compared with the cutoff. The half-space covariance is unchanged, so the Gaussian von Neumann entropy shift vanishes. The vacuum modular energy uses the canonical boost or equivalently the improved boost plus a boundary term [Herzog and Nishioka](https://arxiv.org/abs/1610.02261). At this instant

$$
\frac{\Delta K_{\rm can}}{2\pi A}=\int_0^\infty x\,(\partial_x\phi)^2/2\,dx=a^2/4,\qquad
\int_0^\infty x\,\partial_x^2\phi^2\,dx=a^2.
$$

**VERIFIED algebra.** Improvement subtracts $\xi\partial_x^2\phi^2$ from energy density. The scalar curvature insertion shifts the conical entropy by $-2\pi A\xi a^2$. The improved boost shift **alone** would give a negative answer at $\xi=1/3$. Subtracting the matching contact shift restores $\Delta K_{\rm imp}-\Delta S_{\rm cone}=\Delta K_{\rm can}-\Delta S_{\rm vN}=2\pi A a^2/4$. This is the ordinary relative entropy in this state family. The same result holds at ξ equal to 0, 1/6 and 1/3 while the induced scalar curvature weights are +1, 0 and −1. Flat-state distinguishability cannot determine even the sign of this term. An independent curvature probe could test ξ through a shift $\delta m^2=\xi R$ at fixed background curvature.

**UNRESOLVED.** No derivation here selects a flux measure, curvature coupling, state of a finite causal order, analytic continuation from order data or microscopic length. The planar calculation does not establish a propagating metric. [Cone design](protocol.md) and [coherent-state supplement](wave-design.md) were hashed locally before numerical checks. Run bash replay.sh in this directory with the parent Python environment. Exact output only.

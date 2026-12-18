# When the photon can actually produce the pair

## Tree selection rule

**Analytical argument.** In the finite [local pencil](spectral.md), with minimal coupling, assume free outgoing modes, the model valid to arbitrary momentum and no additional selection rule. For simultaneously commuting A,B,T, diagonalization gives independent species. Each has a constant four-momentum offset that cancels in its own neutral pair. Cross pairs may cost less than the photon but the current is diagonal. A simple example has two unit masses and temporal offsets ±3/4 at K=3 [Z3](gates.log). The unbroken species symmetries preserve this result in the flat theory when the entire action and regulator admit the phase removal.

The physical reviewer proposed the following converse at tree level. Let the photon travel along n. Split longitudinal momentum in fractions x,y=1−x strictly inside the unit interval and choose opposite transverse momenta $\pm r u$ with $r=\sqrt K R$. At high K write $H=B+n\cdot T$. The two daughter residual energies after subtracting xK,yK approach the eigenvalues of $H+R^2/(2x)$ and $-H+R^2/(2y)$ in a common internal basis. Choose $\lambda_a<\lambda_b$ of H. Energy equality selects $R^2=2xy(\lambda_b-\lambda_a)$. The transverse current up to charge and nonzero normalizations is the matrix element of $2r u I+2T_\perp$.

* With polarization ε orthogonal to n and u only $2T_\epsilon$ survives. If $[H,T_\epsilon]\ne0$ an off-block current survives. If every such commutator vanishes, using both ±n gives $[B,T_i]=[T_i,T_j]=0$.
* In the remaining case choose generic n separating distinct simultaneous shift blocks. If A connects blocks a,b, first-order mixing of the two daughters gives overlap $-A_{ab}/[2Kxy(\lambda_b-\lambda_a)]+o(K^{-1})$ up to phase. This follows by dividing the off-block source A by the diagonal gaps $2xK(\lambda_b-\lambda_a)$ and $2yK(\lambda_b-\lambda_a)$. For polarization u the term $2r$ times this overlap dominates the $O(K^{-1})$ off-block T amplitude. It is small but nonzero.

**Degeneracy check.** For charge sign q linearize with Hermitian blocks $[2qB,\sqrt C;\sqrt C,0]$, $C=A+p^2+2q p\cdot T$ in the conjugation-adjusted basis. The first component solves the pencil. Write $s=K^{-1/2}$. Multiplication by $s^2$ separates the positive cluster tending to x or y from its negative counterpart. The square root is analytic near the positive scalar leading C after rescaling. Identify the positive cluster by projecting its limiting isometry $(I,I)/\sqrt2$ and orthonormalizing. Expanding the restricted matrix, the order-s term vanishes and the residual energy matrices above have error O(s) in value and R derivative. Form their tensor sum L with conjugation on the second leg. Near a positive crossing, $L_R=R/(xy) I+O(s)$. All ordered eigenvalues in the crossing cluster have roots there by monotonicity. At distinct roots the divided difference of L between the two kernel vectors has zero matrix element. It is a positive scalar times identity plus O(s), so the vectors have overlap O(s). Choose orthonormal product eigenvectors at repeated roots. The limiting vectors span the entire crossing space, preventing internal rotations from hiding a nonzero projected current. In the commuting-shift case apply this to the in-plane current divided by s using the block expansion above. The squared sum stays positive on a small patch of x and azimuth, with finite nonzero R Jacobian. This establishes a positive phase-space contribution for sufficiently high momentum under the stated assumptions. No all-orders photon lifetime theorem is claimed.

**Exact spatial test.** With $T_i=\sigma_i/2$, A=I and B=0 the lower energies squared are $1+p^2-|p|$. At K=3 take equal longitudinal split with each magnitude $(1+\sqrt6)/2$. For opposite transverse momenta along x the y vertex squared divided by $e^2$ before residues is $(3/(1+\sqrt6))^2>0$ by [projector trace](match.py).

## Time-only mixing with a continuous symmetry limit

Set $A=\operatorname{diag}(1,1+2h)$, $B=\sigma_x/2$, T=0, $c=1+h$. For energy E, $R=\sqrt{E^2+h^2}$ and the lower branch has $p^2=E^2-c+R$. The upper branch uses −R. Its momentum is below $E-1/2$ while the lower momentum is below $E+1/2$ for $h\ge0$ (use $R\le E+h$ and the upper rest threshold). Thus only the lower pair can contribute. For $X+Y=K$ and $S=\sqrt{Y^2+h^2}$ the longitudinal momentum of the first daughter is $X+(R-S)/(2K)$. Its transverse momentum squared and squared internal overlap are

$$P=\frac{YR+XS}{K}-c-\frac{(R-S)^2}{4K^2},\qquad
O=\frac{1+(h^2-XY)/(RS)}2.$$

P decreases for $X>K/2$ since $S-R<0$, $YX/R-XY/S<0$ and the final subtraction grows. P is nonpositive at the endpoint where a daughter is at rest. Thus conversion becomes available at $K=2\sqrt{1+2h}$. For h=3/2 this is 4. The [spectral witness](match.log) has vectors (2,∓1) normalized, b=∓2/5 and μ=$2\sqrt{11}/5$. The overlap vanishes at h=0. Rationalizing its numerator gives $h^2K^2/(RS-h^2+XY)$, establishing quadratic suppression at fixed K above the limiting cut.

The positive pole norm per leg is $2n(E)=2E(1+1/(2R))$. In the phase space integral $p\,dp=n(E)dE$, so changing to both energies cancels the residues. Average $(2p_\perp\cdot\epsilon)^2$ over azimuth to get 2P. The distinguishable daughters require no factor of one half. For either polarization,

$$\Gamma/e^2=\frac{1}{8\pi K^2}\int_{P\ge0}P\,O\,dX.$$

[Arb](width.py) bisects the endpoint, integrates half the symmetric interval with 1024 Simpson panels, and bounds the fourth derivative using interval Taylor series on each panel. Near K=4 the residual available energy is $(K-4)/6$ and the two relative curvatures are $23/216$ longitudinal and $5/12$ transverse. The residue-weighted current squared divided by $e^2$ is $p_x^2/16$ at leading order. Integrating on the ellipsoid gives $\Gamma/e^2=3(K-4)^{3/2}/(400\pi\sqrt{23})+O((K-4)^{5/2})$. At 4.000001 the interval ratio to this leading term is 0.999999367277 ± $2.0\times10^{-13}$.

| K | Rate divided by e² at h=1.5, rounded |
|---:|---:|
| 4.001 | 1.57316 × 10⁻⁸ |
| 4.1 | 1.47853 × 10⁻⁵ |
| 5 | 2.79083 × 10⁻⁴ |
| 8 | 6.09377 × 10⁻⁴ |
| 32 | 1.70127 × 10⁻⁴ |

[Full enclosures](width.log). At fixed K=5, lowering h to 1.5/4096 moves the cut to 2.000732 while the rate falls to $(1.70241\pm0.000006)\times10^{-10}$ in the same units. A finite survival experiment alone cannot supply the uniform kinematic hypothesis.

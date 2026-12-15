# A transverse pole with all eight fine modes

The finite-momentum test passes at the symmetric large-N saddle. **The test at finite electric strength remains open.** Solving the eight-mode inverse including charged loops shifts the Wilson-free axial speed by up to .00093231 relative to freezing the optical components. The optical correction is much smaller after matching the leading photon strength. An independent 10% magnetic anisotropy splits the speeds in every matched case. Hypercubic symmetry remains a physical assumption.

[Protocol](protocol.md) · [Follow-up](extension.md) · [Scan](radial.csv) · [Summary](scan.log) · [Direct controls](verify.log) · [Proof checks](proof.log)

## One matching rule

Use the [LAW-0190 action](../../LAW-0190/stability.md) at its bounded symmetric saddle with two charge-one complex components per replica, common gap parameter m and N replicas. The neutral field couples different flavors and has no Hessian mixing with A. The leading transverse kernel per replica differentiates the same action

$$
 \beta_0\sum_f(1-\cos F_f)+2\operatorname{Tr}\log H_U .
$$

Take the [measured gradient](acoustic.log) $k_\gamma$ of the determinant and choose $\beta_0=1/(4\pi N\alpha)-k_\gamma$. This matches the zero-momentum **leading** residue to $4\pi\alpha$. Keep the inherited binding trajectory $1/g=B_0+\kappa$ in [dispersion.csv](dispersion.csv), which supplies the saddle matter energies and cut bounds. No velocity fits. Compare $\sqrt{E(p)^2-E(0)^2}/p$ on axis at $p/E_0=.5,1,2$, $E_0=2\operatorname{asinh}m$. The largest momentum gives these results across $N=1,2,4,8$ and $\alpha=1/16,1/32$.

| m | photon range | constituent | neutral pair | max/min − 1, worst |
|---:|---:|---:|---:|---:|
| .1 | .996715–.997030 | 1.00002093 | .99980464 | .00331642 |
| .05 | .999176–.999283 | 1.00000137 | .99998499 | .00082642 |
| .025 | .999794–.999828 | 1.00000009 | .99999889 | .00020607 |
| .0125 | .999949–.999959 | 1.00000001 | .99999988 | .00005139 |

All 96 extrapolated comparisons and 24 control comparisons (induced only and β₀=2) meet the 1% gate. The matched spread falls about fourfold per halving. The matter rows repeat the same saddle across the eight extrapolations. These are correlated kinematic tests. The static strength is set by hand. Time steps, the spatial norm and equal axes come from the cell. Neither duration nor distance is derived. The data permit a background metric. The test measures dispersion, leaving a causal front and moving-frame invariance unresolved.

Positive bare plaquette stiffness requires $N\le 1/(4\pi\alpha k_\gamma)$ in this approximation. Even at the weakest target the integer maximum falls from 128 to 68. In the LAW-0190 disk completion the exact support condition $C=N\langle|\sigma|^2\rangle<Nm^4$ requires N above 7897 even at m=.1 to retain $C\ge .9g$. At λ=1 the [radial bound](cost.log) instead requires at least $6.49\times10^7$ here and $5.61\times10^{14}$ at .0125. **No overlap** with the leading coupling match for that local power requirement. This excludes neither a small-weight isolated pole nor a different completion. One can quantify how badly the leading approximation would have to miss. Define the finite-N electric stiffness per replica by the inverse Coulomb coefficient divided by N, in the convention $4\pi\alpha$. To retain even the disk requirement at $\alpha=1/32$, this stiffness divided by $\beta_0+k_\gamma$ must be below .0164 at m=.1 and below $3\times10^{-7}$ at .0125 for any nonnegative bare weight. This conditional comparison presupposes a Coulomb phase. These reductions cannot be described as small relative perturbations.

At finite N the determinant saddle omits photon and neutral fluctuations, self-energy and vertex corrections and compact flux changes. A finite-N force calibration, dressed charge threshold and actual neutral spectral weight in the same state are necessary. No conclusion about their joint existence follows from the formal N labels.

## Continue the loop, including the contact

Set $q=(0,p,q_t,0)$ with x polarization and transverse coordinates y,t,z. Reflection in x closes the odd sector on exactly eight labels $K\subseteq\{y,t,z\}$ at fine momenta $q+2\pi K$ [as in LAW-0190](../../LAW-0190/induced/README.md). A fine link phase is half the coarse potential. Wilson contributes the diagonal $16\beta_0\sum_{j\ne x}\sin^2((q_j+2\pi K_j)/4)$. For amplitudes $a_K$ let $P_A=\sum_K(-1)^{|K\cap A|}a_K$. The parity bits A still at face centers at the x step carry minus signs. A face with spectators s has weight $w_s=3\,2^{|s|}/81$. Counting shortest path permutations gives probability $r_{sA}=|A|!(|s|-|A|)!/(1+|s|)!$ for precisely A after x. Use $X_j=\cos(k_j/2)$, $Y_j=\cos((k_j+q_j)/2)$ and subscript sets for products. Thus the single insertion uses

$$
 F_s(X,Y)=\sum_{A\subseteq s} r_{sA}P_A X_A Y_{s\setminus A}.
$$

Differentiating the two legs of the center norm, with contact symmetrized by momentum inversion under the integral, gives

$$
 V=\frac{\sin k_x}{4}\sum_s w_s[F_s(X,Y)Y_s+F_s(Y,X)X_s],
$$
$$
 W=\tfrac12\sum_s w_s\left[\cos^2(k_x/2)X_s^2\sum_A r_{sA}P_A^2-\sin^2(k_x/2)F_s(X,Y)^2\right].
$$

Integrate $2(GW-GG'V^2)$ with normalized Brillouin measure. Prime means shifted momentum. First integrate internal time at **real** external frequency. Define $B=\prod_{j\ne t}[(2+\cos k_j)/3]$, $E=2\operatorname{asinh}\sqrt{[m^2+1.5(1-B)]/B}$, $C=\cosh E$, $d=2/B$, $a=e^{-E}$, $G=d/(C-\cos k_t)$, $R=d/\sinh E$. Write $u=\cos q_t$, $h=\cos(q_t/2)$, $X=X_t,Y=Y_t$. The time Fourier coefficients of G are $Ra^{|n|}$, giving

$$
 \int G(1,X^2,Y^2,XY)=R(1,(1+a)/2,(1+ua)/2,h(1+a)/2).
$$

Substitute $2hXY=X^2+Y^2+h^2-1$ in V. In basis $(1,G^{-1},G'^{-1})$ its Gram matrix weighted by $GG'$ is

$$
 \begin{pmatrix}
 D&R'&R\\
 R'&R'(C-ua')/d&1\\
 R&1&R(C'-ua)/d'
 \end{pmatrix},\qquad
 D=\frac{RR'\sinh(E+E')}{\cosh(E+E')-u}.
$$

Only now set $u=\cosh\omega$. This avoids spurious individual-line contour crossings. The first two-body cut exceeds $1.06p$ on every tested row.

## Why a second transverse pole cannot hide below the test endpoint

Here is a useful monotonicity test for this saddle. Divide the amplitudes $P_A$ with $t\in A$ by h before forming the quadratic form. Call these coordinates T and the others U. The resulting congruence preserves inertia at real $u\ge1$. The transformed inverse has form

$$
 M(u)=A_0-uL+\frac{J}{1+u}-\int \frac{v v^T}{D_0-u}\,d\mu,
 \qquad D_0=\cosh(E+E').
$$

The measure is positive. L is supported and strictly positive on U, J on T. To see the decomposition, the U vertex uses only $1,X^2,Y^2$ so its exchange moment is affine plus a pole by the Gram formula. T uses $XY/h$. Its square is $X^2Y^2/h^2$ and the numerator integrates against $GG'$ to a constant plus a pole. For U–T the apparent pole at −1 cancels because $X^2+Y^2+h^2-1$ vanishes pointwise at $q_t=\pi$. The mixed moment has at most a constant polynomial part. At $u=D_0$ only the first Gram entry is singular. Taking the continued vertex at $G^{-1}=G'^{-1}=0$ gives the outer product with weight $2RR'\sinh(E+E')$. Contact terms have the same polynomial degrees and no such pole. Wilson has constant unmixed entries and mixed entries proportional to h before rescaling. Thus J equals twice the **unscaled** TT block at $q_t=\pi$, positive by the Euclidean closed-walk plaquette bound of LAW-0190. The TT block of $A_0$ vanishes.

For $s\ni t$ put $b=s\setminus\{t\}$ and $f_s=\sum_{A\subseteq b} r_{sA}P_A X_A Y_{b\setminus A}$. The term in L from the contact is proportional to $\sum w_s f_s^2$. Only $X^4$ and $Y^4$ in the exchange square can generate a linear polynomial. Their integrated slopes are $-dR'a'/4$ and $-d'Ra/4$, respectively. Interchange the lines under $k\mapsto-k-q$. The U form of L is then the spatial integral of

$$
 \frac{2\sin^2(k_x/2)Ra}{4}\left[
 \sum_{s\ni t} w_s f_s^2-
 \frac{\cos^2(k_x/2)}{B'}\left(\sum_{s\ni t}w_s f_s Y_b\right)^2\right].
$$

By Cauchy the subtracted fraction is at most $\cos^2(k_x/2)\sum_{s\ni t}w_sY_b^2/B'=2\cos^2(k_x/2)/(1+2\cos^2(k_x/2))\le2/3$. The map to the four $f_s$ is triangular with nonzero diagonal almost everywhere. This proves strict positivity.

Consequently the transformed matrix decreases strictly below the cut for $u\ge1$. At nonreal u its imaginary part has sign opposite to $\Im u$, excluding a null vector. For $u<-1$ the TT block is negative, and UU stays positive by its monotonicity and Euclidean positivity at 1 for nonzero p. The mixed block cannot introduce a zero there by Schur elimination. At $-1\le u\le1$ use the original Euclidean form. This argument covers the leading transverse axial continuation on its physical sheet only.

At $\omega=1.06p$ the original seven optical coordinates have minimum eigenvalue at least .05812 in the scan, and the smooth Schur complement is negative. The endpoint thus has exactly one negative direction. Together with monotonicity and positivity at zero frequency this counts exactly one crossing up to that endpoint, conditional on the numerical endpoint signs. Its inverse slope in $\omega^2$ is negative since derivatives of the congruence drop out on a null vector. This does not count poles between the endpoint and cut.

## Checks and replay

Run `bash replay.sh` with Python, NumPy, SciPy, z3-solver, g++17 and Lean 4.19 on PATH. [Input hashes](inputs.sha256) cover snapshots of LAW-0190 dispersion and cost plus its induced cell, acoustic files and jet log. The [real tests](verify.py) enumerate permutations separately, compare three eight-mask probes to coordinate log determinants to within $10^{-7}$, and four probes to a direct $5^3\times256$ temporal mesh within $10^{-10}$. Removing contact gives a negative acoustic diagonal. The zero-momentum check retains it. Three additional symmetrized nodes reconstruct the rational decomposition, test the block supports and pole sign, and recover L from the closed formula within 5×10⁻¹⁵.

[Quadrature](hessian.cpp) uses signed momentum centered at $-p/2$ along y with cubic Gauss maps on all three axes. [Scan](scan.py) brackets each root again by **direct** integration at interpolated speed ±.000001. The n=40 to 54 change is at most $3.12\times10^{-7}$ in speed. Rounding and truncation errors lack certified enclosures. Nresidue is minus the reciprocal of the per-replica smooth Schur derivative in $\omega^2$, estimated by differencing the local interpolant. The comparison quartic uses LAW-0190's raw jet with a separate quadratic mixing estimate from steps .003 and .006. The largest discrepancy in speed is .00002168. Zero N and invAlpha entries mark controls. Tilted speeds use four-point interpolation in [1.03,1.06] and direct endpoint signs, only for the matched rows. The resulting range 1.03751–1.04827 fails the common-speed gate.

[Lean](Transverse.lean) checks cleared integer algebra and signs, and [Z3](transcheck.py) checks corresponding real inequalities and obstruction examples. The contour integral, matrix proof, numerical inequalities and underlying physical hypotheses remain outside those formal checks.

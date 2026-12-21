# Independent review of the diamond bound and its moving markers

[Plan](checkplan.md) · [Independent evaluator](check.py) · [Output](check.log) · [Claim reviewed](../LAW-0374/diamond.md)

I knew the earlier formulas and reported values. I derived the transfer check without the earlier code and checked the difference in shear profiles afterward. The geometric inequality survives. Substituting raw clock ticks or unlike freely moving markers can give the wrong sign. The tests assume access to marked interval volumes, treat the apparatus as test matter and use no laboratory data.

## Volume and a stronger inequality

Retain the plane metric $-2du\,dv+dX^2-X^TA(u)X\,du^2$. Write $D=Δu>0$ and $T_g^2=2DΔv$ for tips on the axis. Normalize $t=(u-u_0)/D$, $P=D^2 A$, $K=(\partial_t φ/M)^2/2$. In this section a prime denotes differentiation in t. The curvature component $R_{uu}=\tfrac12 Δ_X(X^TAX)=\operatorname{tr}A$. The scalar's null stress has no half factor because its kinetic trace vanishes. Thus $\operatorname{tr}P\ge 2K$ in the presence of extra nonnegative null stress. The two transverse dimensions supply the factor of two in the comparison below.

Require a strictly positive transverse Dirichlet form and the complete interval in a causally convex region. The geodesic duration is maximal by positivity and Cauchy–Schwarz on the proper-time integral. For $X=T_g x$, the minimum v cost through a specified transverse point is $Δv\,x^TH(t)x$, with H the broken Dirichlet minimum of $\int(|x'|^2-x^TPx)dt$ for zero outer values. The remaining thickness integrates over the two-dimensional ellipse to $πΔv/(2\sqrt{\det H})$ in x coordinates. Multiplying by $DT_g^2$ gives
$$F=24V/(πT_g^4)=6\int_0^1(\det H)^{-1/2}dt.$$
A finite transverse patch must contain both the predicted lens and connecting curves, with no alternate causal paths outside. The curvature condition on the axis alone cannot certify this. Near a conjugate pair large transverse excursions can be cheap. A missing part of the diamond may destroy a lower volume bound.

For any scalar trial function y with zero boundary and $y(t)=1$, test the two coordinate histories $ye_i$. Averaging gives
$$
 \tfrac12\operatorname{tr}H(t)\le\int_0^1(y'^2-Ky^2)ds.
$$
The scalar form is positive since it dominates the average of two positive forms. Minimizing in y on the right gives precisely the isotropic one-component cost. Since $\sqrt{\det H}\le\operatorname{tr}H/2$, this proves $F(P)\ge F(K\mathbf1)$ even if the shear rotates.

Alternatively take $y(s)=g(s,t)/v$ with $g=\min(s,t)[1-\max(s,t)]$, $v=t(1-t)$ and $k(t)=\int K(s)g(s,t)^2 ds$. The upper bound is $(v-k)/v^2>0$. With probability measure $6v\,dt$, Jensen gives
$$
 F\ge\int_0^1 \frac{6v\,dt}{1-k/v}\ge\frac1{1-L},\qquad
 L=6\int_0^1 k(t)dt=\int_0^1[t(1-t)]^2(φ'/M)^2dt<1.
$$
Here $\int g(s,t)^2dt=s^2(1-s)^2/3$. Consequently a colocated clock ratio with log $c_r$ and $|dc_r/dσ|\le S$, $σ=dφ/M$, obeys between affine fractions a and b
$$
 |Δc_r|^2\le S^2d^2\left(1-\frac1F\right)\int_a^b\frac{dt}{[t(1-t)]^2}.
$$
Weighted Cauchy–Schwarz proves the last step. On the central half the integral is $16/3+4\log 3$ as reported. The refinement replaces $F-1$ with $1-1/F$. It cannot protect an end-to-end reading because the integral then diverges.

**Independent check.** Let the axes of the eigenvalues $.36\pm4$ rotate continuously by angle $πt$. In the rotating frame the equation becomes $Y''+2JY'+(P_0-π^2\mathbf1)Y=0$ with $J$ the rotation generator times π and $P_0$ the diagonal eigenvalue matrix. The upper right block of the first-order transfer maps initial slope to final position. Denote its determinant over length s by $b(s)$. Endpoint rotations have determinant one. To see why $\det H=b(1)/[b(t)b(1-t)]$, start with unit initial slope matrix, evolve to t, insert the slope jump that makes the right endpoint zero, and evolve on. That jump is minus H times the intermediate position matrix by the boundary term in the form. Hence the unbroken full slope-to-position matrix equals the right block times H times the left block. No simultaneous diagonalization enters.

At both 32 and 64 Gauss nodes F is 1.05967685 with shear and 1.02485360 without shear, above the Jensen bound 1.02459016. The test is numerical. This profile differs from the stepped rotations of 0374. For background see [small causal diamonds](https://arxiv.org/abs/hep-th/0703098), [plane-wave optics and Jacobi maps](https://arxiv.org/abs/1502.03658) and [conjugate points](https://arxiv.org/abs/1202.0540).

## Material motion changes the time reading

Use the test action $-\int m(u)dτ$ with positive scalar-dependent inertial mass. Now use primes for u derivatives. The v symmetry fixes $p=m\,du/dτ>0$. Put $λ=m/p$. The transverse Euler equation is $X''+AX=0$ since p is constant. On the axis $v'=λ^2/2$. There is longitudinal acceleration even for an initially stationary marker. These assumptions exclude binding forces between markers, applied thrust and readout recoil. Scalar charges of actual materials require separate calculation, as in [Damour and Donoghue](https://arxiv.org/abs/1007.2792).

The device accumulates $T_D=D\langle λ\rangle$ while $T_g^2=D^2\langle λ^2\rangle$, with averages uniform in u. Therefore $F_D=24V/(πT_D^4)=F R^2$ with $R=\langle λ^2\rangle/\langle λ\rangle^2\ge1$. Normalizing by true device proper duration preserves the lower bound for the same affine tags. The previous subdivision reader converges to device duration in the smooth noiseless limit of short intervals, provided each short interval has the required geometry. No finite-sampling precision follows.

**Unknown affine quartiles.** Suppose a reliable bound $F_D\le1+ε$ holds and inner tags use actual device proper-time quartiles. Then $\mathrm{Var}(λ/\langle λ\rangle)=R-1\le U=\sqrt{1+ε}-1$. For either outer quarter with fractional u length a, the covariance of its indicator with normalized λ equals $1/4-a$. Consequently
$$
 |1/4-a|\le\sqrt{a(1-a)U},\quad
 a\ge a_* =\frac{1/2+U-\sqrt{U^2+3U/4}}{2(1+U)} .
$$
Use the enlarged integration interval $[a_*,1-a_*]$ and $1-1/F\le ε/(1+ε)$ in the clock bound. For $ε=10^{-6}$ one has $a_*=.24969394$ and the integral is 9.745208. This conservative amplitude limit is 1.000895 times the original ideal-affine bound using $F-1\le ε$.

**Counterexample with a drifting tick.** Let $φ/M=\sqrt2 xt$ on the pulse, $d=10^{-6}$ and $λ=f/f_0=\exp(σ)$. Measured ticks in initial units give $T_{tick}=\int(f/f_0)dτ=D\langle λ^2\rangle$. Thus $F_{tick}=F/\langle λ^2\rangle^2$. At $x=10^{-5}$ the analytical $F=3(1-x\cot x)/x^2$ has excess $6.667\times10^{-12}$ while the apparent excess is $-2.162\times10^{-11}$. The clock perturbation starts at order dx and focusing at order $x^2$. Arb at 224 bits checks the sign. At $x=.6$ the effect is much smaller than the focusing signal. This attack concerns using one varying oscillator as an uncorrected duration standard. It does not invalidate the geometric count test.

**Repair.** If a dense, independently calibrated local contrast history identifies both $r_m=m/m_0$ and $r_f=f/f_0$, write $dθ=r_f dτ$. Then the affine fraction is the normalized cumulative integral of $dθ/(r_f r_m)$ and
$$
 T_g^2=\left(\int\frac{dθ}{r_f r_m}\right)
        \left(\int\frac{r_m}{r_f}dθ\right).
$$
The unknown p cancels. This needs known response functions and a common carrier. Two independently falling clocks need not remain colocated. Five tags alone cannot recover arbitrary profiles. An unknown common clock dependence can still defeat the repair.

## Reciprocal length test

For the isotropic profile take Rosen transverse coordinate y with $X=By$, $B''=-KB$ in unit pulse duration and $B(0)=1,B'(0)=0$. Use $v=V_R+BB'|y|^2/2$. Initially parallel markers stay at fixed y but have $V_{Ri}'=λ_i^2/2$. During a flat coasting interval of u length a, B is linear. At two common null-front labels, the squared geodesic duration from marker i to j is
$$
 Q_{ij}=2a[V_{Rj}(u_1)-V_{Ri}(u_0)]-B_0 B_1|y_j-y_i|^2 .
$$
The evaluator transforms both endpoints to inertial coordinates first. With both auto intervals and both crossing directions,
$$
 \frac{Q_{AA}+Q_{BB}-Q_{AB}-Q_{BA}}2=B_0B_1\ell^2 .
$$
All longitudinal offsets cancel. Flat-interval expected counts give $Q_{ij}$ up to a common factor via the square root. A ratio of widths needs stable sampling and common front labels but no externally calibrated front spacing. One must supply these marks, ensure all four intervals are timelike, and control selection and density. The answer is a two-endpoint width. It does not give a simultaneous rest length of an extended material body.

For the .6 pulse with mass slopes 1 and 2/9, initial $λ_i=1$, separation .0003 and coasting interval [1,1.1], $Q_{AA}-Q_{AB}=1.380\times10^{-7}$ but $Q_{BB}-Q_{BA}=-2.041\times10^{-8}$. All intervals are timelike. The reciprocal square $5.87895934\times10^{-8}$ agrees with the geometric value. To guarantee 1% relative precision on that square, a sufficient maximum relative error on each Q is $0.02 B_0 B_1\ell^2/\sum Q_{ij}=2.94\times10^{-8}$. This severe cancellation cost survives the exact correction. The result does not establish a practical matter detector or exclude a fundamental metric with the same records.

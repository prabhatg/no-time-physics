# A hard spectral cutoff and its positive inverse

[Pre-score choices](pencil-plan.md) · [Standalone calculation](pencil.py) · [Results](pencil.log)

This independent construction receives the scalar cuts and the LAW-0334 filter definition. It uses compact support 4 ≤ s ≤ 64 and a freely specified local Einstein coefficient. It does **not** compute the proper-time determinant or transfer its finite local terms. Units set m=1. A spacelike momentum has x=q²>0.

## Which local coefficients work?

Let u=1−6ξ and β²=1−4/s. Use the positive densities

$$
ρ_2=\frac{s^2β^5}{1920π^2},\quad
ρ_0=\frac{β(us+2)^2}{192π^2},\quad
ρ_J=\frac{sβ^3}{48π^2}.
$$

Write $F_i(x)=\int ρ_i(s)/[s^2(s+x)]\,ds$ and $A_i=\int ρ_i(s)/s^2\,ds$. Assume a flat stationary background and take $K_2=x(c-xF_2)$ and $K_0=-x(2c+xF_0)$. These signs encode the subtracted connected stress response. The linear terms are locked by locality of the transverse quadratic action. In four dimensions $x(aP_2+bP_0)$ has a term $(2a+b)q_μq_νq_ρq_σ/(3x)$. Independent positive slopes would violate analyticity at zero. The ratio fixes no absolute c.

For positive quadrature weights let S be diagonal in s and let $v_j^2$ be the jth weight in $ρ_i ds/s^2$. With k=c in the tensor channel and k=−2c in the trace channel, the rank-one inverse identity gives

$$
D_i=1/K_i=\frac1{kx}+\frac{1}{k^2}v^T[S+x(I-vv^T/k)]^{-1}v .
$$

For c>A₂ the two kinetic matrices are positive definite. Their generalized eigenvectors normalized in that metric give positive squared masses and squared coupling residues. The negative massless trace term is part of the Einstein projector combination. There is no separately propagating negative-residue trace particle in this decomposition. This argument concerns linear exchange between conserved sources only.

At c=A₂ the tensor kinetic matrix acquires a zero eigenvalue. The high-x inverse tends to the contact $1/\int ρ_2(s)ds/s$ (12.48263 here). Below threshold, $xF_2$ grows strictly from zero to A₂. For 0<c<A₂ there is exactly one spacelike pole. At c=A₂/2 it is at x=35.92378. A low-momentum check alone misses it.

## Applying the previous filter

Take u=1 and c=1.5A₂=.00305638043. The massless residue a=1/(2c)=163.5922 drops to 81.7961 if the local coefficient doubles with the cuts fixed. Use $G=x(2D_2+D_0)/3$ and $H=xD_2/2$. Then $4H-3G=1/(2c+xF_0)$ and $H=1/[2(c-xF_2)]$. They bracket a in the healthy region. The six-point extrapolation E to zero maps $x/(x+b)$ to the product over sample momenta of those six factors, giving a second independent evaluation from the generalized poles. We divide all inputs by the known a to test the dimensionless coverage of this synthetic model. Applying the same normalization to a measurement would require independent calibration.

|c/A₂|Six x values starting at the maximum and halving|Interval in a units at ±.00001 per normalized input|
|---|---|---|
|1.5|1 through 1/32|[.99945708, 1.00007756]|
|1.5|32 through 1|[.97640992, 1.00010512]|
|.5|1 through 1/32|[.99945477, 1.00007756]|

The last row is an apparent pass outside the theorem's assumptions. One spacelike pole invalidates global positivity. The sample error margin is adversarial, with no random noise injected.

## Photon transfer and a trace rival

For $P(x)=\int ρ_J(s)/[s(s+x)]\,ds$, partial fractions give $40xF_2=(x+4)P(x)-4P(0)$. Write $W_1=(P(-4)-P(x))/(x+4)$, $W_0=P(x)+4W_1$, $W_2=[W_1-(P(0)-P(x))/x]/4$. Then $4F_0=u^2W_0+4uW_1+4W_2$. The threshold reading P(−4) is finite and is extra information beyond a sparse spacelike photon calibration. These identities require a shared regulator. A common Einstein contact cancels from $1/(4H-3G)-1/H=x(F_0+2F_2)$.

Define h(x) as the mean of 2/s with weights β ds/(s+x). Reflect u to −u−2h(1). This leaves F₀(1) unchanged. As x increases, the normalized weights shift to larger s and h decreases strictly. At fixed c the reflected ξ=.37773824 shares every photon and shear signature with ξ=0 but raises F₀(32) by 12.988%. This is a change in the dispersive trace coefficient, not the same percentage change in the full response.

Permit an extra local term by replacing F₀ with F₀+d. Reflect instead with weights β ds/[(s+1)(s+32)] and choose d to restore the first point. This preserves both trace readings. At ξ=.38592886 and d=−.00012332216 the held-out coefficient at x=8 rises by 3.230%. The added term also creates a spacelike trace pole at x=369.17. Such a rival could be retained only in a limited effective window or with further physics.

## Replay and limits

Run python -B pencil.py and compare stdout to pencil.log. The program uses NumPy and SciPy, Gauss–Legendre quadrature in β and one BLAS thread. The inverse and photon reconstructions agree within 1e−9 relative across 14 spacelike points. The original 48-to-96-node all-column convergence test **failed on 2 of 34 entries**. The smallest tensor squared mass moved from 4.00000142 to 4.00000009, and the largest scalar squared mass moved from 62.09060 to 63.55543. These discretized edges approach the support boundaries. All other columns satisfy 1e−8 relative or absolute tolerance. An additional post-score secular root check reproduces the isolated scalar squared mass 2.90745 and isolated tensor squared mass 125.958. The latter lies beyond the imposed matter band. Neither is an observed particle. This is numerical convergence evidence for a regulated model, not a continuum error certificate.

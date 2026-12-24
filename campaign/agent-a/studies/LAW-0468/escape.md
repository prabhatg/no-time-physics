# From charge to a lifetime

## The dynamics and their units

Use the global, canonical LAW-0467 fields in flat 3+1 dimensions. Denote the two real components of the charged field by a complex amplitude $f e^{i\theta}$ and the neutral field by $s$. In units of $v$ for fields and $1/\mu$ for time and length, the action in units of $\hbar$ is

$$
\rho^2\int d^4x\left[\frac{(\partial f)^2+f^2(\partial\theta)^2+(\partial s)^2}{2}-V\right],
\quad V=\frac{f^2}{2}\left[1+\frac{(1-f^2)^2}{2}\right]+\frac{1-f^2}{2}s^2+\frac{s^4}{12},\qquad \rho=v/\mu .
$$

Time derivatives have positive sign. Speed and action units are supplied. Define $q=Q_{\rm phys}/\rho^2$ using the magnitude of charge, $I=\int f^2 d^3x$ and $\omega=q/I$. Minimizing kinetic energy over the velocities at fixed q gives uniform rotation. Static masses in units $v^2/\mu$ follow from

$$
E_q=\int d^3x\,[ (|\nabla f|^2+|\nabla s|^2)/2+V]+q^2/(2I).
$$

A has $s=0$. B has nonzero s, either sign. C is the candidate saddle. The q derivative on a smooth stationary branch is $\omega$. Local damping of all three field velocities without compensation would remove charge. Keeping $\omega$ fixed while comparing profiles would change the ensemble.

## Connecting the minima

[states.py](states.py) solves the radial equations in $u=rf,z=rs$ by Newton iteration including the charge constraint. Seeds A and B use the previous boundary-value solvers. C uses a localized neutral seed. The amplitude Hessian is $-\nabla^2+V''-\mathrm{diag}(\omega^2,0)$ with a radial charged correction $4\omega^2 |f\rangle\langle f|/I$. The phase gradient cost is nonnegative. [Stationary results](stationary.log) include the 1,277.456 control with positive lowest neutral eigenvalue 0.14257.

|q|Continuous A and B energies|C above A and B at step 0.05|Lowest radial Hessian eigenvalues A, C, B at step 0.1|
|---:|---:|---:|---:|
|2,153.8051|2312.26163 and 2312.26163|4.43855 and 4.44250|0.08529, −0.07354, 0.11146|
|3,000|3195.92298 and 3167.46686|2.38347 and 30.84601|0.05927, −0.08201, 0.19557|
|10,000|10425.34568 and 9963.03043|0.09481 and 462.42880|0.00758, −0.01505, 0.29395|

At the crossing the finite grid splits the energies. Halving the step from 0.1 to 0.05 quarters the splitting. The two-step quadratic extrapolation gives 4.4393 for both barriers. Increasing the outer radius from 32 to 35 changes the tabulated barriers by less than $10^{-7}$ at fixed fine spacing.

At step 0.1, straight segments C to A and C to B work at the first two charges. At 10,000 the direct route from C to B exceeds C. Following the unstable direction and minimizing by L-BFGS finds a [curved route](path.log) to B. On each segment the sign of $E-E_C$ is the sign of a polynomial of degree at most eight after multiplying by $I/I_C$. We checked endpoints and real extrema using interpolated polynomials to numerical tolerance. These are upper paths, without a matching global lower bound.

For monotone stationary solutions the translation mode $t=(-f',-s')$ solves the local $\ell=1$ problem. For positive components write perturbations as $t_i b_i$. Integration by parts gives the quadratic form up to angular normalization

$$
\int r^2 dr \left[\sum_i t_i^2 |b_i'|^2 + 2fs t_1 t_2 (b_1-b_2)^2\right].
$$

On A use the one-component argument and the separate neutral spectrum. Higher angular modes add a positive centrifugal term. On the tested grid the translation eigenvalues are small positive offsets and the second radial eigenvalue of C is positive. Independently, simultaneous symmetric decreasing rearrangement of $|f|,|s|$ preserves I and pure potential terms, lowers the gradient costs by [Pólya–Szegő](https://arxiv.org/abs/2206.09833) and increases the overlap $\int f^2s^2$ by Hardy–Littlewood. For radial decreasing endpoints and paths continuous in the corresponding Lebesgue norms this favors radial static paths. Neither argument excludes a different radial saddle or a dynamical route with smaller action.

## A soft vibration predicts the barrier

Let $\psi$ be the unit-normalized lowest mode of $-\nabla^2+1-f_A^2$ with eigenvalue $\lambda=\Omega^2$. Set $s=a\psi+\cdots$, $f=f_A+\delta f$, $J=f_A\psi^2$, and use the fixed-charge charged block H above. The correction is $\delta f=a^2 H^{-1}J$ to leading order. The attraction contributes $-a^2(J,\delta f)$, so

$$
E-E_A=\frac{\lambda a^2}2-ba^4+O(a^6),\qquad
b=\frac12(J,H^{-1}J)-\int\psi^4/12 .
$$

Near 14,624.44 the frozen coefficient of $a^4$ is positive $1.735\times10^{-5}$ while relaxation gives **negative** $-2.664\times10^{-5}$. Assuming the other modes remain gapped apart from symmetries, the leading kinetic term is canonical. The saddle is at $a^2=\lambda/(4b)$. The Euclidean return solution is $a=\Omega\,\mathrm{sech}(\Omega\tau)/\sqrt{2b}$. Integration of its squared derivative gives

$$
\Delta E\simeq\Omega^4/(16b),\qquad B_0\simeq\Omega^3/(3b),\qquad
3\Omega B_0/(16\Delta E)\longrightarrow1 .
$$

This last ratio eliminates the unknown quartic coefficient. It is a test of a soft quartic mode, also possible in other systems. [stationary.py](stationary.py) predicts each coefficient without fitting the corresponding barrier. The nonlinear barrier divided by this prediction goes from 1.098 at 3,000 through 0.9883 at 10,000 to 0.9996 at 14,500. At 3,000 the one-coordinate action is only 47.57, far below the full candidate. It cannot replace the charge current calculation.

## Tunneling at fixed charge

Following the fixed-charge principle of [Levkov, Nugaev and Popescu](https://arxiv.org/abs/1711.05279), continue the phase to an imaginary value with real coordinate $\eta$. Here the exit is toward a different interior. On $0\le\tau\le T$ use

$$
{\cal F}=4\pi\int d\tau\,dr\,\left[\frac{|\partial u|^2+|\partial z|^2-u^2|\partial\eta|^2}{2}+r^2 V(u/r,z/r)\right]
+4\pi\int dr\, \omega_A u_A^2\,\eta(T,r).
$$

Here $\partial$ covers Euclidean time and radius. Impose $\eta(0)=0$, even amplitudes at zero, A amplitudes at T, regular center and vanishing amplitudes at the outer wall. The boundary term fixes the terminal current. Maximize in $\eta$ to impose $\partial\cdot(u^2\partial\eta)=0$. Holding only global rotation while the profile changes would miss radial charge flow. Subtract A with $\eta=\omega_A\tau$ and double the difference to obtain $B_0$. The suppression exponent is $\rho^2 B_0$.

[bounce.py](bounce.py) uses trapezoidal endpoint weights and link averages of squared amplitude. Newton solves the coupled equations with a scaled residual below $2\times10^{-9}$ and relative integrated flux error below $10^{-7}$. The seed follows the stationary saddle with a sech envelope. At coarse resolution narrowing it to 90% or broadening it to 125% finds the same action. These are related seeds. The search does not exhaust geometries.

|q|0.40 step, 48 time links|0.25, 80|0.20, 96|0.16, 125|
|---:|---:|---:|---:|---:|
|3,000|81.815|82.243|82.353|82.414|
|10,000|6.799|6.777|6.773|6.770|

[Raw logs](bounce.log) give box sizes 28–32 and $T\Omega$ of 9 or 10. On the first two meshes a time-slab LDL decomposition counts negative eigenvalues, subtracting the strictly negative phase block after removing the constant phase. Amplitude-even and amplitude-odd sectors use opposite phase parity. For both charges there is one negative radial even direction and zero in the other sectors tested through $\ell=3$. The mesh lifts translation modes. This finite-box index provides evidence for a decay saddle, without a continuum index theorem or a determinant.

[Real-time exit test](roll.log) reconstructs the first link charge at the turning slice, with zero radial amplitude velocities. At step 0.2 the energy mismatches from A are +0.000151 and −0.000037, both below 0.05% of the respective static barriers. With zero drag, the neutral readouts rise from 216 and 52 to peaks 1,197 and 6,000. Damping takes them near B. The isolated box still oscillates. It cannot establish irreversible relaxation at infinity.

## What lifetime follows?

Use the [semiclassical rate framework](https://doi.org/10.1103/PhysRevD.16.1762) for a single isolated object with an accessible continuum. For this candidate alone take

$$
\Gamma=\kappa(\mu/\hbar)e^{-\rho^2B_0},\qquad
P(\text{no switch by }t\mid A,q,\text{cold})=\exp(-\Gamma t).
$$

The dimensionless prefactor is uncomputed. At $\mu=0.391486$ GeV and $v=19.0093$ GeV from the prior illustration, $\rho=48.56$. One expected event per 13.8 Gyr corresponds to $X=\rho^2B_0=95.36+\ln\kappa$. This threshold gives 37% survival. For 99% add 4.60. Rates below are logarithmic diagnostics at $\kappa=1$, without a claim of that precision.

|q|Finest candidate X|log10 mean years|Minimum $\rho$ for one mean age|Constant bath threshold in GeV|
|---:|---:|---:|---:|---:|
|3,000|194,312|84,357|1.08|23.07|
|10,000|15,962|6,901|3.75|0.918|
|14,400|122|21.72|42.92|0.00149|
|14,500|50.6|−9.28|66.63|0.000464|

[edge.log](edge.log) includes exploratory points near the endpoint. From step 0.25 to 0.10 X moves from 133 to 122 and from 59 to 51. The latter stays short even for $\kappa=10^{-12}$. The former can fail for $\kappa=10^{12}$. At small $\rho$ semiclassical control itself is questionable. [Z3](solver.py) checks explicit sensitivity intervals, without treating mesh agreement as certified bounds. The fixed-q scale comparison changes the physical charge count. For fixed physical charge recompute q as well.

The last column sets $(v^2/\mu)\Delta E/T=95.36$ under the same attempt frequency and a constant bath for an entire age. This is a sensitivity diagnostic, not a transition temperature. A realistic calculation needs $\int dt\,(\Gamma_{\rm quantum}+\Gamma_{\rm thermal}+\Gamma_{\rm collisions}+\cdots)$, temperature-dependent profiles, a noise spectrum, a charge distribution and possible competing decays. The writer below uses deterministic friction without thermal noise. No actual relic lifetime has been inferred.

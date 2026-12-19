# When can one order measure the ensemble response?

The analytical results here concern the scalar benchmark in 1+1, without random color links. Assume a homogeneous Poisson process, m positive, forced endpoints and the retarded prescription. The density and the experimental windows are supplied.

## The second moment has a growing mode

Write $G=\theta_\mathrm{future}J_0(m\tau)/2$, $H=G^2$ pointwise, $\eta=dN/\rho-dt\,dx$, $\alpha=m^4/\rho$. The order resolvent uses strict precedence. Subtract the mean propagation operator and apply its continuum inverse to get $K=G-m^2 G*(\eta K)$. Equivalently expand into strictly ordered compensated integrals with n insertions, each term a product of $n+1$ G factors times $(-m^2)^n$. This manipulation can first be done on a finite diamond. The absolute chain bound by $(1+m^2/(2\rho))^N$ has all moments, and the deterministic Volterra series converges on compact diamonds. Strict precedence makes the integrand predictable in any chosen inertial time. The Poisson isometry gives
$$
Q=\mathbb E K^2=H+\alpha H*Q.
$$
Here star denotes spacetime convolution. In Laplace-time, Fourier-space variables $z=s^2+k^2$, average $J_0(2m\tau\sin\theta)$ over uniform $0\le\theta\le\pi/2$ to obtain $J_0(m\tau)^2$. Integrating the corresponding propagators gives
$$
\widehat H=\frac1{2\sqrt{z(z+4m^2)}},\qquad
\widehat Q=\frac1{2\sqrt{z(z+4m^2)}-\alpha}.
$$
The root is positive on the positive real axis and behaves as z at infinity. Use the convergent transform first at large s. There is one pole at
$\lambda^2=\sqrt{4m^4+\alpha^2/4}-2m^2$
with residue $p=\alpha/[4(\lambda^2+2m^2)]$. The other root after squaring is spurious since the branch is negative left of the cut. Across $z=-r$, $0<r<4m^2$, put $D=r(4m^2-r)$. The negative upper imaginary part divided by $\pi$ is $\mu_\alpha(r)=2\sqrt D/[\pi(\alpha^2+4D)]$. Closing the contour (decay as $1/z$, integrable endpoints) and inverting gives
$$
Q=\tfrac12[pI_0(\lambda\tau)+\int\mu_\alpha(r)J_0(\sqrt r\tau)\,dr].
$$
The lost cut density $\mu_0-\mu_\alpha$ is positive with integral p by the coefficient at infinity. Thus
$$
\tfrac p2(I_0-1)\le\operatorname{Var} K\le\tfrac p2(I_0+1).
$$
This is sampling instability of a retarded estimator, not a tachyon in its mean. For $n=\rho/m^2\to\infty$, $\lambda/m\sim1/(4n)$ and $p\sim1/(8n)$. At $m\tau=4n(\log n+\frac12\log\log n+d)$ the variance tends to $e^d/(16\sqrt{2\pi})$ by the large-argument asymptotic of $I_0$. Fixed-time convergence and arbitrarily long operation at fixed density are different limits.

**Checks.** Lean verifies the pole inequality and safe rate algebra. In m=1 units, expand $(\sqrt{1+4t}+\alpha t/2)/(1+4t-\alpha^2t^2/4)$ at $t=1/z$. Divide coefficient j by $4\cdot4^j(j!)^2$ and multiply by $\tau^{2j}$ for the inverse. For $\alpha\le4$, $|r_j|\le2\cdot6^j$ by the two-term recurrence (previous terms cost at most $4/6+4/36$ of the bound and the root coefficients at most $4^j$ for $j\ge2$). The omitted envelope after 250 terms decreases by more than half per step. Arb bounds all 20 variances. Independent cut quadrature agrees. The 4,096 trials per point include fourth moments. At density 1 and duration 32, variance 24.48672 versus sampled 24.81320. The sparse long-time samples have severe tails, so a small standardized error is weak evidence.

## A count control cannot replace the dynamics

Conditionally on N, each j-subset contributes with probability $1/j!$. Thus the conditional mean is $L_N(x)/2$, $x=m^2/(2\rho)$, an ordinary Laguerre polynomial. It retains the unconditional mean. The Poisson Poincaré inequality bounds its variance by $\mathbb E N$ times the mean squared forward difference. Use $L_{j+1}-L_j=-x L_j^1/(j+1)$. The adjacent oscillator matrix element of the unitary displacement $\exp(\sqrt x(a^\dagger-a))$ has magnitude $e^{-x/2}\sqrt{x/(j+1)}|L_j^1(x)|$ by normal ordering. Hence the variance is at most $xe^x(1-e^{-\mathbb E N})/4$. At the example above it samples at 0.000716. But on two interior points the normalized actual responses are $1-2x$ or $1-2x+x^2$, while projection gives their midpoint. Exact enumeration through seven points and Z3 check failure of the resolvent. Positive finite states $W=(i(K-K^\top))_+$ for both kernels pass the commutator and spacelike checks. Extending the host changes the original state's restricted block by 13.3–36.9% in relative Frobenius norm on 32 examples. Positivity supplies neither unique boundary conditions nor an observer.

## A finite source experiment

For unit strip $h=1_{t>0,|x|<L/2}$ write
$E=h-m^2G_0*(dN\,E/\rho)$ with $G_0=\theta_\mathrm{future}/2$.
The mean $D=h-m^2G*h$ multiplies the spatial Fourier profile by
$(k^2+m^2\cos(\omega t))/\omega^2$, $\omega^2=k^2+m^2$.
The same argument gives $E=D-m^2G*(\eta E)$ and
$S=\mathbb E E^2=D^2+\alpha H*S=D^2+\alpha Q*D^2$.
Plancherel gives $\|D\|_2^2\le L$ at each time. Subtract h and apply Cauchy with multiplier bounded by $2m^2/\omega^2$ to obtain $\|D\|_\infty\le1+\sqrt{mL}$.

For the event statistic $B_T=\sum h_iE_i/(\rho T)$ restricted to the window, separate $dN/\rho=dt\,dx+\eta$. Interchanging the finite integrals, the centered fluctuation is $T^{-1}\int D(T-t,x)E(t,x)\eta$. Consequently
$$
\operatorname{Var}B_T=(\rho T^2)^{-1}\int_0^T\!\!dt\int dx\,D(T-t,x)^2 S(t,x).
$$
At fixed density this diverges for large T. In the $Q*D^2$ term restrict to small initial and final interior boxes where D at short elapsed time stays near one. The timelike separation is $T-O(1)$, giving a lower bound proportional to $e^{\lambda T}T^{-5/2}$. At $T=n/m$ instead, $\alpha\widehat H(1/T,0)\le1/4$, so integrating S with exponential weight and removing it on the window gives $\int_0^T\int S\le4eLT/3$. Variance is bounded by $(4e/3)(1+\sqrt{mL})^2 L/(mn^2)$ and deterministic bias by $L/(mT)$ from the oscillating multiplier. The raised cosine cancels the leading endpoint term, with bias at most $Lm^2r^2/[Tm^3(m^2-r^2)]$ for $r=2\pi/T<m$ by integrating the cosine product.

For a continuous observer $A_s=s\int e^{-st}hE\,dt\,dx$, put $\Omega^2=m^2+s^2$, $\psi_s=(e^{-\Omega|x|}/(2\Omega))*_x h$ using the spatial strip. Its mean and variance are
$$
P_s=s^2L/\Omega^2+m^2(1-e^{-\Omega L})/\Omega^3,\qquad
\alpha s^2\int e^{-2st}\psi_s^2 S\,dt\,dx.
$$
The variance is finite exactly when $2s>\lambda$. For necessity, restrict to bounded x and the initial box as above, leaving an integral of $e^{(\lambda-2s)t}/\sqrt t$. For sufficiency use $\psi_s\le1/\Omega^2$ and integrate S at $2s$ to get $\alpha sL/[2\Omega^4(1-\alpha/(8s\Omega))]$. At $s=m/(4n)$ the bias is at most $L/(16n^2)$ by Fourier comparison to $P_0$ and variance at most $L/(4mn^2)$. The actual event readout has the same infinite mean but replaces the variance weight $\alpha\psi_s^2$ by $(h-m^2\psi_s)^2/\rho$ from direct event noise. Finite truncation costs at most $Le^{-sT}$ in mean. The adaptive rate at $T=n/m$ has a large tail, retained as a weak test. No stationary claim uses that window.

All 864 paired synthetic hosts and finite readouts are in lab.log. The direct matrix comparisons are on separate small orders. The 270 mean and difference diagnostics used the registered allowances. None flagged. The 90 paired differences had maximum absolute standardized value 2.876. These diagnostics share hosts and quantities. No independent-test significance is inferred.

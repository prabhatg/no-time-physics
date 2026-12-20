# What does a detector coupled through links measure?

[Forecast after #723](detector-plan.md) · [Independent evaluator](detector.py) · [All scores](detector.log). Replay with `python -B detector.py > detector.log`.

**The bare link rule does not supply the factor $1+s/6$.** A monopole detector samples two-point functions of a specified state. A causal source response, a link used to transport the field to an instrument and a transition probability have different dependence on the link matrix. The conclusions below distinguish them.

## One link as a causal transmission kernel

In flat four-dimensional spacetime put $c=\pi/24$ and $j=1/(2\pi\sqrt6)$. For inserted timelike endpoints at proper separation τ the interval is empty with probability $e^{-c\rho\tau^4}$. The mean one-link Green kernel is therefore $j\sqrt\rho\,e^{-c\rho\tau^4}$ inside the future cone. The same kernel appears as a detector aperture if the detector couples to the weighted sum of predecessor fields via incoming links, with the volume-per-event weight and Johnston normalization. This average applies directly to deterministic test fields. A random field built on the same order can be correlated with the links.

For positive squared Laplace momentum s, write $y=s/\sqrt\rho$. Radial integration gives

$$
s\bar G_\rho(s)=4\pi j\int_0^\infty u e^{-cu^4}
\left[u\sqrt y K_1(u\sqrt y)\right]du .
$$

Here u is the separation in discreteness units. Expand $v K_1(v)=1+(v^2/2)(\log(v/2)+\gamma-1/2)+O(v^4(1+|\log v|))$. The remainder bound extends to large positive v by increasing the constant. The exponential profile integrates all the required powers and logarithms. The result is

$$
s\bar G_\rho(s)=1+\frac{\sqrt6}{2\pi}y
\left[\log y+\frac32\gamma-1-\log 4-\frac12\log c\right]
+O(y^2(1+|\log y|)).
$$

Thus even after dividing out the ordinary $1/s$ propagation there is no finite first derivative at zero. The scale here is $\rho^{-1/4}$, independent of the separate smearing length k in the previous target. Numerical quadrature at 30 decimal digits to u=8 gives a last logarithmic slope .38975153 versus the predicted .38984840, within the 1% gate. The positive-axis omitted tail is at most $4\pi j\int_8^\infty u e^{-cu^4}du$ since $vK_1(v)\le1$ there.

**An additional spectral caution.** The small-v expansion holds up to the imaginary axis by continuation. The sectorial large-argument bound on $K_1$ and the same exponential profile control the integrated remainder. For $s=-t+i0$, $t\downarrow0$, the continuous part of $-\mathrm{Im}\,\bar G_\rho(s)/\pi$ therefore starts at $-\sqrt6/(2\pi\sqrt\rho)$. The positive massless atom does not change that sign on an open interval. Equivalently, on the positive axis $\bar G_\rho-1/s$ is negative and logarithmically unbounded near zero, incompatible with a positive residual Stieltjes integral even with a finite contact. This excludes directly identifying that finite-density mean response with an invariant positive-spectrum identical-port scalar vacuum propagator. A finite-order state can still be positive. The mean, the construction of a state and the infinite-volume limit need not commute.

## Finite-order quantum test

Let L be the strict directed link matrix, row later, with its common magnitude absorbed into oscillator and detector units. Set $\Delta=L-L^T$ and

$$
W=\tfrac12(h|i\Delta|+i\sigma\Delta),\qquad h\ge1,\quad\sigma=\pm1.
$$

The primary choice $(h,\sigma)=(1,1)$ is the positive part of $i\Delta$. The h=2 rival increases fluctuations at unchanged commutator without postulating a universal physical temperature. The opposite sign conjugates the state and reverses the commutator relative to the same detector phase convention. Each W is positive semidefinite. A change of sign convention everywhere, including the phase reference, has no measurable content.

At successive chain sites take field operators B₀,B₁ defined by the corresponding rows of L acting on the scalar register. Also test direct site couplings with the same link-defined state. For these two rows T the sampled two-point matrix is $TWT^T$. For a complex charged field the second map would be adjointed and a charged reference required. The incoming model needs coherent access to the indicated predecessor **observables**, not classical copies of two unknown noncommuting records. Its implementation by local propagation would require a memory channel or an equivalent realization. The direct-site variant does not require that additional aperture.

Write $a=\langle B_0^2\rangle$, $b=\langle B_1^2\rangle$, $r=\mathrm{Re}\langle B_0B_1\rangle$ and $[B_0,B_1]=i d$. Prepare the detector in the ground state and apply two impulsive unitaries $\exp(-ig\mu(\theta_j)B_j)$ with $\mu(\theta)=e^{i\theta}|e\rangle\langle g|+\mathrm{h.c.}$ and settings 0 and θ. The control supplies the relative phase, switching work and coupling. In a centered Gaussian state with central commutator the inclusive excited probability is

$$
p_e=\tfrac12\left[1-e^{-2g^2(a+b)}
\left(\cosh(4g^2r)-\cos\theta\sinh(4g^2r)\right)
-\sin\theta\,e^{-2g^2 b}\sin(2g^2d)\right].
$$

To derive it, resolve each monopole into its ±1 projectors. For a forward sign pair $a_0,a_1$ and a backward pair $b_0,b_1$ the field trace is the Weyl expectation with $u=(b_0-a_0,b_1-a_1)$,

$$
\exp\{-g^2[u^T\mathrm{Re}(TWT^T)u+i d(b_0+a_0)(b_1-a_1)]/2\},
$$

where all four signs are real. Summing projector products gives the expression above. The code evaluates both output ports by the projector method, verifies their sum equals one and checks the closed form. Its weak limit is $g^2(a+b+2r\cos\theta-d\sin\theta)+O(g^4)$. Every planned weak comparison at g=.001 passes the 1e−9 absolute tolerance. Outputs of magnitude below 1e−14 are marked below resolution. The calculation assumes ideal detection with no losses or missed preparations.

|Configuration, g=1/3|First pulse alone|Both, θ=π/2|Both, θ=3π/2|
|---|---:|---:|---:|
|Chain, incoming|.037780|.199167|.010817|
|Chain, incoming, conjugate orientation|.037780|.010817|.199167|
|Chain, incoming, h=2|.072706|.268418|.107457|
|Chain, direct site|.072706|.206864|.003120|
|Diamond, incoming, flat|.052580|.350963|.075283|
|Diamond, incoming, sign flux|.072706|.187937|.187937|

The chain is 0→1→2 with detector visits at 1 and 2. The two primary chain apertures exchange a and b. Their leading two-pulse probabilities agree at every phase, but their exact finite-g probabilities separate. The diamond has bottom 0, incomparable middle sites 1,2 and top 3. Visits are at 1 and 3. A minus sign on the 2→3 transporter changes the loop product, cancels the incoming commutator and removes the phase contrast. All site sign changes applied to the field, links and detector reference together preserve every result. This is a two-element subgroup test. The positive Johnston normalization does not choose gauge flux, phase reference or state.

## Which spectral coefficient would a stationary detector infer?

This is an exploratory comparison to the separate [reciprocal completion](reciprocal.md), in its flat-space invariant vacuum at M=0. A point monopole in the long, weak, inertial limit has zero vacuum excitation rate. For an initially excited detector, integrating the ordinary scalar on-shell density $d^3p/[(2\pi)^3 2E]$ against $2\pi\delta(\Omega-E)$ gives spontaneous emission proportional to $\sqrt{\Omega^2-m^2}/(2\pi)$ per allowed mode. This comparison follows the nonlocal detector strategy of [Belenchia et al.](https://arxiv.org/abs/1605.03973). For dimensionless gap $w=\Omega k$ and mass squared t in corresponding units the X rate relative to the massless pole is

$$
1+\int_0^{w^2}\sqrt{1-t/w^2}\,(1-t/6)\,\nu_R(t)\,dt,
\qquad \nu_R(t)=\frac{q'(t/2)}{|1-H(-t+i0)|^2},\quad q(a)=a^3 e^{-a}.
$$

Near zero $\nu_R(t)=3/4+O(t|\log t|)$. Hence the rate is $1+w^2/2+O(w^4|\log w|)$. The difference produced by the correction relative to inserting the old signed cross density formally is $-w^4/30+O(w^6|\log w|)$. The old signed density is not itself a valid identical-port detector model. At w=.001 the numerical coefficients are .49999555 and −.03333292. Even in the repaired theory the observable coefficient depends on the measurement and its phase space.

A stationary Hermitian linear filter on a positive scalar field acts at both ends of a two-point function and supplies a nonnegative squared transfer on shell. It cannot convert a sign-changing measure into a positive one by a sign-changing linear multiplier. The local bath construction changes which field is probed. The finite detector test also requires a phase advance, rank or site labels, readout work and an input state. No absolute time, physical length or coherent gauge connection emerges from the link count in these tests.

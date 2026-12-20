# What finite work measurements can prove

[Design](design.md) · [Numerical evaluator](work.py) · [Forecasts](work.log) · [Matrices](work.dat) · [Paired filters](filter.dat) · [Mathematical attack](check.md) · [Physical attack](state.md)

## One local action, three finite pulses

Use canonical free coordinates z on cells, a positive Hermitian stiffness K and isometric input ports P. Real coordinates suffice after splitting complex quadratures. For a static geometry and connection, take the action density
$$
 \tfrac12\dot z^*\dot z-\tfrac12z^*Kz+\mathrm{Re}(z^*Pu)f(t).
$$
The observer records signed reservoir work. From rest each eigenmode has final complex amplitude proportional to the Fourier transform of the force at its frequency. This follows by integrating the first-order equation for $\dot z+i\omega z$. A centered quantum state has the same mean added energy by translation. A classical wave therefore passes this test. To infer ground covariance use the minimum-energy quantum state and an independent action unit.

Let f be the fourfold convolution of $e^{-t}1_{[0,2]}$. Its first three weak derivatives are ordinary bounded functions, its duration is eight clock units, and
$$
 F(\omega)=\left(\frac{1-e^{-2+2i\omega}}{1-i\omega}\right)^4
$$
has no real zeros. A rectangular pulse alone misses all modes with an integer number of cycles in its duration. The work quadratic forms for the j-th derivative of f are
$$
 2W_j(u)=u^*M_j u,\qquad M_j=P^*|F(\sqrt K)|^2 K^j P.
$$
Opposite phases or coherent sums give cross terms by polarization. Use $A=M_0,B=M_1,C=M_2$. With $V=|F(\sqrt K)|P$ and $T=A^{-1}B$,
$$
 C-BA^{-1}B=(KV-VT)^*(KV-VT)\succeq0 .
$$
The zero test is **necessary and sufficient** for the port space to be invariant. Indeed if the Gram matrix vanishes, $KV=VT$. Cancel the invertible function of K to obtain $KP=PT$. Conversely invariance makes all filtered columns invariant and T is the restriction. This finite-dimensional statement has no Nyquist hypothesis. Completely decoupled sectors stay invisible. Compare [Lean](Work.lean) matrixDefect and allPowers for the algebra, plus gram and rigid for the finite positive scalar test.

On equality the restricted T is Hermitian. Forecast $M_3=CT$, $G(4)=\sin(4\sqrt T)/\sqrt T$ and $X=\hbar T^{-1/2}/2$. With digital records we use the Hermitian part of T for the last two estimates, which is only a diagnostic away from equality. All work data precede those forecasts. The computation has exact means, no shot uncertainty, and external pulses and time. A prospective apparatus must store predictions before the fourth launch, repeat identical preparations and count null transfers. There is no autonomous device demonstrated.

|Port mixing in radians|Closure defect|Fourth work error|Lag 4 error|Position error|
|---:|---:|---:|---:|---:|
|0|3.62e−15|8.25e−15|2.74e−15|1.12e−15|
|.001|1.86e−8|1.85e−7|2.75e−7|1.08e−7|
|.1|.000186|.00186|.00275|.00107|
|.5|.00445|.04885|.06389|.02476|

These are relative Frobenius errors. Only the first two pass the $10^{-6}$ closure gate. Three of four pass all 1% targets. Per case the six drive directions for each of four pulses cost 24 nonzero preparations plus four null controls. Maximum net energy per trial was below .113 and total below .989 in the chosen units. Peak power, resetting, evacuation of heat and meter precision are additional costs. Direct time integration and Fourier evaluation agree within $10^{-14}$. No stochastic trials enter this table.

**A near pass cannot certify closeness without extra information.** The [independent construction](check.md) preserves all four calibrations including kinetic normalization at a common relative defect $1.61139\times10^{-9}$. A very low or very high frequency makes position or momentum variance 101 times larger. Moving that frequency farther extends the ambiguity. Thus a precision claim requires bounds on tails or access to other records. The [two separate clocks](alias.md) also leave exact rivals. Taking differences of tick times and supplying a band instead gives a [finite-error remedy](check.md).

## A complementary bound that allows mixing

For a normalized scalar port let dZ be the kinetic spectral weights. A causal unit exponential drive gives twice-work $\int dZ/(s^2+\omega^2)$. Full matrix work is the compressed resolvent. Its inverse minus $s^2I$ equals $K_{PP}-K_{PH}(K_{HH}+s^2I)^{-1}K_{HP}$ in visible and hidden blocks. Equality at two different positive rates forces zero mixing because the difference of the hidden resolvents is definite. This exact formulation needs infinite tails. Finite lists of work readings away from equality still allow [multiple spectra](alias.md).

For cutoff T use $l=s e^{-st}$ on the interval and $h=\delta_0-l-e^{-sT}\delta_T$. Twice-work for l and h has factors $s^2/(s^2+\omega^2)$ and $\omega^2/(s^2+\omega^2)$ respectively, both multiplied by $|1-e^{-sT+i\omega T}|^2$. The terminal impulse cancels the DC error. This idealization uses instantaneous kicks. At infinite T integrate twice-work of l divided by $s^2$ and twice-work of h without division, each against $ds/\pi$. This yields X and momentum covariance Y at unit ℏ by the arctangent integral. No cancellation between large measured energies is needed.

Take $s=e^{j\delta}$ with $\delta=.5$. Apply the log-variable trapezoidal rule including its Jacobian. The relative integrand for either moment is $\mathrm{sech}(t-\log\omega)/\pi$. Its Fourier transform in angular frequency ν is $\mathrm{sech}(\pi\nu/2)$ times a phase, by the residue at $i\pi/2$ after shifting by $i\pi$. Summing the nonzero Fourier series terms of its periodization bounds the alias error by $A=4e^{-\pi^2/\delta}/(1-e^{-\pi^2/\delta})$. Geometric tails outside $|j|\le J$ and the finite switching cost add at most
$$
 \frac{2\delta(\omega+\omega^{-1})e^{-J\delta}}{\pi(e^\delta-1)}
 +(1+A)(2e^{-sT}+e^{-2sT}).
$$
Positive mixtures preserve the worst relative bound. At $sT=14$ on [.01,100], 25 rates pass 55/121 lines, 41 rates pass 121/121 with maximum .2228% and bound .2230%. The longest trial at 41 rates is 308,371 time units rounded up. With $sT=4$ the same grid passes numerically, but the uniform 3.92% bound misses. The [counted-kick alternative](order.md) tests uniform update layers. The [energy-transfer test](state.md) distinguishes a populated spectrum and quantifies what even energy records cannot see.

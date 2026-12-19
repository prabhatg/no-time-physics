# Can radiation distinguish unresolved clocks from a distorted waveform?

[Plan](plan.md) · [Reverse rays](flux.py) · [Scores](flux.log) · [Follow-up](follow.log) · [Lean](Radiation.lean)

## Transfer and units

Adopt the oscillating sphere from [#695](../LAW-0327/phase.md). The pressure state evolves locally at proper angular frequency ω=Ω/Nmid. This is the familiar fixed redshifted frequency condition, here with a cycle mean. The radial phase obeys a constant plus first harmonic along each ray. As [Agent B](https://github.com/prabhatg/no-time-physics/pull/696) emphasizes, the half-angle Riccati reduction works for any first-harmonic phase flow. Thus cross-ratio preservation is a **waveform consistency test**. It cannot identify gravity, and finite agreement cannot even establish the full waveform.

Emit at phase x, receive at y=f(x), use the inverse lift p(y)=x, write R=p′ and angle brackets for the uniform reception average. These letters are local to this note. Define $a=\langle R^2\rangle$, $D=\langle[(\log R)']^2\rangle$, $S=D-a+1$. The surface angular frequency is $\Omega_s=\Omega/\sqrt{.8}$. Add a reflection and a transparent chiral 1+1 conformal channel of central charge c. This assumption discards curvature scattering, other partial waves, losses and backreaction. The null stress transformation in physical units is

$$F_{\rm out}=R^2 F_{\rm in}-\hbar c\,\Omega_s^2\{p,y\}/(24\pi),\quad
\{p,y\}=(\log R)''-\tfrac12[(\log R)']^2.$$

For constant incoming flux, subtract the unmodulated baseline. In units $\hbar c\Omega_s/24$ per cycle the line vacuum excess is D. In the cylinder vacuum the incoming Casimir flux is $-\hbar c\Omega_s^2/(48\pi)$, giving S instead. Thermal line input adds $z(a-1)$ where $z=(2\pi/(\beta\hbar\Omega_s))^2$. The open periodically driven system needs energy each cycle. Switching and resetting carry additional costs. See [Fewster and Hollands](https://arxiv.org/abs/math-ph/0412028), [Good and Linder](https://arxiv.org/abs/2108.07451) and [Tabachnikov](https://arxiv.org/abs/1006.1339) for the underlying conformal and Schwarzian framework. A projectivity of the circle need not be a fractional linear map of the real null coordinate.

For a smooth positive degree-one lift the antiperiodic function $\psi(x)=e^{if(x)/2}/\sqrt{f'(x)}$ has mean squared norm a and $4\langle|\psi'|^2\rangle_x=1+D$ by substitution. Parseval gives

$$S=\sum_{n\in\mathbb Z}4n(n+1)|\psi_n|^2\ge8\sum_{n\ne-1,0}|\psi_n|^2.$$

Equality S=0 means only the two half-frequency modes remain. Then $\psi/\bar\psi$ is fractional linear in $e^{ix}$ and the positive orientation selects the disk automorphisms. Conversely a circle projectivity obeys $\{p,y\}=(1-R^2)/2$. Lean checks the finite gap and variance algebra. The smooth infinite-mode argument is analytic. For the free scalar oscillator sector a second implementation sums negative-frequency occupation energy $24\sum_{m,n>0}(m^2/n)|[e^{-inp}]_{+m}|^2$ with finite cutoffs.

## Measurements and the failure of sparse calibration

Fit a real determinant-one matrix U on $(\sin(x/2),\cos(x/2))$ with three phase pairs. The two swapped-gain quadratures restore equal gain by adding their two readings for each component before taking the angle. Then $a=\mathrm{tr}(U^TU)/2$ by averaging $1/f'$ on emission. In [flux.log](flux.log), at Ω=.12, .37, 1.1 the fitted a−1 is respectively 3.62193649, 1.20111122 and .01296780 in millionths. The held-out phase errors are below 10⁻¹² radian with ideal swapping. Raw .98 gain gives up to .0393 radian error. Independent reverse integration at 512 and 2048 nodes, half-integer spectrum and 24-mode negative-frequency sums agree within the 10⁻⁹ absolute gate. An initial integration used swapped leg endpoints and failed the moment test. Correcting the reversed boundary condition removed the mismatch. This is noiseless calibration. At Ω=.12 the line energy per cycle for c=1 is .00000002024724 in units of ℏ per geometrized time unit. The second-harmonic rival δ=.2 gives S=.000000638195.

A smooth rival composes p with $h(y)=y+.3W(y)\sin(ky)/k$, $W=\prod_{i=1}^5\sin^2((y-y_i)/2)$. Both W and W′ vanish at the five returns. Since $|W'|\le2.5$, h is increasing for k≥8. The derivative of log h′ includes an order-k term with nonzero mean square after division by k. Thus the flux can be unbounded at fixed five values and slopes as bandwidth increases. For k=8,32,128, D=.00018859, .00203877, .03167627. The last is over 8700 times the fitted result. A 32768-point check gives absolute spectral discrepancy below 4×10⁻¹¹. This rival spends extra waveform freedom. Dense records, a bandwidth bound or independent radiation measurements are essential.

## Identifiable moments under a fixed bath

Suppose the branches are classical alternatives with fixed weights across preparations. Measure the full mean redshift and let $J=\langle(\bar R-1)^2\rangle$. Let $F_0,F_z$ denote normalized excess energies. For a known common central charge with identical incoming states,

$$G=(F_z-F_0)/z,\qquad V=G-J=\langle\mathrm{Var}_{b}(R)\rangle,\qquad \bar S=F_0-G.$$

This separates unresolved variance from nonprojective distortion, even when both are present. A single cold measurement gives only their sum after J subtraction. For the two opposite phase branches at Ω=.12, equal weights give $V=3.62193\times10^{-6}$ and $\bar S$ numerically zero. The distorted equal mixture gives $3.62319\times10^{-6}$ and $6.38195\times10^{-7}$. The [direct stress integration](follow.py) checks both against Fourier and variance calculations. At independent absolute energy errors 10⁻⁷ and z=π², slope and slack SDs are 1.43×10⁻⁸ and 1.11×10⁻⁷ before timing and temperature errors. Their errors are correlated through the cold reading. The half-temperature prediction is $(3F_0+F_z)/4$. A two-state thermometer requires an input gap ℏΩs. An unheated hidden channel is exactly degenerate with a constant extra heat background in these readings.

For two known branches with the *same* weights w in the pressure and radiation samples, divide each missing covariance by its value at equal mixing. Both ratios equal $4w(1-w)$, independent of how different the two redshift profiles are provided the denominator is nonzero. Six weights agree within 2×10⁻⁹. This is a possible cross-instrument falsifier of shared branch labels. The result is a variance identity, with no dynamical derivation that the two weights coincide. Pure classical feedback implementing the same transfer also passes.

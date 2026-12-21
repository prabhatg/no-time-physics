# A three-scale test of gravitational response

[First design](protocol.md) · [Two-arm integrals](dilation.py) · [All settings](dilation.log) · [Continuous rival and light records](controls.log)

## What is measured

In [LAW-0379](../LAW-0379/instrument.md) the source acceleration phase F, range phase X, kinetic recoil phase P, optical cycle phase W and source mass ratio N give $FX^2/(2PWN)=Gm^2/(\hbar c)$ for a stationary point probe. The calibrated matter action and impulse are supplied. For a calibrated mirror of mass n and a single transferred photon impulse $\hbar k$ measure $\Delta v=\hbar k/n$ and $r=m/n$. Then $P=k T\Delta v/(2r)$ ('mirror'). A reflected photon needs the corresponding factor of two. If a hidden store takes momentum, the replacement fails. This substitutes another measurement of action per mass. It does not select ℏ.

The earlier fixed-T doubled-range test was successful against two streams. Repeat with uniform $x=vT/R$ on [.01,.07], separate from the supported cloud below. Integrating the earlier triangular B(x) from [379](../LAW-0379/flight.py) gives an apparent single drift .04006652 and 0.1057% excess strength. At doubled R the two errors are −0.0745% and −0.0845%. **Both pass the old 0.1% gate**. A stronger protocol must make the unknown distribution cancel or measure it.

## Homogeneity instead of a fitted trajectory

Use a cofalling local frame, a weak spherical source and the first variation of a closed interferometer phase relative to an independently characterized reference. Put $u=t/(sT)$, s=1,2,4. The two unperturbed radial positions are
$$r_\pm=sR[1+xu\pm b w(u)],\quad x=vT/R,\quad b=\hbar kT/(2mR).$$
The nominal triangle $w=\min(u,2-u)$ has unit integral. A second control convolves it with uniform timing over [−.005,.005] in u. This is a prescribed smooth separation profile, not a solved laser pulse. Require the same dimensionless paths at all scales. Reference $R=.2$ m, $T=.1$ s, k=$1.61\times10^7$ rad/m, $M=100$ kg, $G=6.67191\times10^{-11}$ SI for sensitivity, $|v|\le.08$ m/s, b=.003 or .0015 for a doubled mass. This ideal mass change is not an isotope data set. The actual inertial ratio would include nuclear binding. A source radius below .182 m keeps the sampled paths exterior.

For a potential per unit mass $-GM(1+\alpha e^{-r/\lambda})/r$, use the first-order action difference with sign chosen toward the source. Stationarity of the closed paths removes the trajectory variation at this order only when laser and endpoint phases are consistently included. With $z=1+xu+\xi b w(u)$, ξ uniform on [−1,1], $H(y)=(1+y)e^{-y}$ and $\Phi_*=kGMT^2/R^2=0.02685443775$ rad,
$$
\phi_s/\Phi_*=\int w(u)\,du\;{\mathbb E}_\xi [(1+\alpha H(sRz/\lambda))/z^2].
$$
This follows by integrating the force between the arms. The factor m/ℏ cancels the explicit recoil in their separation but b remains. For a finite radial source α denotes the exterior Yukawa strength including its form factor at the given λ. The motion is first order in source strength. Two numerical implementations integrate the potential difference and the force, agreeing to $10^{-10}$ in the 108 normalized cases. The largest Newtonian arm correction relative to the center kernel is bounded by $.003^2/(.91^2-.003^2)$ because the exact kernel is $1/[(1+xu)^2-b^2w^2]$. A classical trajectory can pass at 0.1% precision.

For inverse-square gravity every trajectory gives the same reading at the three scales. Therefore an arbitrary **common** distribution also gives the same full fringe. A common phase and an additive linear tide on a scaled baseline give $P_s=A+B s^3$. Two measurements predict
$$\widehat P_4=9P_2-8P_1,\qquad C=(8P_1-9P_2+P_4)/(7\Phi_*).$$
Lean proves the scaling algebra, uniqueness of the contrast and nuisance cancellation. Within these assumptions the attainable Newtonian residual set is exactly {0}. When testing unknown strength use the unnormalized zero first. The reference amplitude is needed only for sensitivity. A uniform vacuum contribution or uniform local dark mass density entering solely as a common linear tide is also canceled. This observable is deliberately blind to such a contribution.

## Which departures have one sign?

For each point, $D_{12}=[H(y)-H(2y)]/z^2=(R/\lambda)^2\int_1^2 t e^{-ty}dt$, $y=Rz/\lambda$. Likewise $D_{24}$ replaces the exponential by $4e^{-2ty}$. Thus $0<D_{24}<4D_{12}$ for every finite positive range. The contrast has numerator $8D_{12}-D_{24}>0$ for an attractive channel. Positive mixtures preserve the inequality for mean phases. Negative weights, screening or an unknown distance response can defeat it. A zero from only three distances cannot establish a unique inverse-square force. An extra factor periodic in log radius with period log 2 would repeat under each dilation. Test an incommensurate ratio, e.g. 3.

For the observed angle of $Z_s=E[e^{i\phi_s}]$ remove the deterministic tide first and keep the same visibility weights. Interpolate individual phases linearly between two settings. The derivative of the ensemble angle is the mean derivative weighted by $\cos(\phi-\arg Z)/|Z|$. With phases on a common arc of width below .033 rad these weights relative to the original measure lie between c=.999 and 1/c. The benchmark width bound follows directly from $.91\le z\le1.09$. Thus the numerator for the pole is between the cloud averages of $8cD_{12}-D_{24}/c$ and $8D_{12}/c-cD_{24}$. Both kernels decrease throughout the stated z interval at range R by differentiating the integrand (for the lower expression $e^{-tz}<c^2$). Arb encloses the endpoints. The broad sign result requires the same narrow arc, e.g. $c^2>1/2$, for the complex case. Linear positivity alone does not justify averaging wrapped phases.

|Exterior strength at range R|Normalized C, all matched positive clouds in the stated support|
|---|---|
|0|0|
|0.005 stress injection|0.0014739 to 0.0018658|
|0.00001 sensitivity example|0.0000029479 to 0.0000037315|

All three values are theoretical. See [short-range tests](https://arxiv.org/abs/2605.18212), [lattice atom gravity](https://doi.org/10.1038/s41586-024-07561-3), [Rosi et al.](https://arxiv.org/abs/1412.7954) and [wavefront mapping](https://doi.org/10.1103/2c2j-qhkd). The injected amplitude is not proposed as an allowed new force. Rosi's reported G uncertainty of about 150 ppm is a separate apparatus result. It does not establish this protocol's precision.

## Experiments that could falsify the transfer

* **Acceptance.** For equal incident ±.08 m/s streams swap the accepted weights $(1\pm\delta)/2$ at s=2 only. Accept all of one stream and $(1-\delta)/(1+\delta)$ of the other. The preparation loss is $\delta/(1+\delta)$ in every setting. Fringe moduli agree. For endpoint arc width D the angle difference is $2\arctan[\delta\tan(D/2)]$. With δ=.01, pure gravity gives $|C|=.002067$ even with less than 1% loss. At δ=.0001 this falls to .0000207. Retain both launch labels, resolve velocity-dependent loss and independently test reflected velocity laws. Total counts alone fail.
* **Optics.** Scaling pulse lengths preserves a prescribed envelope but changes velocity acceptance. For resonant square π mirror durations $2s\times10$ µs the two-level detuning envelope $\Omega^2/(\Omega^2+k^2v^2)$ at .08 m/s falls from .01466 to .000929. Recenter on each launch. Investigate frequency chirps and record every silent or rejected shot. [Finite-pulse theory](https://arxiv.org/abs/1812.11890) and [phase interpretation](https://arxiv.org/abs/2008.05609) give the relevant limitations.
* **Geometry.** With illustrative external gradient $3\times10^{-6}$ s⁻² the scaled-baseline tide is .0966 rad at s=1 and 6.1824 rad at s=4. A phase winding error is catastrophic. A residual quadratic acceleration gives an $s^4$ phase, amplified by 120 in the numerator. Its s=1 coefficient must be below 1.57 µrad by itself. Opposite launches, independently tracked reference masses, optical cycle counts, source reversals and a fourth scale are necessary controls. The common additive tide assumption fails when its phase depends on velocity inside the fringe average. Source recoil, supports, magnetic gradients, Earth curvature and trajectories relative to the mirror require modeling in a real instrument. The source momentum reaction for an isolated pair is equal and opposite, giving a relative-force correction of order m/M. One cannot silently give the mirror infinite mass.

## Finite optical records

In an ideal two-path rotation, absorption and stimulated emission exchange $\hbar k$ with a finite counterpropagating mode pair. The kinetic energy change is $(2p\hbar k+(\hbar k)^2)/(2m)$ and must be supplied by the frequency difference, internal energy or drive. Center on a resonant doublet. The reservoir includes the source, mirror and any detuning work. We assume number-independent rotations on buffered occupations, not a complete unitary calculation of a finite emitter coupled to gravity.

For output f and initial path u, both binary, label the three optical transfers $(u,1-2u,f-1+u)$. Their sum is f. Histories at fixed f differ by (1,−2,1). This cancels affine pulse momentum and energy labels. Orthogonal number records kill single-atom interference. A superposition of L successive shifts with normalized sine envelope and phase increment θ has adjacent coherence magnitude $\cos(\pi/(L+1))$ by the path adjacency eigenvector identity. At L=70 this is .999021. Changing θ alone moves the single-atom phase without changing number probabilities. Even a complete count is insufficient.

For two atoms sharing the **same three modes**, the finite example sums amplitudes $(-1)^{fu+gv}e^{i(ua+vb)}/4$ for outputs f,g and input paths u,v whenever their final optical records agree. The swapped histories (0,1) and (1,0) interfere. Single outputs stay fair. Joint parity is $\cos(a-b)/2$. Independent number records give zero parity. A common phase cancels, but differential wavefront error remains. A classical random common optical phase can give the same parity. Ideal per-preparation output probabilities sum to one with no loss or revocation. Lost trials require a separately tested acceptance law. To use this readout set an independent quadrature and invert parity on a known branch. At maximum slope unit signal-to-noise at $C=.001$ needs about $1.65\times10^{10}$ independent pairs per setting for three equal samples, even before technical losses. The smaller benchmark needs roughly $1.5\times10^{15}$. This is an experimental design limit.

Related quantized-light and path-erasure work predates this test ([Soukup et al.](https://arxiv.org/abs/2105.00814), [Asano et al.](https://doi.org/10.1103/PhysRevResearch.4.013115)). See also [correlation spectroscopy](https://www.nist.gov/system/files/documents/2023/05/09/Clements_2022.pdf). No evidence of quantized gravity or unique action normalization follows.

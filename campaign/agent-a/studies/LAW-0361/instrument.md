# A signed response without a count register

[Frozen protocol](protocol.md) · [Finite scattering](detector.py) · [Means](detector.log) · [Raw samples](trials.dat) · [Stress and entropy](transfer.log)

## Dynamics and apparatus

The previous step evaluated a signed function of the same integer that generated a clock. Here a clock and a single-excitation interferometer have their **own final meter records**. A common trigger drives two separate unitary collisions. A second source of triggers can be private to either device. The clock phase angle is $\phi=\arcsin(3/64)$ radians. Its two states have a diagonal phase evolution commuting with the free clock energy. For the wave, use four rails of equal gap with shift $S|i\rangle=|i+1\rangle$, terminating at $S|3\rangle=0$. Set $T=(1-e)I+eS$, $e=\xi/64$. Here ξ labels the filter, separately from the curvature coupling in the [gravity study](gravity.md).

For amplitudes $x_i$ the squared norm lost from these rails is
$$
 e|x_3|^2+e(1-e)\sum_{i=0}^3|x_i-x_{i-1}|^2,\qquad x_{-1}=0.
$$
An exact eight-mode collision is
$$
 U=\begin{pmatrix}T&\sqrt{I-TT^\dagger}\\\sqrt{I-T^\dagger T}&-T^\dagger\end{pmatrix}.
$$
The singular value decomposition verifies unitarity. Use a fresh empty set of four dump modes on each collision. With Hermitian $K=i\log U$ the resonant Hamiltonian $H=E_0\hat N+\hbar g(t)\sum K_{ij}a_i^\dagger a_j$ implements this rotation up to common phase when the integral of g is one. A commuting phase rotation acts on the clock. Number, free excitation energy and equal additive charges are conserved including dumps. The unit-area switch, synchronized routing, degeneracy and detectors are supplied. Energy balance of these excitations does not include the triggers, support, momentum of switches or erasure of records. The action per radian is assumed common. A material change can be tested by holding the action pulse fixed in independently measured units and comparing the rotation inferred from the two quadratures. Uncalibrated gains cannot establish a universal ℏ.

Prepare a balanced reference and signal, the latter in rail zero. Analyzer direction $c=(1,-9,16,-8)/\sqrt{402}$. With N collisions the selected amplitude before final interference is
$$
 A_N=c^t T^N|0\rangle=\sum_{j=0}^3 c_j {N\choose j} e^j(1-e)^{N-j}.
$$
Each shift advances the same internal record by one. Thus the four layer weights of the spectral operator appear in an actual transfer amplitude. Their values are still programmed into the analyzer. For a real amplitude the measured Y has probabilities $(1+A_N)^2/4,(1-A_N)^2/4,(1-A_N^2)/2$ for +1, −1 and 0. All dumps and dark channels are counted as 0. One readout per preparation, no conditional survival or revocation. Mean Y is $A_N$. Number-resolving quantum clicks are not essential to this first moment. A classical field and a sampled detector work as well.

Prepare the separate clock to read $X=\pm1$ with conditional mean $\sin(\phi N_A-3)$. Given both histories the detectors are independent. The clock contrast $R=\exp(64(\cos\phi-1))$ and center phase 3 are fixed in independent calibrations. Let $z=e^{i\phi}$ and $q=1+s(z-1)$ where s is the common fraction. For independent Poisson streams with equal mean 64 and the common part of mean 64s, the joint generating function at $(z,u)$ divided by the clock mean is $\exp[64q(u-1)]$. This replaces the field mean count by $64q$ in the normalized joint amplitude. Define
$$
 D(t)=e^{-t}(1-9t+8t^2-4t^3/3)/\sqrt{402}.
$$
The observable $E[XY]/(R E[Y])$ equals $\Im[D(\xi q)/D(\xi)]$. The signed product per preparation is the actual observable before division. An independent offset at either output requires subtraction from dark runs. Correlated errors need separate controls.

## Propagation through a second route

In the signal arm, split equally between uninterrupted propagation and a path with an intermediate analyzer. Coherently transfer only its selected component back to rail zero without measuring. Send its orthogonal components into additional sinks. Both routes experience the same histories. Two independent half exposures give a cascaded amplitude equal to a product. A balanced recombiner with bias sign ± replaces D by
$$
 B_\pm(t)=[D(t)\pm D(t/2)^2]/2 .
$$
Linearity recovers the direct contribution by adding the two **raw** means or products before normalization. The result tests one causal path composition, without an assumption that a single coefficient equals a Green function. For a strictly triangular four-site transfer W the full inverse of $I-W$ is $I+W+W^2+W^3$. An endpoint reading alone cannot distinguish direct and indirect contributions. [Lean](Transport.lean) checks the finite inverse and a shift of weights hiding this decomposition. More general feedback, path correlations and phase-dependent routing require additional measurements.

|Filter|Overlap|Direct ratio|Positive relay|Negative relay|
|---:|---:|---:|---:|---:|
|¼|0|0|0|0|
|¼|½|.034070|.034064|.034076|
|¼|1|.068172|.068161|.068183|
|1|0|0|0|0|
|1|½|−.076200|−.085585|−.068583|
|1|1|−.152597|−.171393|−.137340|

The main numerical evaluator propagates each unitary collision, then integrates the six final probabilities over two Poisson halves and a conditional clock. It never assigns a meter sign from the analytic prediction. Truncating each Poisson(32) at 150 omits less than $10^{-48}$ overall by the exponential Chernoff bound. Direct and relay forecasts passed, including the predicted shift greater than .001. Unknown weighting is dangerous. At ξ=1 a positive amplitude ratio 9.624 cancels the mean while the joint signal remains nonzero. Larger ratios can invert the normalized sign. A carrier phase delay δ in the relay replaces its real coefficient by its gain times $\cos\delta$ in this quadrature. Opposite phase settings cancel a stable relay. A drift between settings or a change in overlap does not cancel.

**Cost.** With both ideal detectors at full overlap the raw products are −.00190251 and +.00347956. About half of all field readings are 0. The variance per start is $P(Y\ne0)-E[XY]^2$. With nuisance parameters known, a signal equal to five standard errors of its own mean requires about 3.46 million and 1.03 million launches respectively. These are planning figures. [Trials](trials.dat) retain all six counts in +/− clock order and +/−/0 field order. Across 54 fixed synthetic tests the largest absolute standardized residual was 1.931 or less. A shared classical drive reproduces all trial probabilities with matched detectors. The [memory rival](rival.md) even preserves every pairwise count covariance and changes the exact ratios. An additional split-window Ramsey measurement can reject that particular alternative.

## Active source and material cost

As a Newtonian **proxy** store the probe energy in symmetric traps at radii R, 2R or 4R on an axis according to the three outcomes. Randomize sides symmetrically. Subtract the empty apparatus. In units $GE_0/(c^2R^3)$ the mean axial tidal derivative weights are $2,1/4,1/32$. Swap the first two trap assignments. The differential reading is $(7/4) E[Y]$, hence −.052398 and −.042812 for the direct measurements. The corresponding record entropies are 1.03915 and 1.03936 nats. The energy destination and signs are predictions at fixed charge and gap. An untracked energy or support displacement can mimic the contrast. This is a stationary weak-source calculation after equilibration. No propagating gravitational mode, nonlinear metric dynamics or value of G follows. Supplying different rest energies to the probes rescales the dimensional signal, with no predicted mass ratio.

A number-conserving normal-ordered rotation leaves its vacuum invariant. If a background history h multiplies the entire matter map by $e^{i\beta I[h]}$, all probabilities conditional on h, including energy in dumps, remain identical. One can take I to be a dimensionless curvature integral. A filled determinant could also acquire an arbitrary phase on an unused completion mode. The [two-history calculation](transfer.py) holds each conditional record fixed while a coherent background projection changes from 1 to .291927 for relative phase 2. An interferometer of histories or an independent gravitational response would probe the missing coefficient. A fixed classical background does not.

## Time versus space

A single local trajectory in a four-dimensional sprinkled diamond almost never visits all the marks. The [physical audit](physical.md) bounds the chance at mean 64 by about $6.75\,10^{-26}$. A distributed collection apparatus restores serial updates only with sufficient temporal resolution. In that calculation 64 bins reverse both signs, 16,384 miss the mean tolerance and 262,144 pass. The motion, spatial extent, propagation and reset are independent inputs. A terminal endpoint clock avoids the earlier subdivision failure. A stochastic phase clock can instead rotate in the energy eigenbasis. Neither construction implies that the d'Alembertian supplies time. Its massless shell supplies an infrared dispersion relation under an assumed Lorentzian continuation. The period $2\pi\hbar/\Delta E$ still costs a gap and ℏ.

[Independent geometry](geom.md) tests incidence and radar calibration against relative boosts. The [0360 six-ruler counterfeit](../LAW-0360/aperture.md) can be removed within its piecewise uniform model by a separately measured equal-proper-volume intensity ratio q. At the host midpoint $u=q(1/4-r^2)^2$, so $r=\sqrt{1/4-\sqrt{u/q}}$. The [control](transfer.log) corrects .25 back to .125 when q=.64. This spends independent volume or clock standards. Arbitrary unmeasured gradients or delays defeat the correction. No clock or spatial measurement rules out a metric with identical record statistics.

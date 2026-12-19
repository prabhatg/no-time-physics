# A controlled source and tests across matter

## Replace a rare vacuum product by an equal-energy comparison

For a minimal four-dimensional massless scalar with the assumed Einstein trace, let $b=8\pi\ell_P^2/(8\pi^2)$ and supply $\ell_P^2=\hbar G/c^3$. At equilateral separation L, $P=384 b^2/L^8$ and $T=6144 b^3/L^{12}$. At one micrometre [the values](project.log) are $2.655\,10^{-90}\ {\rm m}^{-4}$ and $3.532\,10^{-135}\ {\rm m}^{-6}$. A direct five-standard-error sign measurement would need cubic uncertainty below $7.07\,10^{-136}\ {\rm m}^{-6}$ even before backgrounds. We have no instrument for this. A simulator could instead test the dimensionless source contractions.

Use the [same scalar update](shape.md) with m=1, h=.4 in a 15³ periodic box. On a central 9³ plateau initialize either $(q,v)=(1,0)$ or $(0,m\sqrt Q)$, $Q=1-h^2m^2/4$. The local invariant energy is .48 in either preparation. Only the center and the first response are scored. Edges have additional gradient energy. Use zero initial gravitational perturbation and a retarded conformal channel

$$\sigma_{j+1}=2\sigma_j-\sigma_{j-1}+h^2(\Delta\sigma_j+\mu X_j/6).$$

Here $-6\Box\sigma$ is linearized scalar curvature. Choose an artificial gain $\mu=.012$ and use the coherent excess above the stationary mean. This is a scalar response model without tensor constraints or backreaction. At the two phases the shifts x,y are proportional to $1+(1-6\xi)Q$ and $-(1-6\xi)Q$. Thus

$$H=\frac{x-y}{x+y}=1+2(1-6\xi)Q.$$

This two-phase contrast measures the harmonic relative to the mean for a homogeneous oscillator. A common nonzero gain cancels. Without the mass the homogeneous rest comparison loses its denominator. An unknown gain for each phase or a phase-dependent material response destroys identifiability. The method measures a controlled stress response, a different question from observing vacuum fluctuations.

[Pulse data](pulse.dat) · [Implementation](pulse.py) · [Record estimates](pulse.log)

|ξ|Predicted H|Clock|Rod|Four-volume|
|---:|---:|---:|---:|---:|
|0|2.92|2.900 ± .105|2.959 ± .111|2.879 ± .026|
|1/6|1|1.027 ± .050|1.059 ± .051|.998 ± .012|
|1/3|−.92|−1.022 ± .051|−.887 ± .046|−.936 ± .012|

Each calibrated channel draws 4096 independent Poisson samples per phase, with baseline four million per sample, multiplied by $\exp(p\sigma)$ for p=1,1,4 respectively. Infer shifts by log mean relative to baseline divided by p. Errors propagate Poisson noise with baseline known. For ξ=0 the difference between clock log readings is .0009387 ± .0000110 and the length difference is .0009172 ± .0000110. Both are dimensionless. Counts are independent conditional on one supplied metric factor. Agreement of sensitivities is imposed. Holding the metric flat and changing detector rates by these very factors reproduces the full count distribution. This rival spends phase-dependent calibration freedom. The next experiment should fix it with a source-blind reference and test a changed material at the same two phases.

Time and distance are separable calibration problems. Rescale an interval by a positive factor and divide its tick rate by that factor. Independently rescale a span and divide the mark intensity by its factor. Four-volume counts also survive if density compensates the volume change. These transformations concern count likelihoods. A calibrated propagation speed would couple the choices. The order alone supplies neither standard. Neither the normalized triangle nor the central-charge statistic distinguishes two internal durations that leave all their input records identical.

[Rod check](rods.log) revisits the annular cavity of LAW-0329 at spectral resolutions 8,16,32,64. At fixed physical response filter the improved to baseline RMS ratio goes from .702289007 to .702289101. Fixed intensity 4000 marks over the reference span and 2048 trials give baseline errors about .00035. This verifies simulated calibration separately. The ratio comes from the mode sum, not an estimated variance of noisy rod readings.

## Which sources can supply the signal?

* For independent identical free fields with relative trace weights $b_i$, pairs add with $\sum b_i^2$ and triples with $\sum b_i^3$. Multiply the single-field ratio by $\sum b_i^3/(\sum b_i^2)^{3/2}$. One equal hidden copy gives $1/\sqrt2$ times the signal. One opposite copy doubles the pair and cancels the cubic exactly. This degeneracy prevents a species census. A vacuum cubic of a quadratic operator is compatible with Gaussian field data and supplies no fluctuating cosmological constant or dark abundance.
* In a local source-free 2+1 dual description take the Maxwell field strength as the dual of a scalar gradient and assume the same state, normalization and no global modes. A second independent mode doubles the first 3000-order trace pair from .64239 to 1.28478. This is a conditional transfer by counting. The order has no independent Maxwell gauge dynamics here.
* For thermal equilibrium [differentiate the image sum](project.py) for the flat massless field. With $v=W(0,r)$ and spatial radial Laplacian D, the connected energy pair for $\rho=(\dot\phi^2+|\nabla\phi|^2)/2-\xi D\phi^2$ has coefficients $(W_{tt}^2+v''^2+2(v'/r)^2)/2$, $-2D(v'^2)$ and $2D^2(v^2)$ at orders zero through two in ξ. At r=1 the reflected energies agree in the vacuum and change from .015296 to .017203 at Tr=.3. Thermal energy can lift the degeneracy while the massless trace pair is still exactly blind. The finite lattice energy representative already splits in vacuum, so that control alone would be misleading.
* The [finite charged chains](chains.py) supply an independent interacting test. Under length dilation s use $H(s)=e^{-s}T+g e^s V+mM$ with hopping, electric energy and staggered mass. Thus $H+H'=2gV+mM$ at s=0. Project to fixed number and for SU(2) the color singlet. [Check](matter.py) invariance, commuting grouped observables, central differences and exact thermal traces by dense diagonalization. At six sites, g=1, mass zero and inverse temperature times gap .8 the three contiguous groups give connected products .00053630 for U(1) and .00040036 for SU(2). All three pairs are positive in these examples. At SU(2) mass .3 the cubic becomes −.00044857. Free massless dilation gives zero. The [results](matter.log) are for an open chain with nonlocal electric energy after eliminating links. These groups are neither three spacelike packets on the random order nor QCD nuclei.
* [Mass fit](mass.log) extends the inherited n=20 through 36 Schwinger-chain data by recomputing 38 and 40 with two-state targeting, retained dimensions 48 and 64 and five sweeps. Compare the squared gap after the standing-wave subtraction to $1/\pi$ in supplied coupling units. At 40 the direct error is −.173%, the last-four linear inverse-size intercept error is +.230% and using all eleven sizes gives +.420%. The change of squared mass with truncation is −.0000210. The earlier +.287% fit improves only under the short fit window. No new elementary masses follow.

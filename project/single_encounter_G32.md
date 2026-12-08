# G32 · Can exterior clocks identify a body's vibration in one encounter?

**Research checkpoint · 7 December 2026.** Two arrays of clocks recorded pulses exchanged during a single simulated flyby. The analysis recovered the varying quadrupole of the primary with **0.0080% relative RMS error for the fast axial encounter and 0.0145% for the fast oblique encounter**. It had no access to the companion orbit, the primary shape or a matched rigid copy. Both encounters crossed a predeclared ringing threshold. The slow body also vibrated, at an amplitude below that threshold. Data from distinct encounters were never subtracted.

A second calculation asks what a compact binary can test that the flyby cannot. A Newtonian tidal model calibrated at one distant detector missed the gravitational-wave benchmark at a second detector by 101% relative RMS. The phase and radial decrease distinguished the two. The radiation calculation uses established GR as a comparison. The flyby calculation uses prescribed weak-field clocks and light travel. Neither produces a new gravitational field equation.

## From a clock record to a source moment

In G31, the material-induced clock phase in one gate was about 31,000 times smaller than the companion contribution. Subtraction using the exact companion orbit worked inside the simulation. G32 replaces that subtraction with two different radial dependences that can be measured in the same encounter. It changes the instrument from one clock pair to two spherical arrays. The body, companion and material model remain in the weak regime.

The arrays have calibrated radii 1.75a and 2.50a, where a is the outer material radius. Each has 288 clocks and 552 nearest-neighbor links. On each link A transmits, B timestamps the incoming pulse and returns it immediately, and A timestamps the return. The difference between B's stamp and the midpoint of A's two stamps estimates their clock offset. Changes across consecutive exchanges give a signed relative rate. Constant local clock offsets cancel. There are 97 exchanges per link over 6 mechanical time units T, for 107,088 exchanges per encounter. Clocks initiate the sequence from a supplied deployment reset. Its placement selects a known post-passage interval. Return propagation takes finite time, and the simulated exterior medium is vacuum. The shortest radius reached by any optical chord was 1.73526a. Primary material remained within 1.00005a and companions more than 9.71a from the links.

Write Q for the symmetric trace-free second mass moment in units of Ma². A source interior to a sphere contributes a degree-two potential falling as the inverse cube of radius. The degree-two potential from matter outside the sphere grows as radius squared. With U in units of GM/a, directions n and radii r in units of a, the angular component on either shell is
$$
U_2(r,\mathbf n)=\mathbf n^{\mathsf T}\left[-\frac{3}{2r^3}Q+r^2 E\right]\mathbf n .
$$
Here E is the unknown external tidal coefficient. Integrating over angles recovers five independent tensor components on each surface. Two distinct radii give two independent equations in the interior and exterior coefficients at each bin. The angular clock graph only fixes potential up to a common offset, which drops out of the degree-two projection. This separation requires the annulus between the arrays to contain no mass. Geometry, directions and harmonic weights were fixed in advance.

The inverse ran in a clean directory containing only the six opaque record files, calibration, decoding and estimator code. For each encounter its numerical estimate uses that encounter alone. It has no access to source labels, trajectories, masses or reference shapes. The true tensors were opened only by the separate scorer. The frequency test used the low quadrupole-active band measured with unloaded G31 material. After removing a quadratic trend, the detector required coherent tensor RMS at least 10⁻⁶ Ma² and at least half the residual power in one common fitted frequency. The six-unit gate does not resolve close material eigenfrequencies.

## Held-out comparisons

Errors below compare the full time-varying tensor to the true bin-integrated tensor after each gate mean is removed. They measure reconstruction of variation. A non-detection can coexist with an accurate estimate of a weak signal.

| Source | True variable Q RMS (Ma²) | Variable-Q error | Coherent RMS (Ma²) | Ring detected |
|---|---:|---:|---:|---|
| Fast A, axial | 1.858 × 10⁻⁵ | 0.00799% | 1.833 × 10⁻⁵ | Yes |
| Fast B, oblique | 1.274 × 10⁻⁵ | 0.01447% | 1.094 × 10⁻⁵ | Yes |
| Slow A | 5.822 × 10⁻⁸ | 0.05893% | 5.200 × 10⁻⁸ | Below threshold |
| Instantaneous equilibrium A | 3.419 × 10⁻⁸ | 4.220% | 2.845 × 10⁻⁹ | No |
| Rigid A with companion | 0 | 1.443 × 10⁻⁹ Ma² absolute | 1.716 × 10⁻¹⁰ | No |
| Rigid A without companion | 0 | 1.400 × 10⁻¹⁴ Ma² absolute | 3.010 × 10⁻¹⁵ | No |

The inferior one-radius comparator assigned the entire inner degree-two field to the primary. Its RMS errors were 0.00286 and 0.00397 Ma² in the two fast cases. The two-surface errors were about two million times smaller on these configurations. This compares a specified single-surface estimator; a single surface supplemented by a trusted orbit or absolute path-delay information has different capabilities. All 18 primary decision criteria passed. There were no trained parameters on the six source worlds.

The finite grid gave an absolute tensor offset of 9.41 × 10⁻⁷ Ma² even in the source-free companion control with an undeformed cubic primary. A post-hoc exact point-potential calculation reproduced its offset within 7.83 × 10⁻¹⁵ Ma². Increasing the angular quadrature from 12×24 to 24×48 directions reduced the static error to 1.02 × 10⁻¹² Ma². Omitted angular structure leaks into the sampled quadrupole. The absolute bias exceeds the slow and equilibrium signals. Interpreting the mean-subtracted accuracy as an absolute shape measurement would give a wrong result.

### Precision and counterexamples

Each timing trial perturbed every recorded transmit, bounce and receive stamp independently. Differencing successive exchanges carries the shared middle stamp into adjacent bins with opposite signs. The analytic covariance predicts a per-bin RMS tensor error of 99.94 times the dimensionless per-stamp noise. Independent simulations verified the predicted noise power to 0.571%. The table gives detection counts out of 16 seeded trials per source and noise level. Here κ=GM/(ac²)=2 × 10⁻⁹. A stamp uncertainty σ has physical size σ κT. These are idealized precision levels with no laboratory noise model or chosen duration T in seconds.

| RMS stamp error in κT | Fast A | Fast B | Slow A | Rigid, equilibrium, no companion |
|---|---:|---:|---:|---:|
| 10⁻⁹ | 16/16 | 16/16 | 0/16 | 0/16 each |
| 10⁻⁷ | 16/16 | 1/16 | 0/16 | 0/16 each |
| 10⁻⁵ | 0/16 | 0/16 | 0/16 | 0/16 each |

At intermediate noise both fast runs had about 10⁻⁵ Ma² reconstruction error. The oblique signal was weaker and contained less power in any single frequency, so it crossed the same threshold much less often. These finite repeat counts characterize the specified noise and geometry.

* **Unknown matter in the annulus.** A positive-density modulated shell between the detectors and a different positive-density configuration with sources inside and outside can give identical degree-two clock fields on both measured surfaces. A third radius distinguished those constructed worlds by 29.44%. A separate one-radius clock degeneracy was broken by a chord's absolute gravitational light-travel term. Additional optical observables can carry information discarded by the midpoint-rate estimator.
* **Misplaced or drifting clocks.** A 0.01% inner-radius error biased the inferred interior amplitude by 24.01% in a constructed case where the external degree-two term was 1,000 times the internal one. With an imposed coherent pattern across both shells, a peak clock-rate fault of 1.95 × 10⁻¹⁵ imitated a 4/T material oscillation in the decoded channel. Independent random timestamp errors do not cover this failure. A post-hoc optical test compared this specific fault to a genuine time-varying quadrupole. One clock lay on a zero of the quadrupole pattern, while its light pulse crossed a region of varying potential. A neighboring path stayed on the zero and gave a null. Across eight specified links and 97 pings per link, the predictions from the two hypotheses were 13.43 noise units apart at the lowest timing error and 0.134 at intermediate error. This used the independently retained round-trip duration, known signal geometry and the benchmark light coupling. It does not establish immunity to general clock or optical-path systematics.
* **Finite travel and numerical precision.** Replacing the finite light exchanges with exact simultaneous bin-averaged lapse values changed the reconstructed variable quadrupole by 0.00778% and 0.01456% in the two fast cases. For the weak equilibrium control the change was 4.22%. Independent null-characteristic integration checked the midpoint approximation. Whole-epoch binary64 timestamps can erase these small differences; split timestamp records retain them. Three coarse quadrature checks on the supplementary shell model missed their frozen numerical tolerances. The refined 144/192-order quadratures reduced the largest change to 1.14 × 10⁻¹⁰ of the signal scale. Both sets of results are included.

The clock lapse and propagation use the same supplied weak metric at first order. Node lapse includes the translating laboratory's inertial potential. The time transfer integrates the gravitational and inertial potentials along the finite exterior chord. Euclidean radii, the material's masses and spring stiffnesses, a nonrotating array moving with the true primary center and the deployment reset are inputs. The primary and companion interact through Newton's law. The relation between the matter, the metric and the optical probes was assumed here. Detection from local records answers an inverse problem within that model.

## Why compact binaries help

A compact binary gives two observable consequences of radiation to demand from the same interaction. One is a traveling tidal distortion at distant detectors. The other is a change in the orbit as energy leaves the source. The two have independent empirical anchors. GW150914 swept from about 35 to 250 Hz. In the binary pulsar B1913+16, the kinematically corrected orbital-period decrease divided by the GR prediction was measured as 0.9983 ± 0.0016. Neither observation was used to tune or test the G32 flyby estimator. [Abbott et al., GW150914 discovery](https://dcc.ligo.org/LIGO-P150914/public) · [Weisberg and Huang, binary-pulsar timing](https://arxiv.org/abs/1606.02744).

G05 tested the polarization and trace structure of radiation from a prescribed stress perturbation. G32 adds a source-scaling and energy-flux comparison using orbiting point masses. The dimensionless orbital compactness is $x=GM/(a_{\rm orb}c^2)$ and the symmetric mass ratio is $\eta=m_1m_2/M^2$. The comparison supplies a Newtonian circular orbit and the leading GR wave-generation and flux laws. Numerical differentiation of the mass moments, transverse projection and sky integration reproduce the leading luminosity, $(c^5/G)(32/5)\eta^2 x^5$, within 7.26 × 10⁻⁸ at the finer sampling. Converting flux through the supplied orbital binding energy gives fractional frequency growth per wave cycle. No inspiral trajectory or merger was integrated. [Blanchet, *Gravitational Radiation from Post-Newtonian Sources and Inspiralling Compact Binaries*](https://arxiv.org/abs/gr-qc/0202016).

| Equal-mass benchmark | Wave frequency | Fractional frequency growth per wave cycle |
|---|---:|---:|
| Total 10 solar masses, x=0.02 | 18.28 Hz | 0.000853 |
| Total 100 solar masses, x=0.02 | 1.828 Hz | 0.000853 |
| Total 10 solar masses, x=0.04 | 51.70 Hz | 0.004825 |

Multiplying total mass and separation together by ten shifts the frequency down by ten at fixed compactness. Halving separation at fixed mass increased predicted power 32-fold and fractional frequency growth per cycle 5.66-fold. A changing nonspherical mass distribution provides the radiative quadrupole. A spherically pulsing second-moment control gave a null in the tested channel.

On two distant screens, compare the differential transverse acceleration of freely falling probes per unit arm length. The outer screen retained 61.30% of the inner traveling tide and arrived a quarter-cycle later modulo whole cycles. The instantaneous binary tidal field retained 8.66% and carried no propagation delay. Even after calibration at the first screen it missed the second waveform by 101% RMS. The two screens sit at 40 and 65.25 wavelengths, respectively. The near-source flyby clock experiment lies in a different regime. The full binary benchmark passed 45 specified checks.

**G33 · Can one local source–field rule account for both a traveling tide and the source's lost energy?** Freeze a candidate coupling and stress/energy ledger. Use an orbit and a surrounding field that can exchange energy and angular momentum. Predict both distant probe phase and orbital change per counted cycle across mass ratios and separations. Include a one-way radiating source with no feedback and a spherical null. State how a wave cycle is operationally counted and what supplies time and length scales. The weak inspiral regime offers a first falsifiable test. Strong-field merger, independently emerging intervals and the nonlinear 3+1 Einstein field equations remain open.

The reproduction map, frozen protocols and raw readings are in README.md and the checkpoint archive.

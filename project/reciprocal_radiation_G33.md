# G33 · Can the same interaction produce gravitational radiation and its reaction on an orbit?

**7 December 2026.** A single boundary coupling made a Newtonian binary radiate and lose exactly the energy and axial angular momentum transported by its effective field. That balance is an exact consequence of the stated equations. Comparison with weak-field general relativity falsified the source law. On a Kepler orbit of eccentricity 0.60, it sends out **1.52% too much energy and 10.27% too little angular momentum**. Both quantities scale with the same positive normalization. Adjusting it cannot resolve the discrepancy. Two circular held-out cases passed the 1% joint criterion. All three eccentric cases failed it.

G32 prescribed an orbital source and computed the frequency drift that its radiated power would imply. G33 lets the field push back on the source without debiting its energy by hand. The primary test asks for agreement with both independent losses and with a detector's tidal waveform. It concerns the leading quadrupole regime and supplies the Newtonian conservative force and propagation speed.

## A dynamical coupling that can fail

Work in G=c=M=1 units with reduced mass η, separation r and orbital angle θ. Two transverse polarization channels live on a radial line s≥0. The endpoint takes the value
$$
 b=-4\eta (\cos2\theta,\sin2\theta)/r .
$$
A field $u$ on the line has action $C\int (|u_t|^2-|u_s|^2)\,dt\,ds/2$ and satisfies $u(0,t)=b$. The normalization $C=1/10$ was fixed once by the circular GR luminosity. The waveform convention was supplied from the circular mass quadrupole. Varying the same boundary constraint gives the relative orbit the generalized force $(\partial_q b)^T C u_s(0,t)$. At a purely outgoing boundary the traction is $-C\dot b$. An incoming wave changes the traction. The action is local along the line. Forming its endpoint from the relative binary coordinates and extending it to a distant strain $b/R$ are prescribed model ingredients.

The outgoing power and axial angular-momentum flux are $C|\dot b|^2$ and $2C(b_1\dot b_2-b_2\dot b_1)$. Energy balance follows from time-translation symmetry and the wave equation. Angular-momentum balance follows because a rotation of the orbit by an angle rotates the two endpoint components by twice that angle. The finite-radius proof accounts for energy and angular momentum still stored between source and screen. It also works when a wave returns towards the source. All 25 symbolic identities and control targets passed. The theorem establishes conservation for this action.

## A coefficient with the wrong sign for an eccentric orbit

For a Kepler ellipse with semilatus rectum $p=a(1-e^2)$, write the outward losses per orbit as $(64\pi/5)\eta^2 p^{-7/2}A(e)$ for energy and $(64\pi/5)\eta^2 p^{-2}B(e)$ for angular-momentum magnitude. The frozen source and the independent leading-GR target give

| Source | A(e) | B(e) |
|---|---|---|
| Two-channel position law | $1+25e^2/8+13e^4/32$ | $1+e^2/2$ |
| Leading gravitational quadrupole | $1+73e^2/24+37e^4/96$ | $1+7e^2/8$ |

Subtract the second row from the first. The energy difference is $e^2/12+e^4/48>0$; the angular-momentum difference is $-3e^2/8<0$ on every bound eccentric Kepler ellipse. Hence no positive multiplier of the two fluxes gives joint agreement, even if chosen separately for each eccentricity. This is a model-class exclusion under the outgoing boundary and chosen source map. The GR target uses the weak, slow-motion, adiabatic approximation; it does not describe a merger. [Peters and Mathews, *Gravitational Radiation from Point Masses in a Keplerian Orbit*](https://doi.org/10.1103/PhysRev.131.435) · [Peters, *Gravitational Radiation and the Motion of Two Point Masses*](https://doi.org/10.1103/PhysRev.136.B1224).

| Eccentricity | Energy error, reference orbit | Angular-momentum error, reference orbit | Energy / angular-momentum error, first evolved revolution | Face-on relative-acceleration waveform error |
|---:|---:|---:|---:|---:|
| 0, two held-out circular starts | 0 | 0 | +0.0620% / +0.0355% and +0.3350% / +0.1912% | ≤0.0362% |
| 0.30 | +0.601% | −3.129% | +0.646% / −3.099% | 14.33% |
| 0.45 | +1.087% | −6.451% | +1.260% / −6.322% | 18.02% |
| 0.60 | +1.525% | −10.266% | +1.584% / −10.217% | 20.24% |

The evolved comparison uses a ray crossing to identify a revolution. Its denominator is the leading prediction on the initial ellipse; the orbit's elements change during that revolution. The analytic exclusion uses a fixed ellipse and is independent of that drift. Direct three-dimensional trace-free mass-moment quadrature reproduced the analytic reference to floating-point precision. The face-on strain waveform error reached 51.49% at e=0.60. The two screens registered the predicted travel delay of the model, even as the source produced the wrong waveform. Propagation alone is an insufficient discriminator.

## Controls that distinguish conservation, propagation and physical agreement

Across 18 counted orbits, simulated mechanical losses agreed with radiated energy and angular momentum within $9.92\times10^{-10}$ and $5.79\times10^{-10}$ of the respective transfer. A separately evolved wave grid returned energy and torque from an incoming localized packet exactly after its causal arrival in the implemented scheme. Its finest finite-volume ledger residuals were below $4.71\times10^{-6}$ and $2.62\times10^{-6}$ of the corresponding source transfers. Before arrival the difference in source position was zero; afterward it reached $4.36\times10^{-4}$ initial semimajor axes. A one-way source radiated while its orbit retained its energy and angular momentum. A decoupled source gave zero flux. Separate spherical and polar-null controls appear in the archive.

There is a stronger obstruction to a memoryless detector strain that is a function only of position and fixed masses. Ellipses of different eccentricity and the same p pass through $(0,+p)$ and $(0,-p)$. Their transverse velocities there give a face-on cross-strain numerator difference $8\eta e/p$ between the two events. A position-only function assigns the same difference to every ellipse. Constant offsets cannot repair it. This argument rules out that instantaneous position-only map for these observables. Velocities, material memory and local field variables can distinguish the same positions. Full details are in detector_notes.md. An axisymmetric four-positive-mass source also supplies equal polar wave readings but nonzero off-axis radiation. Two face-on readings cannot certify the full angular field.

## What becomes of time?

Changing the integration label from coordinate time to counted orbital angle reproduced the crossing intervals within $1.70\times10^{-12}$ relative error. To infer those intervals the solver used the prescribed angular rate from Newtonian inertia. The kinetic term, Euclidean distance, clock unit GM/c³, wave speed, causal cone, field action and detector coupling were all supplied. Rate recovery from relational records remains open. This model provides an exact conditional conservation theorem and an exact obstruction; it gives no derivation of the Einstein field equations in 3+1 dimensions.

**Successor G34.** Introduce the full velocity-dependent, trace-free Newtonian second mass-moment derivative in the radiation source. Vary the coupling consistently and score boundary storage, a partial orbit, oblique detectors and dynamical feedback. A full-tensor substitution already imports a GR source law. Compare what follows from that law with what an event theory still has to derive.
